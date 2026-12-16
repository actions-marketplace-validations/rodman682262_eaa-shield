"""Zero-dependency EU Accessibility Act (2019/882) & EN 301 549 / WCAG 2.2 AA HTML Scanner."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

VOID_ELEMENTS = frozenset(
    {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "param",
        "source",
        "track",
        "wbr",
    }
)

SEVERITY_WEIGHTS: dict[str, int] = {
    "critical": 12,
    "serious": 7,
    "moderate": 4,
}

RULE_CATALOG: tuple[dict[str, str], ...] = (
    {"rule_id": "EAA-01", "clause": "EN 301 549 9.3.1.1", "wcag": "WCAG 3.1.1 (A)", "severity": "serious", "title": "Document language missing or empty (<html lang>)"},
    {"rule_id": "EAA-02", "clause": "EN 301 549 9.2.4.2", "wcag": "WCAG 2.4.2 (A)", "severity": "serious", "title": "Document <title> missing or empty"},
    {"rule_id": "EAA-03", "clause": "EN 301 549 9.1.4.4", "wcag": "WCAG 1.4.4 (AA)", "severity": "critical", "title": "Viewport zoom disabled (user-scalable=no or maximum-scale < 2)"},
    {"rule_id": "EAA-04", "clause": "EN 301 549 9.1.1.1", "wcag": "WCAG 1.1.1 (A)", "severity": "critical", "title": "Image <img> missing alt attribute"},
    {"rule_id": "EAA-05", "clause": "EN 301 549 9.1.1.1", "wcag": "WCAG 1.1.1 (A)", "severity": "moderate", "title": "Image alt text uses suspicious raw filename"},
    {"rule_id": "EAA-06", "clause": "EN 301 549 9.1.3.1 / 9.3.3.2", "wcag": "WCAG 1.3.1 / 3.3.2 (A)", "severity": "critical", "title": "Form control missing accessible label"},
    {"rule_id": "EAA-07", "clause": "EN 301 549 9.1.3.5", "wcag": "WCAG 1.3.5 (AA)", "severity": "moderate", "title": "Checkout/identity input missing autocomplete attribute"},
    {"rule_id": "EAA-08", "clause": "EN 301 549 9.4.1.2", "wcag": "WCAG 4.1.2 (A)", "severity": "critical", "title": "Button missing accessible name"},
    {"rule_id": "EAA-09", "clause": "EN 301 549 9.2.4.4", "wcag": "WCAG 2.4.4 (A)", "severity": "serious", "title": "Link missing accessible or descriptive text"},
    {"rule_id": "EAA-10", "clause": "EN 301 549 9.1.3.1 / 9.2.4.6", "wcag": "WCAG 1.3.1 / 2.4.6 (A/AA)", "severity": "serious", "title": "Missing <h1> or skipped heading hierarchy"},
    {"rule_id": "EAA-11", "clause": "EN 301 549 9.2.4.1", "wcag": "WCAG 2.4.1 (A)", "severity": "serious", "title": "Missing <main> landmark or role=\"main\""},
    {"rule_id": "EAA-12", "clause": "EN 301 549 9.2.4.1", "wcag": "WCAG 2.4.1 (A)", "severity": "moderate", "title": "Missing skip-navigation link near top of body"},
    {"rule_id": "EAA-13", "clause": "EN 301 549 9.4.1.2", "wcag": "WCAG 4.1.2 (A)", "severity": "serious", "title": "<iframe> missing non-empty title attribute"},
    {"rule_id": "EAA-14", "clause": "EN 301 549 9.1.3.1", "wcag": "WCAG 1.3.1 (A)", "severity": "serious", "title": "Data <table> missing <th> header cells"},
    {"rule_id": "EAA-15", "clause": "EN 301 549 9.1.4.2", "wcag": "WCAG 1.4.2 (A)", "severity": "serious", "title": "Media element uses unmuted autoplay"},
    {"rule_id": "EAA-16", "clause": "EN 301 549 9.1.2.2", "wcag": "WCAG 1.2.2 (A)", "severity": "critical", "title": "<video> missing <track kind=\"captions\">"},
    {"rule_id": "EAA-17", "clause": "EN 301 549 9.2.4.3", "wcag": "WCAG 2.4.3 (A)", "severity": "moderate", "title": "Positive tabindex > 0 disrupts keyboard focus order"},
    {"rule_id": "EAA-18", "clause": "EN 301 549 9.2.4.7", "wcag": "WCAG 2.4.7 (AA)", "severity": "serious", "title": "CSS removes focus outline without :focus-visible replacement"},
)

FILENAME_ALT_RE = re.compile(
    r"(\.(?:jpe?g|png|webp|gif|svg)\b|^img_[0-9a-z_-]*)",
    re.IGNORECASE,
)
IDENTITY_FIELD_RE = re.compile(
    r"(email|phone|tel|postal|zip|name|address)",
    re.IGNORECASE,
)
OUTLINE_NONE_RE = re.compile(r"outline\s*:\s*(?:none|0)\b", re.IGNORECASE)
NON_DESCRIPTIVE_LINKS = frozenset(
    {
        "click here",
        "read more",
        "here",
        "more",
        "learn more",
    }
)
EXCLUDED_INPUT_TYPES = frozenset({"hidden", "submit", "button", "reset"})


@dataclass(frozen=True)
class Finding:
    """Represents a single EN 301 549 / WCAG 2.2 AA accessibility violation."""

    rule_id: str
    clause: str
    wcag: str
    severity: str
    title: str
    description: str
    element: str
    line: int
    fix_snippet: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass
class ScanResult:
    """Aggregated result of an EAA-Shield compliance scan."""

    target: str
    scanned_at: str
    score: int
    conformance_tier: str
    severity_counts: dict[str, int]
    rules_checked: int
    rules_failed: int
    findings: list[Finding] = field(default_factory=list)
    summary_metrics: dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> dict[str, object]:
        return {
            "target": self.target,
            "scanned_at": self.scanned_at,
            "score": self.score,
            "conformance_tier": self.conformance_tier,
            "severity_counts": dict(self.severity_counts),
            "rules_checked": self.rules_checked,
            "rules_failed": self.rules_failed,
            "total_findings": len(self.findings),
            "summary_metrics": dict(self.summary_metrics),
            "findings": [item.to_dict() for item in self.findings],
        }


def _normalize_attrs(attrs: Iterable[tuple[str, str | None]]) -> dict[str, str | None]:
    normalized: dict[str, str | None] = {}
    for key, value in attrs:
        normalized[key.lower()] = value
    return normalized


def _format_tag_snippet(tag: str, attrs: dict[str, str | None], max_len: int = 120) -> str:
    parts = [f"<{tag}"]
    for key, val in attrs.items():
        if val is None:
            parts.append(key)
        else:
            escaped = val.replace('"', "'")
            parts.append(f'{key}="{escaped}"')
    raw = " ".join(parts) + ">"
    if len(raw) > max_len:
        return raw[: max_len - 3] + "...>"
    return raw


def _suggest_autocomplete(input_type: str, name: str, elem_id: str) -> str:
    combined = f"{input_type} {name} {elem_id}".lower()
    if "email" in combined:
        return "email"
    if "tel" in combined or "phone" in combined:
        return "tel"
    if "postal" in combined or "zip" in combined:
        return "postal-code"
    if "address" in combined:
        return "street-address"
    if "first" in combined and "name" in combined:
        return "given-name"
    if "last" in combined and "name" in combined:
        return "family-name"
    return "name"


class _EAADomCollector(HTMLParser):
    """Lightweight HTML5 DOM collector tailored for EN 301 549 structural checks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_tags: list[tuple[dict[str, str | None], int]] = []
        self.titles: list[tuple[str, int]] = []
        self.meta_viewports: list[tuple[dict[str, str | None], int]] = []
        self.images: list[tuple[dict[str, str | None], int, str]] = []
        self.label_for_ids: set[str] = set()
        self.form_controls: list[dict[str, object]] = []
        self.buttons: list[dict[str, object]] = []
        self.links: list[dict[str, object]] = []
        self.headings: list[tuple[int, int, str]] = []
        self.has_main_landmark: bool = False
        self.iframes: list[tuple[dict[str, str | None], int, str]] = []
        self.tables: list[dict[str, object]] = []
        self.videos: list[dict[str, object]] = []
        self.audios: list[tuple[dict[str, str | None], int, str]] = []
        self.positive_tabindex: list[tuple[str, str, int, str]] = []
        self.inline_outline_violations: list[tuple[str, int, str]] = []
        self.style_blocks: list[tuple[str, int]] = []

        self._in_title = False
        self._title_buf: list[str] = []
        self._title_line = 1

        self._in_style = False
        self._style_buf: list[str] = []
        self._style_line = 1

        self._in_body = False
        self._label_depth = 0
        self._button_stack: list[dict[str, object]] = []
        self._link_stack: list[dict[str, object]] = []
        self._heading_stack: list[tuple[int, int, list[str]]] = []
        self._table_stack: list[dict[str, object]] = []
        self._video_stack: list[dict[str, object]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        line, _ = self.getpos()
        attr_map = _normalize_attrs(attrs)
        snippet = _format_tag_snippet(tag_l, attr_map)

        if tag_l == "html":
            self.html_tags.append((attr_map, line))
        elif tag_l == "body":
            self._in_body = True
        elif tag_l == "title":
            self._in_title = True
            self._title_buf = []
            self._title_line = line
        elif tag_l == "style":
            self._in_style = True
            self._style_buf = []
            self._style_line = line
        elif tag_l == "meta" and (attr_map.get("name") or "").strip().lower() == "viewport":
            self.meta_viewports.append((attr_map, line))
        elif tag_l == "main" or (attr_map.get("role") or "").strip().lower() == "main":
            self.has_main_landmark = True

        # Rule 17: positive tabindex > 0
        if "tabindex" in attr_map and attr_map["tabindex"] is not None:
            raw_ti = attr_map["tabindex"].strip()
            try:
                ti_val = int(raw_ti)
            except ValueError:
                ti_val = 0
            if ti_val > 0:
                self.positive_tabindex.append((tag_l, raw_ti, line, snippet))

        # Rule 18: inline style outline removal
        inline_style = attr_map.get("style") or ""
        if inline_style and OUTLINE_NONE_RE.search(inline_style):
            self.inline_outline_violations.append((tag_l, line, snippet))

        if tag_l == "img":
            self.images.append((attr_map, line, snippet))
            alt_val = (attr_map.get("alt") or "").strip()
            if alt_val:
                if self._button_stack:
                    self._button_stack[-1]["text_parts"].append(alt_val)
                if self._link_stack:
                    self._link_stack[-1]["text_parts"].append(alt_val)

        elif tag_l == "label":
            self._label_depth += 1
            for_id = (attr_map.get("for") or "").strip()
            if for_id:
                self.label_for_ids.add(for_id)

        elif tag_l in ("input", "select", "textarea"):
            self.form_controls.append(
                {
                    "tag": tag_l,
                    "attrs": attr_map,
                    "line": line,
                    "snippet": snippet,
                    "wrapped_in_label": self._label_depth > 0,
                }
            )

        elif tag_l == "button":
            self._button_stack.append(
                {
                    "attrs": attr_map,
                    "line": line,
                    "snippet": snippet,
                    "text_parts": [],
                }
            )

        elif tag_l == "a":
            self._link_stack.append(
                {
                    "attrs": attr_map,
                    "line": line,
                    "snippet": snippet,
                    "text_parts": [],
                    "in_body": self._in_body,
                }
            )

        elif tag_l in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag_l[1])
            self._heading_stack.append((level, line, []))

        elif tag_l == "iframe":
            self.iframes.append((attr_map, line, snippet))

        elif tag_l == "table":
            role = (attr_map.get("role") or "").strip().lower()
            self._table_stack.append(
                {
                    "line": line,
                    "snippet": snippet,
                    "is_layout": role in ("presentation", "none"),
                    "has_th": False,
                }
            )

        elif tag_l == "th":
            if self._table_stack:
                self._table_stack[-1]["has_th"] = True

        elif tag_l == "video":
            self._video_stack.append(
                {
                    "attrs": attr_map,
                    "line": line,
                    "snippet": snippet,
                    "has_captions": False,
                }
            )

        elif tag_l == "track":
            if self._video_stack:
                kind = (attr_map.get("kind") or "").strip().lower()
                if kind == "captions":
                    self._video_stack[-1]["has_captions"] = True

        elif tag_l == "audio":
            self.audios.append((attr_map, line, snippet))

        # Handle explicit self-closing syntax for non-void tags if present
        if tag_l in VOID_ELEMENTS:
            return

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        tag_l = tag.lower()
        if tag_l not in VOID_ELEMENTS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "title" and self._in_title:
            self._in_title = False
            self.titles.append(("".join(self._title_buf).strip(), self._title_line))
        elif tag_l == "style" and self._in_style:
            self._in_style = False
            self.style_blocks.append(("".join(self._style_buf), self._style_line))
        elif tag_l == "label" and self._label_depth > 0:
            self._label_depth -= 1
        elif tag_l == "button" and self._button_stack:
            self.buttons.append(self._button_stack.pop())
        elif tag_l == "a" and self._link_stack:
            self.links.append(self._link_stack.pop())
        elif tag_l in ("h1", "h2", "h3", "h4", "h5", "h6") and self._heading_stack:
            level, line, parts = self._heading_stack.pop()
            self.headings.append((level, line, " ".join(parts).strip()))
        elif tag_l == "table" and self._table_stack:
            self.tables.append(self._table_stack.pop())
        elif tag_l == "video" and self._video_stack:
            self.videos.append(self._video_stack.pop())

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._title_buf.append(data)
        if self._in_style:
            self._style_buf.append(data)
        if self._button_stack:
            self._button_stack[-1]["text_parts"].append(data)
        if self._link_stack:
            self._link_stack[-1]["text_parts"].append(data)
        if self._heading_stack:
            self._heading_stack[-1][2].append(data)

    def finalize(self) -> None:
        """Flush any unclosed elements at EOF so malformed HTML is still evaluated."""
        if self._in_title:
            self.titles.append(("".join(self._title_buf).strip(), self._title_line))
            self._in_title = False
        if self._in_style:
            self.style_blocks.append(("".join(self._style_buf), self._style_line))
            self._in_style = False
        while self._button_stack:
            self.buttons.append(self._button_stack.pop(0))
        while self._link_stack:
            self.links.append(self._link_stack.pop(0))
        while self._heading_stack:
            level, line, parts = self._heading_stack.pop(0)
            self.headings.append((level, line, " ".join(parts).strip()))
        while self._table_stack:
            self.tables.append(self._table_stack.pop(0))
        while self._video_stack:
            self.videos.append(self._video_stack.pop(0))


