"""Pro Kit generators for EAA-Shield: White-Label Agency HTML Report & Annex V Statement."""

from __future__ import annotations

import html
import re

from .scanner import RULE_CATALOG, Finding, ScanResult

HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{3,8}$")


def _safe_brand_color(brand_color: str) -> str:
    candidate = (brand_color or "").strip()
    if HEX_COLOR_RE.match(candidate):
        return candidate
    return "#0f172a"


def _tier_colors(score: int) -> tuple[str, str]:
    if score >= 90:
        return ("#065f46", "#d1fae5")
    if score >= 65:
        return ("#92400e", "#fef3c7")
    return ("#991b1b", "#fee2e2")


def _severity_badge_style(severity: str) -> tuple[str, str]:
    sev = severity.lower()
    if sev == "critical":
        return ("#991b1b", "#fee2e2")
    if sev == "serious":
        return ("#9a3412", "#ffedd5")
    return ("#854d0e", "#fef9c3")


def render_agency_html_report(
    result: ScanResult,
    agency_name: str = "Your Digital Agency",
    client_name: str = "Client Website",
    brand_color: str = "#0f172a",
) -> str:
    """Render a white-label, print-ready Executive Client Audit Report in HTML."""
    accent = _safe_brand_color(brand_color)
    tier_fg, tier_bg = _tier_colors(result.score)

    esc_agency = html.escape(agency_name, quote=True)
    esc_client = html.escape(client_name, quote=True)
    esc_target = html.escape(result.target, quote=True)
    esc_date = html.escape(result.scanned_at, quote=True)
    esc_tier = html.escape(result.conformance_tier, quote=True)

    findings_by_rule: dict[str, list[Finding]] = {}
    for item in result.findings:
        findings_by_rule.setdefault(item.rule_id, []).append(item)

    clause_rows: list[str] = []
    for rule in RULE_CATALOG:
        rid = rule["rule_id"]
        hits = findings_by_rule.get(rid, [])
        status_label = f"FAIL ({len(hits)})" if hits else "PASS"
        status_cls = "status-fail" if hits else "status-pass"
        clause_rows.append(
            "<tr>"
            f"<td><code>{html.escape(rid)}</code></td>"
            f"<td>{html.escape(rule['clause'])}</td>"
            f"<td>{html.escape(rule['wcag'])}</td>"
            f"<td>{html.escape(rule['title'])}</td>"
            f"<td><span class='pill {status_cls}'>{status_label}</span></td>"
            "</tr>"
        )

    finding_cards: list[str] = []
    if not result.findings:
        finding_cards.append(
            "<div class='empty-pass'>"
            "<h3>No Automated EN 301 549 Violations Detected</h3>"
            "<p>All 18 baseline structural checks passed. Proceed with manual assistive-tech verification "
            "(screen reader, keyboard-only navigation, and color contrast inspection) before publishing your Annex V statement.</p>"
            "</div>"
        )
    else:
        for idx, item in enumerate(result.findings, start=1):
            sev_fg, sev_bg = _severity_badge_style(item.severity)
            finding_cards.append(
                "<article class='finding-card'>"
                "<div class='finding-header'>"
                f"<div><span class='finding-index'>#{idx}</span> "
                f"<strong>{html.escape(item.rule_id)}: {html.escape(item.title)}</strong></div>"
                f"<span class='sev-badge' style='color:{sev_fg};background:{sev_bg};'>"
                f"{html.escape(item.severity.upper())}</span>"
                "</div>"
                "<div class='finding-meta'>"
                f"<span><strong>Clause:</strong> {html.escape(item.clause)}</span>"
                f"<span><strong>Standard:</strong> {html.escape(item.wcag)}</span>"
                f"<span><strong>Line:</strong> {item.line}</span>"
                "</div>"
                f"<p class='finding-desc'>{html.escape(item.description)}</p>"
                "<div class='code-compare'>"
                "<div class='code-box code-before'>"
                "<div class='code-label'>Before (Detected Markup)</div>"
                f"<pre><code>{html.escape(item.element)}</code></pre>"
                "</div>"
                "<div class='code-box code-after'>"
                "<div class='code-label'>After (Recommended Remediation)</div>"
                f"<pre><code>{html.escape(item.fix_snippet)}</code></pre>"
                "</div>"
                "</div>"
                "</article>"
            )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc_agency} — EAA / EN 301 549 Accessibility Audit ({esc_client})</title>
  <style>
    :root {{
      --brand: {accent};
      --ink: #0f172a;
      --muted: #475569;
      --border: #e2e8f0;
      --surface: #f8fafc;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      color: var(--ink);
      background: #f1f5f9;
      line-height: 1.55;
    }}
    .page {{
      max-width: 1020px;
      margin: 28px auto;
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow: hidden;
      box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
    }}
    .topbar {{
      background: var(--brand);
      color: #ffffff;
      padding: 28px 36px;
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 24px;
    }}
    .topbar h1 {{
      margin: 6px 0 4px;
      font-size: 1.55rem;
      line-height: 1.25;
    }}
    .eyebrow {{
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      opacity: 0.85;
    }}
    .print-btn {{
      background: #ffffff;
      color: var(--brand);
      border: none;
      border-radius: 6px;
      padding: 10px 16px;
      font-weight: 700;
      cursor: pointer;
      white-space: nowrap;
    }}
    .skip-link {{
      position: absolute;
      left: -9999px;
      top: 8px;
      background: #ffffff;
      color: var(--brand);
      padding: 8px 12px;
      border-radius: 6px;
      font-weight: 700;
      text-decoration: none;
      z-index: 1000;
    }}
    .skip-link:focus {{ left: 16px; }}
    .content {{ padding: 32px 36px; }}
    .summary-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 14px;
      margin-bottom: 28px;
    }}
    .metric-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 16px;
    }}
    .metric-label {{
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--muted);
    }}
    .metric-value {{
      font-size: 1.7rem;
      font-weight: 800;
      margin-top: 6px;
    }}
    .tier-badge {{
      display: inline-block;
      margin-top: 8px;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
      color: {tier_fg};
      background: {tier_bg};
    }}
    h2 {{
      font-size: 1.18rem;
      margin: 28px 0 12px;
      padding-bottom: 8px;
      border-bottom: 2px solid var(--border);
    }}
    .risk-box {{
      background: #fffbeb;
      border-left: 4px solid #d97706;
      padding: 14px 18px;
      border-radius: 6px;
      margin-bottom: 24px;
      font-size: 0.94rem;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
      margin-bottom: 24px;
    }}
    th, td {{
      text-align: left;
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }}
    th {{
      background: var(--surface);
      font-weight: 700;
      color: var(--muted);
    }}
    .pill {{
      display: inline-block;
      padding: 2px 8px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 700;
      white-space: nowrap;
    }}
    .status-pass {{ background: #d1fae5; color: #065f46; }}
    .status-fail {{ background: #fee2e2; color: #991b1b; }}
    .finding-card {{
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 16px 18px;
      margin-bottom: 16px;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .finding-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }}
    .finding-index {{
      color: var(--muted);
      font-weight: 700;
      margin-right: 6px;
    }}
    .sev-badge {{
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 700;
    }}
    .finding-meta {{
      display: flex;
      flex-wrap: wrap;
      gap: 16px;
      font-size: 0.82rem;
      color: var(--muted);
      margin-top: 6px;
    }}
    .finding-desc {{
      margin: 10px 0 12px;
      font-size: 0.92rem;
    }}
    .code-compare {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }}
    .code-box {{
      border-radius: 8px;
      padding: 10px 12px;
      border: 1px solid var(--border);
      overflow-x: auto;
    }}
    .code-before {{ background: #fef2f2; border-color: #fecaca; }}
    .code-after {{ background: #f0fdf4; border-color: #bbf7d0; }}
    .code-label {{
      font-size: 0.74rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 6px;
      color: var(--muted);
    }}
    pre {{
      margin: 0;
      font-size: 0.8rem;
      white-space: pre-wrap;
      word-break: break-word;
    }}
    .disclaimer {{
      margin-top: 28px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 14px 18px;
      font-size: 0.85rem;
      color: var(--muted);
    }}
    .disclaimer p {{
      margin: 0 0 8px;
    }}
    .disclaimer p:last-child {{
      margin-bottom: 0;
    }}
    .empty-pass {{
      background: #f0fdf4;
      border: 1px solid #bbf7d0;
      border-radius: 10px;
      padding: 18px;
    }}
    @media print {{
      body {{ background: #ffffff; }}
      .page {{
        margin: 0;
        border: none;
        box-shadow: none;
        border-radius: 0;
      }}
      .print-btn {{ display: none !important; }}
      .topbar {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
      .pill, .sev-badge, .tier-badge, .code-before, .code-after {{
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
      }}
      h2 {{ page-break-after: avoid; }}
    }}
    @media (max-width: 780px) {{
      .summary-grid {{ grid-template-columns: 1fr 1fr; }}
      .code-compare {{ grid-template-columns: 1fr; }}
      .topbar {{ flex-direction: column; }}
    }}
  </style>
</head>
<body>
  <a class="skip-link" href="#report-main">Skip to audit report</a>
  <div class="page">
    <header class="topbar">
      <div>
        <div class="eyebrow">{esc_agency} — Executive Compliance Report</div>
        <h1>EU Accessibility Act (2019/882) &amp; EN 301 549 Pre-Audit</h1>
        <div>Client: <strong>{esc_client}</strong> &middot; Target: <code>{esc_target}</code> &middot; Scanned: {esc_date}</div>
      </div>
      <button type="button" class="print-btn" onclick="window.print()">Export PDF</button>
    </header>
    <main id="report-main" class="content">
      <section class="summary-grid" aria-label="Executive Summary">
        <div class="metric-card">
          <div class="metric-label">EAA Readiness Score</div>
          <div class="metric-value">{result.score}/100</div>
          <span class="tier-badge">{esc_tier}</span>
        </div>
        <div class="metric-card">
          <div class="metric-label">Critical Issues</div>
          <div class="metric-value">{result.severity_counts.get('critical', 0)}</div>
          <div class="metric-label">Weight: -12 pts each</div>
        </div>
        <div class="metric-card">
          <div class="metric-label">Serious Issues</div>
          <div class="metric-value">{result.severity_counts.get('serious', 0)}</div>
          <div class="metric-label">Weight: -7 pts each</div>
        </div>
        <div class="metric-card">
          <div class="metric-label">Moderate Issues</div>
          <div class="metric-value">{result.severity_counts.get('moderate', 0)}</div>
          <div class="metric-label">Rules Failed: {result.rules_failed}/{result.rules_checked}</div>
        </div>
      </section>

      <section class="risk-box">
        <strong>EU Directive (EU) 2019/882 Enforcement Context:</strong>
        Since <strong>28 June 2025</strong>, commercial e-commerce, banking, SaaS, and digital consumer services
        operating in the EU must conform to <strong>EN 301 549 / WCAG 2.2 Level AA</strong> and publish an
        <strong>Annex V Accessibility Statement</strong>. Non-compliance exposes businesses to Member State market
        surveillance orders, administrative fines, mandatory remediation deadlines, and public-procurement disqualification.
      </section>

      <h2>EN 301 549 Automated Clause Coverage ({result.rules_checked} Checks)</h2>
      <table>
        <thead>
          <tr>
            <th>Rule</th>
            <th>EN 301 549 Clause</th>
            <th>WCAG Mapping</th>
            <th>Requirement</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {"".join(clause_rows)}
        </tbody>
      </table>

      <h2>Prioritized Findings &amp; Code Remediation ({len(result.findings)})</h2>
      {"".join(finding_cards)}

      <aside class="disclaimer">
        <p><strong>Disclaimer: Automated technical pre-check only; does not constitute legal advice or guaranteed EU EAA compliance.</strong></p>
        <p><strong>Audit Scope &amp; Manual Verification:</strong> Prepared by <strong>{esc_agency}</strong> using
        EAA-Shield automated baseline rules. Automated scanning detects deterministic DOM and structural defects
        (approximately 30–40% of total WCAG 2.2 AA criteria) and does <em>not</em> replace manual keyboard-only
        navigation, screen-reader testing (NVDA/VoiceOver/JAWS), or visual contrast/cognitive review required
        for formal EN 301 549 certification.</p>
      </aside>
    </main>
  </div>
</body>
</html>
"""


def render_annex_v_statement(
    result: ScanResult,
    organization_name: str = "Organization Name",
    contact_email: str = "accessibility@example.com",
    format: str = "md",
) -> str:
    """Generate an EAA Directive (EU) 2019/882 Annex V & EN 301 549 Accessibility Statement."""
    fmt = format.lower().strip()
    if fmt not in ("md", "html"):
        raise ValueError(f"Unsupported format {format!r}; expected 'md' or 'html'.")

    status_summary = (
        f"**{result.conformance_tier}** (Automated Baseline Score: **{result.score}/100**, "
        f"Critical: {result.severity_counts.get('critical', 0)}, "
        f"Serious: {result.severity_counts.get('serious', 0)}, "
        f"Moderate: {result.severity_counts.get('moderate', 0)})"
    )

    if result.findings:
        gap_lines_md = "\n".join(
            f"- **{f.clause} ({f.rule_id}, {f.severity.upper()})**: {f.title} — Line {f.line} (`{f.element}`)"
            for f in result.findings
        )
    else:
        gap_lines_md = (
            "- No automated EN 301 549 baseline violations detected on the scanned target. "
            "Confirm remaining manual criteria below prior to formal publication."
        )

    manual_checklist_md = "\n".join(
        [
            "- [ ] **Screen Reader Verification (NVDA / VoiceOver / JAWS)**: Complete primary user journeys (navigation, forms, checkout/auth) using audio output only.",
            "- [ ] **Keyboard-Only Navigation**: Traverse every interactive control via `Tab`, `Shift+Tab`, `Enter`, `Space`, and `Escape` with visible focus indicators and zero keyboard traps.",
            "- [ ] **Color Contrast & Zoom Verification**: Verify >= 4.5:1 normal text contrast, >= 3:1 large text/UI component contrast, and clean reflow at 200% / 400% zoom.",
            "- [ ] **Multimedia & Error Recovery**: Verify human-reviewed captions/transcripts and clear inline form error suggestions.",
        ]
    )

    md_doc = f"""# Accessibility Statement — Directive (EU) 2019/882 (Annex V) & EN 301 549

**Organization:** {organization_name}  
**Service / Target Scanned:** `{result.target}`  
**Assessment Timestamp (UTC):** {result.scanned_at}  
**Feedback Contact:** {contact_email}

---

## 1. General Description of the Service
{organization_name} is committed to ensuring digital accessibility for persons with disabilities in accordance with the **European Accessibility Act (Directive (EU) 2019/882, Annex V)** and the harmonized European standard **EN 301 549 (WCAG 2.2 Level AA)**.

## 2. Conformance Status
Current automated pre-audit status: {status_summary}.

## 3. Non-Accessible Content & Remediation Backlog
The following items were identified during the automated EN 301 549 baseline check and are scheduled for remediation:

{gap_lines_md}

## 4. Mandatory Manual Assistive-Technology Verification Checklist
Before declaring full conformity under EU 2019/882 Annex V, the organization must complete and record the following manual checks:

{manual_checklist_md}

## 5. Feedback & Enforcement Procedure
If you encounter accessibility barriers on `{result.target}` or require information in an accessible format, please contact **{organization_name}** at **{contact_email}**.  
If you do not receive a satisfactory response within your national statutory timeframe, you may escalate to your competent **Member State Market Surveillance / Enforcement Authority** under Directive (EU) 2019/882.

## 6. Legal & Methodology Disclaimer
**Disclaimer: Automated technical pre-check only; does not constitute legal advice or guaranteed EU EAA compliance.**

This statement was drafted from an **automated baseline pre-audit** executed by EAA-Shield. Automated scanning checks deterministic HTML/DOM structure only and **does not constitute legal certification or complete EN 301 549 compliance** without the manual assistive-technology verification above.
"""

    if fmt == "md":
        return md_doc

    # HTML output
    esc_org = html.escape(organization_name, quote=True)
    esc_email = html.escape(contact_email, quote=True)
    esc_target = html.escape(result.target, quote=True)
    esc_date = html.escape(result.scanned_at, quote=True)
    esc_tier = html.escape(result.conformance_tier, quote=True)

    if result.findings:
        gap_items_html = "".join(
            f"<li><strong>{html.escape(f.clause)} ({html.escape(f.rule_id)}, {html.escape(f.severity.upper())})</strong>: "
            f"{html.escape(f.title)} — Line {f.line} (<code>{html.escape(f.element)}</code>)</li>"
            for f in result.findings
        )
    else:
        gap_items_html = (
            "<li>No automated EN 301 549 baseline violations detected on the scanned target. "
            "Confirm manual criteria below prior to formal publication.</li>"
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Accessibility Statement (EU 2019/882 Annex V) — {esc_org}</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      max-width: 820px;
      margin: 36px auto;
      padding: 0 20px;
      color: #0f172a;
      line-height: 1.6;
    }}
    h1, h2 {{ color: #0f172a; }}
    .meta {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 14px 18px;
      margin-bottom: 24px;
    }}
    .disclaimer {{
      background: #fffbeb;
      border-left: 4px solid #d97706;
      padding: 12px 16px;
      margin-top: 24px;
      font-size: 0.92rem;
    }}
    .disclaimer p {{
      margin: 0 0 8px;
    }}
    .disclaimer p:last-child {{
      margin-bottom: 0;
    }}
  </style>
</head>
<body>
  <main id="main-content">
    <h1>Accessibility Statement — Directive (EU) 2019/882 (Annex V) &amp; EN 301 549</h1>
    <div class="meta">
      <div><strong>Organization:</strong> {esc_org}</div>
      <div><strong>Target Assessed:</strong> <code>{esc_target}</code></div>
      <div><strong>Assessment Timestamp (UTC):</strong> {esc_date}</div>
      <div><strong>Feedback Contact:</strong> <a href="mailto:{esc_email}">{esc_email}</a></div>
    </div>

    <h2>1. General Description of the Service</h2>
    <p>{esc_org} is committed to ensuring digital accessibility for persons with disabilities in accordance with the
    <strong>European Accessibility Act (Directive (EU) 2019/882, Annex V)</strong> and <strong>EN 301 549 (WCAG 2.2 Level AA)</strong>.</p>

    <h2>2. Conformance Status</h2>
    <p>Current automated baseline status: <strong>{esc_tier}</strong> (Score: <strong>{result.score}/100</strong>;
    Critical: {result.severity_counts.get('critical', 0)},
    Serious: {result.severity_counts.get('serious', 0)},
    Moderate: {result.severity_counts.get('moderate', 0)}).</p>

    <h2>3. Non-Accessible Content &amp; Remediation Backlog</h2>
    <ul>{gap_items_html}</ul>

    <h2>4. Mandatory Manual Assistive-Technology Verification Checklist</h2>
    <ul>
      <li><strong>Screen Reader Verification (NVDA / VoiceOver / JAWS):</strong> Complete primary user journeys using audio output only.</li>
      <li><strong>Keyboard-Only Navigation:</strong> Verify Tab/Shift+Tab/Enter/Space/Escape traversal with visible focus indicators and zero traps.</li>
      <li><strong>Color Contrast &amp; Zoom Verification:</strong> Confirm &ge; 4.5:1 normal text contrast, &ge; 3:1 UI contrast, and clean 200%/400% zoom reflow.</li>
      <li><strong>Multimedia &amp; Error Recovery:</strong> Verify human-reviewed captions/transcripts and clear inline form error guidance.</li>
    </ul>

    <h2>5. Feedback &amp; Enforcement Procedure</h2>
    <p>Report accessibility barriers to <a href="mailto:{esc_email}">{esc_email}</a>. Unresolved issues may be escalated
    to your competent Member State Market Surveillance Authority under Directive (EU) 2019/882.</p>

    <aside class="disclaimer">
      <p><strong>Disclaimer: Automated technical pre-check only; does not constitute legal advice or guaranteed EU EAA compliance.</strong></p>
      <p><strong>Manual Verification Notice:</strong> Generated from an automated baseline pre-audit by EAA-Shield.
      Automated scanning does not constitute legal certification or full EN 301 549 conformance without manual assistive-tech testing.</p>
    </aside>
  </main>
</body>
</html>
"""
