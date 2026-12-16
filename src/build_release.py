"""Release packager for EAA-Shield Pro Kit v1.0.0."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.eaa_shield.pro_kit import render_agency_html_report, render_annex_v_statement
from src.eaa_shield.scanner import scan_html

DIST_DIR = ROOT_DIR / "dist"
ZIP_NAME = "eaa-shield-pro-kit-v1.0.0.zip"

SAMPLE_DEFECTIVE_CHECKOUT_HTML = """<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no, maximum-scale=1.0">
  <title></title>
  <style>
    a:focus, button:focus { outline: none; }
    .hero-btn { padding: 12px 20px; }
  </style>
</head>
<body>
  <header>
    <nav>
      <a href="/catalog">Catalog</a>
      <a href="/about">About</a>
      <a href="/faq">FAQ</a>
      <a href="/shipping">Shipping</a>
      <a href="/contact">Contact</a>
      <a href="/terms">read more</a>
    </nav>
  </header>

  <section class="checkout-shell">
    <h2>Express Checkout</h2>
    <h4>Shipping &amp; Payment Details</h4>

    <img src="banner.jpg">
    <img src="product-hero.webp" alt="IMG_4092.jpg">

    <form action="/checkout" method="post">
      <input type="text" id="full-name" name="full_name" placeholder="Full Name" tabindex="3">
      <input type="email" id="customer-email" name="email" placeholder="Email Address">
      <input type="tel" id="customer-phone" name="phone" placeholder="Phone Number">
      <input type="text" id="postal-code" name="postal_code" placeholder="Postal Code">
      <select name="country" id="country-select">
        <option value="DE">Germany</option>
        <option value="FR">France</option>
      </select>
      <button type="submit" style="outline: 0;"></button>
    </form>

    <table>
      <tr>
        <td>Subtotal</td>
        <td>EUR 149.00</td>
      </tr>
      <tr>
        <td>Shipping</td>
        <td>EUR 0.00</td>
      </tr>
    </table>

    <iframe src="https://payments.example.com/card-element"></iframe>

    <video autoplay src="product-walkthrough.mp4" width="480"></video>
  </section>
</body>
</html>
"""

AGENCY_SOP_QUICKSTART = """# EAA-Shield Agency SOP & Quickstart (v1.0.0)

Welcome to the **EAA-Shield Pro / Agency Kit** for EU Accessibility Act (Directive (EU) 2019/882) & EN 301 549 / WCAG 2.2 AA pre-audits.

## 1. Prerequisites
- Python **3.12+** (zero external dependencies; stdlib only).

## 2. Run a White-Label Client Pre-Audit (30 Seconds)
Generate an executive white-label HTML audit report and an Annex V Accessibility Statement draft in one command:

```bash
python -m src.eaa_shield.scanner https://client-store.example.com \\
  --format agency-html \\
  --output client-audit.html \\
  --agency-name "Nordic Digital Studio" \\
  --client-name "Client Store GmbH" \\
  --brand-color "#0f172a" \\
  --generate-statement \\
  --statement-output client-annex-v.md \\
  --contact-email "accessibility@client-store.example.com"
```

Open `client-audit.html` in Chrome/Edge and click **Export PDF** (or `Ctrl+P` / `Cmd+P` -> Save as PDF) to deliver a client-ready PDF audit.

## 3. Standard Agency Delivery Workflow
1. **Baseline Automated Scan**: Run EAA-Shield on key templates (Homepage, Product Page, Checkout, Account/Auth).
2. **Code Remediation Sprint**: Apply the before/after EN 301 549 code snippets from the report.
3. **Manual Assistive-Tech QA (Mandatory)**:
   - Keyboard-only navigation (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Esc`).
   - Screen-reader walkthrough (NVDA on Windows or VoiceOver on macOS).
   - Color contrast & 200%/400% zoom reflow check.
4. **Publish Annex V Statement**: Customize and publish `client-annex-v.md` / `.html` on `/accessibility-statement`.
5. **Continuous Drift Protection**:
   - Install `templates/eaa-compliance-gate.yml` into `.github/workflows/` to block PR regressions below score 85.
   - Import `templates/n8n-eaa-drift-monitor.json` into n8n for weekly production monitoring and Slack/webhook alerts.

## 4. Legal & Methodology Notice
Automated DOM scanning catches deterministic structural defects (~30-40% of WCAG 2.2 AA). Always pair EAA-Shield outputs with the manual assistive-technology checklist included in every Annex V statement before claiming full EN 301 549 conformity.
"""


def build_release() -> dict[str, Path]:
    """Generate sample client artifacts and package the Pro Kit release zip."""
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    sample_result = scan_html(
        SAMPLE_DEFECTIVE_CHECKOUT_HTML,
        target="https://demo-shop.example.eu/checkout",
    )

    sample_report_path = DIST_DIR / "sample-agency-report.html"
    sample_report_html = render_agency_html_report(
        sample_result,
        agency_name="Nordic Digital Studio",
        client_name="Demo EU Checkout Store",
        brand_color="#0f172a",
    )
    sample_report_path.write_text(sample_report_html, encoding="utf-8")

    sample_statement_path = DIST_DIR / "sample-annex-v-statement.md"
    sample_statement_md = render_annex_v_statement(
        sample_result,
        organization_name="Demo EU Checkout Store GmbH",
        contact_email="accessibility@demo-shop.example.eu",
        format="md",
    )
    sample_statement_path.write_text(sample_statement_md, encoding="utf-8")

    zip_path = DIST_DIR / ZIP_NAME
    files_to_package = [
        "src/eaa_shield/__init__.py",
        "src/eaa_shield/scanner.py",
        "src/eaa_shield/pro_kit.py",
        "templates/eaa-compliance-gate.yml",
        "templates/n8n-eaa-drift-monitor.json",
    ]

    with zipfile.ZipFile(zip_path, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel_path in files_to_package:
            abs_path = ROOT_DIR / rel_path
            if not abs_path.is_file():
                raise FileNotFoundError(f"Required release asset missing: {abs_path}")
            zf.write(abs_path, arcname=rel_path)
        zf.writestr("AGENCY_SOP_QUICKSTART.md", AGENCY_SOP_QUICKSTART.encode("utf-8"))

    return {
        "sample_report": sample_report_path,
        "sample_statement": sample_statement_path,
        "release_zip": zip_path,
    }


def main() -> int:
    outputs = build_release()
    for label, path in outputs.items():
        size = path.stat().st_size
        print(f"Built {label}: {path} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
