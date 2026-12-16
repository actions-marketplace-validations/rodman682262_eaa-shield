"""EAA-Shield: Zero-dependency EU Accessibility Act (2019/882) & EN 301 549 / WCAG 2.2 AA Scanner."""

from __future__ import annotations

from typing import Any

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "Finding",
    "ScanResult",
    "scan_html",
    "scan_target",
    "render_agency_html_report",
    "render_annex_v_statement",
]


def __getattr__(name: str) -> Any:
    if name in {"Finding", "ScanResult", "scan_html", "scan_target"}:
        from . import scanner

        return getattr(scanner, name)
    if name in {"render_agency_html_report", "render_annex_v_statement"}:
        from . import pro_kit

        return getattr(pro_kit, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