def _evaluate_rules(collector: _EAADomCollector) -> list[Finding]:
    findings: list[Finding] = []

    # 1. Missing/empty <html lang>
    has_valid_lang = any(
        (attrs.get("lang") or "").strip() != "" for attrs, _ in collector.html_tags
    )
    if not has_valid_lang:
        line = collector.html_tags[0][1] if collector.html_tags else 1
        findings.append(
            Finding(
                rule_id="EAA-01",
                clause="EN 301 549 9.3.1.1",
                wcag="WCAG 3.1.1 (A)",
                severity="serious",
                title="Missing or empty <html lang> attribute",
                description="Screen readers require a valid BCP-47 language tag on <html> to load the correct pronunciation rules.",
                element="<html>",
                line=line,
                fix_snippet='<html lang="en">',
            )
        )

    # 2. Missing/empty <title>
    has_valid_title = any(text != "" for text, _ in collector.titles)
    if not has_valid_title:
        line = collector.titles[0][1] if collector.titles else 1
        findings.append(
            Finding(
                rule_id="EAA-02",
                clause="EN 301 549 9.2.4.2",
                wcag="WCAG 2.4.2 (A)",
                severity="serious",
                title="Missing or empty <title> element",
                description="Pages must declare a descriptive <title> so assistive technologies announce page purpose immediately.",
                element="<head>",
                line=line,
                fix_snippet="<title>Checkout | Brand Store</title>",
            )
        )

    # 3. Viewport zoom disabled
    for attrs, line in collector.meta_viewports:
        content = (attrs.get("content") or "").lower()
        zoom_blocked = False
        if re.search(r"user-scalable\s*=\s*(no|0)\b", content):
            zoom_blocked = True
        max_scale_match = re.search(r"maximum-scale\s*=\s*([0-9]+(?:\.[0-9]+)?)", content)
        if max_scale_match:
            try:
                if float(max_scale_match.group(1)) < 2.0:
                    zoom_blocked = True
            except ValueError:
                pass
        if zoom_blocked:
            findings.append(
                Finding(
                    rule_id="EAA-03",
                    clause="EN 301 549 9.1.4.4",
                    wcag="WCAG 1.4.4 (AA)",
                    severity="critical",
                    title="Viewport disables pinch-to-zoom",
                    description="Restricting user-scalable=no or maximum-scale < 2 blocks low-vision users from zooming text to 200%.",
                    element=_format_tag_snippet("meta", attrs),
                    line=line,
                    fix_snippet='<meta name="viewport" content="width=device-width, initial-scale=1.0">',
                )
            )

    # 4 & 5. <img> missing alt / suspicious filename alt
    for attrs, line, snippet in collector.images:
        if "alt" not in attrs or attrs["alt"] is None:
            src = (attrs.get("src") or "image.png").strip()
            findings.append(
                Finding(
                    rule_id="EAA-04",
                    clause="EN 301 549 9.1.1.1",
                    wcag="WCAG 1.1.1 (A)",
                    severity="critical",
                    title="Image missing alt attribute",
                    description="Every <img> must provide an alt attribute (descriptive text, or alt=\"\" for purely decorative images).",
                    element=snippet,
                    line=line,
                    fix_snippet=f'<img src="{src}" alt="Descriptive explanation of the image">',
                )
            )
        else:
            alt_text = attrs["alt"].strip()
            if alt_text and FILENAME_ALT_RE.search(alt_text):
                src = (attrs.get("src") or "image.png").strip()
                findings.append(
                    Finding(
                        rule_id="EAA-05",
                        clause="EN 301 549 9.1.1.1",
                        wcag="WCAG 1.1.1 (A)",
                        severity="moderate",
                        title="Image alt attribute contains raw filename",
                        description=f'Alt text "{alt_text}" appears to be an unedited camera or asset filename rather than meaningful alternative text.',
                        element=snippet,
                        line=line,
                        fix_snippet=f'<img src="{src}" alt="Product preview showing key features">',
                    )
                )

    # 6 & 7. Form control labels & checkout/identity autocomplete
    for ctrl in collector.form_controls:
        tag = str(ctrl["tag"])
        attrs = ctrl["attrs"]
        assert isinstance(attrs, dict)
        line = int(ctrl["line"])
        snippet = str(ctrl["snippet"])
        wrapped = bool(ctrl["wrapped_in_label"])
        input_type = (attrs.get("type") or "text").strip().lower()

        if tag == "input" and input_type in EXCLUDED_INPUT_TYPES:
            continue

        elem_id = (attrs.get("id") or "").strip()
        name = (attrs.get("name") or "").strip()
        aria_label = (attrs.get("aria-label") or "").strip()
        aria_labelledby = (attrs.get("aria-labelledby") or "").strip()

        has_label_for = bool(elem_id and elem_id in collector.label_for_ids)
        if not (wrapped or has_label_for or aria_label or aria_labelledby):
            suggested_id = elem_id or name or "field-id"
            findings.append(
                Finding(
                    rule_id="EAA-06",
                    clause="EN 301 549 9.1.3.1 / 9.3.3.2",
                    wcag="WCAG 1.3.1 / 3.3.2 (A)",
                    severity="critical",
                    title=f"Form <{tag}> missing programmatic label",
                    description="Form controls require a visible <label for=\"...\">, wrapping <label>, aria-label, or aria-labelledby.",
                    element=snippet,
                    line=line,
                    fix_snippet=f'<label for="{suggested_id}">Field Label</label>\n<{tag} id="{suggested_id}" name="{name or suggested_id}">',
                )
            )

        # Rule 7: checkout / identity autocomplete
        is_identity_input = input_type in ("email", "tel") or bool(
            IDENTITY_FIELD_RE.search(f"{name} {elem_id}")
        )
        autocomplete = (attrs.get("autocomplete") or "").strip()
        if is_identity_input and not autocomplete:
            ac_token = _suggest_autocomplete(input_type, name, elem_id)
            findings.append(
                Finding(
                    rule_id="EAA-07",
                    clause="EN 301 549 9.1.3.5",
                    wcag="WCAG 1.3.5 (AA)",
                    severity="moderate",
                    title="Checkout/identity input missing autocomplete",
                    description="Inputs collecting personal identity or checkout details must declare an HTML autocomplete token.",
                    element=snippet,
                    line=line,
                    fix_snippet=f'<{tag} type="{input_type}" name="{name or elem_id}" autocomplete="{ac_token}">',
                )
            )

    # 8. Empty <button>
    for btn in collector.buttons:
        attrs = btn["attrs"]
        assert isinstance(attrs, dict)
        text = " ".join(btn["text_parts"]).strip()
        aria_label = (attrs.get("aria-label") or "").strip()
        aria_labelledby = (attrs.get("aria-labelledby") or "").strip()
        if not (text or aria_label or aria_labelledby):
            findings.append(
                Finding(
                    rule_id="EAA-08",
                    clause="EN 301 549 9.4.1.2",
                    wcag="WCAG 4.1.2 (A)",
                    severity="critical",
                    title="Empty <button> without accessible name",
                    description="Icon-only or empty buttons must provide inner text, aria-label, or aria-labelledby.",
                    element=str(btn["snippet"]),
                    line=int(btn["line"]),
                    fix_snippet='<button type="button" aria-label="Close dialog">×</button>',
                )
            )

    # 9. Non-descriptive or empty <a> links
    for link in collector.links:
        attrs = link["attrs"]
        assert isinstance(attrs, dict)
        raw_text = " ".join(link["text_parts"]).strip()
        aria_label = (attrs.get("aria-label") or "").strip()
        aria_labelledby = (attrs.get("aria-labelledby") or "").strip()
        accessible = (aria_label or raw_text).strip()
        normalized = re.sub(r"[\s.!?:>»]+$", "", accessible.lower()).strip()

        if not accessible and not aria_labelledby:
            findings.append(
                Finding(
                    rule_id="EAA-09",
                    clause="EN 301 549 9.2.4.4",
                    wcag="WCAG 2.4.4 (A)",
                    severity="serious",
                    title="Link <a> missing accessible text",
                    description="Links must expose an accessible name via link text, inner image alt, aria-label, or aria-labelledby.",
                    element=str(link["snippet"]),
                    line=int(link["line"]),
                    fix_snippet='<a href="/details">View product specifications</a>',
                )
            )
        elif normalized in NON_DESCRIPTIVE_LINKS and not aria_label and not aria_labelledby:
            href = (attrs.get("href") or "/target").strip()
            findings.append(
                Finding(
                    rule_id="EAA-09",
                    clause="EN 301 549 9.2.4.4",
                    wcag="WCAG 2.4.4 (A)",
                    severity="serious",
                    title=f'Non-descriptive link text "{accessible}"',
                    description="Generic phrases like 'click here' or 'read more' do not convey link destination out of context.",
                    element=str(link["snippet"]),
                    line=int(link["line"]),
                    fix_snippet=f'<a href="{href}">Read the EU Accessibility Act guide</a>',
                )
            )

    # 10. Missing <h1> or skipped heading levels
    has_h1 = any(level == 1 for level, _, _ in collector.headings)
    if not has_h1:
        first_line = collector.headings[0][1] if collector.headings else 1
        findings.append(
            Finding(
                rule_id="EAA-10",
                clause="EN 301 549 9.1.3.1 / 9.2.4.6",
                wcag="WCAG 1.3.1 / 2.4.6 (A/AA)",
                severity="serious",
                title="Page missing primary <h1> heading",
                description="Pages should expose a single primary <h1> landmark heading to establish document hierarchy.",
                element="<body>",
                line=first_line,
                fix_snippet="<h1>Main Page Title</h1>",
            )
        )

    prev_level: int | None = None
    for level, line, h_text in collector.headings:
        if prev_level is not None and (level - prev_level) > 1:
            findings.append(
                Finding(
                    rule_id="EAA-10",
                    clause="EN 301 549 9.1.3.1 / 9.2.4.6",
                    wcag="WCAG 1.3.1 / 2.4.6 (A/AA)",
                    severity="serious",
                    title=f"Skipped heading level (h{prev_level} -> h{level})",
                    description="Heading levels must descend sequentially without skipping intermediate ranks.",
                    element=f"<h{level}>{h_text[:60]}</h{level}>",
                    line=line,
                    fix_snippet=f"<h{prev_level + 1}>{h_text or 'Section Heading'}</h{prev_level + 1}>",
                )
            )
        prev_level = level

    # 11. Missing <main> landmark
    if not collector.has_main_landmark:
        findings.append(
            Finding(
                rule_id="EAA-11",
                clause="EN 301 549 9.2.4.1",
                wcag="WCAG 2.4.1 (A)",
                severity="serious",
                title='Missing <main> landmark (or role="main")',
                description="Screen-reader and keyboard users rely on a <main> landmark to jump directly to primary content.",
                element="<body>",
                line=1,
                fix_snippet='<main id="main-content">\n  <!-- Primary page content -->\n</main>',
            )
        )

    # 12. Missing skip-navigation link within first 5 links
    body_links = [lnk for lnk in collector.links if lnk["in_body"]] or collector.links
    first_five = body_links[:5]
    has_skip_link = any(
        isinstance(lnk["attrs"], dict)
        and (lnk["attrs"].get("href") or "").strip().startswith("#")
        and len((lnk["attrs"].get("href") or "").strip()) > 1
        for lnk in first_five
    )
    if not has_skip_link:
        findings.append(
            Finding(
                rule_id="EAA-12",
                clause="EN 301 549 9.2.4.1",
                wcag="WCAG 2.4.1 (A)",
                severity="moderate",
                title="Missing skip-navigation link near top of page",
                description='Provide an in-page <a href="#main-content"> skip link among the first links so keyboard users bypass repetitive headers.',
                element="<body>",
                line=1,
                fix_snippet='<a class="skip-link" href="#main-content">Skip to main content</a>',
            )
        )

    # 13. <iframe> missing non-empty title
    for attrs, line, snippet in collector.iframes:
        title_val = (attrs.get("title") or "").strip()
        if not title_val:
            src = (attrs.get("src") or "https://example.com/embed").strip()
            findings.append(
                Finding(
                    rule_id="EAA-13",
                    clause="EN 301 549 9.4.1.2",
                    wcag="WCAG 4.1.2 (A)",
                    severity="serious",
                    title="<iframe> missing non-empty title",
                    description="Embedded frames require a descriptive title attribute so assistive tech can identify frame purpose.",
                    element=snippet,
                    line=line,
                    fix_snippet=f'<iframe src="{src}" title="Embedded payment checkout widget"></iframe>',
                )
            )

    # 14. <table> without <th> headers
    for tbl in collector.tables:
        if not tbl["is_layout"] and not tbl["has_th"]:
            findings.append(
                Finding(
                    rule_id="EAA-14",
                    clause="EN 301 549 9.1.3.1",
                    wcag="WCAG 1.3.1 (A)",
                    severity="serious",
                    title="Data <table> missing <th> header cells",
                    description="Data tables must mark column/row headers with <th> so screen readers associate data cells with headers.",
                    element=str(tbl["snippet"]),
                    line=int(tbl["line"]),
                    fix_snippet='<table>\n  <thead><tr><th scope="col">Item</th><th scope="col">Price</th></tr></thead>\n</table>',
                )
            )

    # 15 & 16. <video>/<audio> autoplay & missing captions
    for video in collector.videos:
        attrs = video["attrs"]
        assert isinstance(attrs, dict)
        line = int(video["line"])
        snippet = str(video["snippet"])

        if "autoplay" in attrs and "muted" not in attrs:
            findings.append(
                Finding(
                    rule_id="EAA-15",
                    clause="EN 301 549 9.1.4.2",
                    wcag="WCAG 1.4.2 (A)",
                    severity="serious",
                    title="<video> uses autoplay without muted",
                    description="Autoplaying video with sound interferes with screen-reader speech output.",
                    element=snippet,
                    line=line,
                    fix_snippet='<video controls preload="metadata">\n  <track kind="captions" src="captions.vtt" srclang="en" label="English">\n</video>',
                )
            )

        if not video["has_captions"]:
            findings.append(
                Finding(
                    rule_id="EAA-16",
                    clause="EN 301 549 9.1.2.2",
                    wcag="WCAG 1.2.2 (A)",
                    severity="critical",
                    title='<video> missing <track kind="captions">',
                    description="Pre-recorded synchronized video requires captions (<track kind=\"captions\">) for deaf and hard-of-hearing users.",
                    element=snippet,
                    line=line,
                    fix_snippet='<video controls>\n  <source src="demo.mp4" type="video/mp4">\n  <track kind="captions" src="captions.vtt" srclang="en" label="English">\n</video>',
                )
            )

    for attrs, line, snippet in collector.audios:
        if "autoplay" in attrs:
            findings.append(
                Finding(
                    rule_id="EAA-15",
                    clause="EN 301 549 9.1.4.2",
                    wcag="WCAG 1.4.2 (A)",
                    severity="serious",
                    title="<audio> uses autoplay",
                    description="Autoplaying audio disrupts assistive technology speech output and violates Audio Control requirements.",
                    element=snippet,
                    line=line,
                    fix_snippet='<audio controls src="audio.mp3"></audio>',
                )
            )

    # 17. Positive tabindex > 0
    for tag, raw_ti, line, snippet in collector.positive_tabindex:
        findings.append(
            Finding(
                rule_id="EAA-17",
                clause="EN 301 549 9.2.4.3",
                wcag="WCAG 2.4.3 (A)",
                severity="moderate",
                title=f'Positive tabindex="{raw_ti}" disrupts focus order',
                description="Avoid positive tabindex values (> 0); use natural DOM order with tabindex=\"0\" or \"-1\".",
                element=snippet,
                line=line,
                fix_snippet=f'<{tag} tabindex="0">',
            )
        )

    # 18. CSS removing focus ring without :focus-visible replacement
    for tag, line, snippet in collector.inline_outline_violations:
        findings.append(
            Finding(
                rule_id="EAA-18",
                clause="EN 301 549 9.2.4.7",
                wcag="WCAG 2.4.7 (AA)",
                severity="serious",
                title="Inline style removes focus outline",
                description="Removing focus outlines via inline style hides keyboard focus indicators.",
                element=snippet,
                line=line,
                fix_snippet="/* Remove inline outline:none and style :focus-visible in CSS */\n:focus-visible { outline: 3px solid #2563eb; outline-offset: 2px; }",
            )
        )

    for css_text, line in collector.style_blocks:
        if OUTLINE_NONE_RE.search(css_text) and ":focus-visible" not in css_text.lower():
            findings.append(
                Finding(
                    rule_id="EAA-18",
                    clause="EN 301 549 9.2.4.7",
                    wcag="WCAG 2.4.7 (AA)",
                    severity="serious",
                    title="<style> removes focus outline without :focus-visible",
                    description="Stylesheets setting outline: none/0 must provide a visible :focus-visible indicator.",
                    element="<style>...</style>",
                    line=line,
                    fix_snippet="button:focus-visible, a:focus-visible {\n  outline: 3px solid #2563eb;\n  outline-offset: 2px;\n}",
                )
            )

    return findings


def _compute_tier(score: int) -> str:
    if score >= 90:
        return "Conformant Preview"
    if score >= 65:
        return "Partially Conformant"
    return "High EAA Enforcement Risk"


def scan_html(html_text: str, target: str = "input.html") -> ScanResult:
    """Scan raw HTML text against all 18 EN 301 549 / WCAG 2.2 AA rules."""
    collector = _EAADomCollector()
    collector.feed(html_text)
    collector.close()
    collector.finalize()

    findings = _evaluate_rules(collector)
    severity_counts = {"critical": 0, "serious": 0, "moderate": 0}
    deduction = 0
    for item in findings:
        if item.severity in severity_counts:
            severity_counts[item.severity] += 1
        deduction += SEVERITY_WEIGHTS.get(item.severity, 4)

    score = max(0, min(100, 100 - deduction))
    distinct_rules_failed = len({item.rule_id for item in findings})

    metrics = {
        "images": len(collector.images),
        "form_controls": len(collector.form_controls),
        "buttons": len(collector.buttons),
        "links": len(collector.links),
        "headings": len(collector.headings),
        "iframes": len(collector.iframes),
        "tables": len(collector.tables),
        "videos": len(collector.videos),
        "audios": len(collector.audios),
    }

    return ScanResult(
        target=target,
        scanned_at=dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
        score=score,
        conformance_tier=_compute_tier(score),
        severity_counts=severity_counts,
        rules_checked=len(RULE_CATALOG),
        rules_failed=distinct_rules_failed,
        findings=findings,
        summary_metrics=metrics,
    )


def scan_target(target: str) -> ScanResult:
    """Scan a local HTML file path or http(s) URL."""
    if target.startswith(("http://", "https://")):
        req = urllib.request.Request(
            target,
            headers={"User-Agent": "EAA-Shield/1.0 (+https://github.com/eaa-shield)"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw_bytes = resp.read()
            charset = resp.headers.get_content_charset() or "utf-8"
            html_text = raw_bytes.decode(charset, errors="replace")
    else:
        path = Path(target)
        html_text = path.read_text(encoding="utf-8")
    return scan_html(html_text, target=target)


def render_text_report(result: ScanResult) -> str:
    """Format a human-readable CLI summary report."""
    lines = [
        "================================================================",
        "EAA-SHIELD | EU Accessibility Act (2019/882) & EN 301 549 Audit",
        "================================================================",
        f"Target           : {result.target}",
        f"Scanned At (UTC) : {result.scanned_at}",
        f"Readiness Score  : {result.score}/100 ({result.conformance_tier})",
        f"Rules Checked    : {result.rules_checked} | Distinct Rules Failed: {result.rules_failed}",
        (
            "Severity Counts  : "
            f"Critical={result.severity_counts['critical']}, "
            f"Serious={result.severity_counts['serious']}, "
            f"Moderate={result.severity_counts['moderate']}"
        ),
        "----------------------------------------------------------------",
    ]
    if not result.findings:
        lines.append("PASS: No automated EN 301 549 / WCAG 2.2 AA violations detected.")
    else:
        for idx, f in enumerate(result.findings, start=1):
            lines.append(
                f"[{idx}] {f.rule_id} ({f.severity.upper()}) | {f.clause} | Line {f.line}"
            )
            lines.append(f"    Issue   : {f.title}")
            lines.append(f"    Element : {f.element}")
            lines.append(f"    Fix     : {f.fix_snippet.splitlines()[0]}")
    lines.append("----------------------------------------------------------------")
    lines.append(
        "Note: Automated scanning is a baseline pre-audit and does not replace "
        "manual assistive-tech verification."
    )
    return "\n".join(lines)


def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m src.eaa_shield.scanner",
        description="EAA-Shield: EU Accessibility Act (2019/882) & EN 301 549 CLI Scanner",
    )
    parser.add_argument("target", help="Local HTML file path or http(s) URL to scan")
    parser.add_argument(
        "--format",
        choices=("text", "json", "agency-html"),
        default="text",
        help="Output report format (default: text)",
    )
    parser.add_argument(
        "--output",
        help="Optional file path to write the primary scan report (UTF-8)",
    )
    parser.add_argument(
        "--generate-statement",
        action="store_true",
        help="Also generate an EAA Annex V Accessibility Statement",
    )
    parser.add_argument(
        "--statement-output",
        default="annex-v-statement.md",
        help="Output path for the Annex V statement (default: annex-v-statement.md)",
    )
    parser.add_argument(
        "--statement-format",
        choices=("md", "html"),
        default="md",
        help="Format for Annex V statement (default: md)",
    )
    parser.add_argument(
        "--agency-name",
        default="Your Digital Agency",
        help="Agency name for white-label HTML report",
    )
    parser.add_argument(
        "--client-name",
        default="Client Website",
        help="Client or organization name for report and Annex V statement",
    )
    parser.add_argument(
        "--contact-email",
        default="accessibility@example.com",
        help="Accessibility feedback email for Annex V statement",
    )
    parser.add_argument(
        "--brand-color",
        default="#0f172a",
        help="Hex brand accent color for agency HTML report (default: #0f172a)",
    )
    parser.add_argument(
        "--fail-under",
        type=int,
        default=None,
        help="Exit with code 1 if Readiness Score is strictly below this threshold",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_arg_parser()
    args = parser.parse_args(argv)

    result = scan_target(args.target)

    if args.format == "json":
        rendered = json.dumps(result.to_dict(), indent=2)
    elif args.format == "agency-html":
        from .pro_kit import render_agency_html_report

        rendered = render_agency_html_report(
            result,
            agency_name=args.agency_name,
            client_name=args.client_name,
            brand_color=args.brand_color,
        )
    else:
        rendered = render_text_report(result)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
    else:
        print(rendered)

    if args.generate_statement:
        from .pro_kit import render_annex_v_statement

        stmt_fmt = args.statement_format
        if args.statement_output.lower().endswith(".html") and stmt_fmt == "md":
            stmt_fmt = "html"
        stmt = render_annex_v_statement(
            result,
            organization_name=args.client_name,
            contact_email=args.contact_email,
            format=stmt_fmt,
        )
        stmt_path = Path(args.statement_output)
        stmt_path.parent.mkdir(parents=True, exist_ok=True)
        stmt_path.write_text(stmt, encoding="utf-8")

    if args.fail_under is not None and result.score < args.fail_under:
        print(
            f"EAA compliance gate failed: score {result.score} < threshold {args.fail_under}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
