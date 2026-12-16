"""Comprehensive unit tests for EAA-Shield (EXP-001)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src import autonomy_loop, build_release
from src.eaa_shield.pro_kit import render_agency_html_report, render_annex_v_statement
from src.eaa_shield.scanner import main as scanner_main
from src.eaa_shield.scanner import scan_html

DEFECTIVE_HTML = """<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no, maximum-scale=1.5">
  <title>   </title>
  <style>
    a:focus { outline: none; }
  </style>
</head>
<body>
  <nav>
    <a href="/home">Home</a>
    <a href="/shop">Shop</a>
    <a href="/deals">Deals</a>
    <a href="/blog">Blog</a>
    <a href="/help">Help</a>
    <a href="/offer">click here</a>
    <a href="/empty"></a>
  </nav>
  <section>
    <h2>Catalog</h2>
    <h4>Featured Items</h4>
    <img src="hero.png">
    <img src="camera.jpg" alt="IMG_1234.jpg">
    <form>
      <input type="text" id="full-name" name="full_name" tabindex="2">
      <input type="email" id="contact-email" name="email">
      <select id="region" name="region"><option value="eu">EU</option></select>
      <textarea id="notes" name="notes"></textarea>
      <button type="submit" style="outline: 0;"></button>
    </form>
    <table>
      <tr><td>Plan</td><td>Price</td></tr>
    </table>
    <iframe src="https://pay.example.com/embed"></iframe>
    <video autoplay src="demo.mp4"></video>
    <audio autoplay src="jingle.mp3"></audio>
  </section>
</body>
</html>
"""

COMPLIANT_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Accessible Storefront Checkout</title>
  <style>
    a:focus-visible, button:focus-visible { outline: 3px solid #2563eb; }
  </style>
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header>
    <nav aria-label="Primary">
      <a href="/catalog">Browse Catalog</a>
    </nav>
  </header>
  <main id="main-content">
    <h1>Checkout</h1>
    <h2>Customer Information</h2>
    <img src="banner.webp" alt="Winter collection wool coat on display">
    <form>
      <label for="cust-name">Full Name</label>
      <input type="text" id="cust-name" name="full_name" autocomplete="name">
      <label for="cust-email">Email Address</label>
      <input type="email" id="cust-email" name="email" autocomplete="email">
      <label>
        Shipping Notes
        <textarea name="notes"></textarea>
      </label>
      <input type="hidden" name="csrf" value="abc">
      <button type="submit">Complete Order</button>
    </form>
    <table>
      <thead>
        <tr><th scope="col">Item</th><th scope="col">Total</th></tr>
      </thead>
      <tbody>
        <tr><td>Wool Coat</td><td>EUR 120.00</td></tr>
      </tbody>
    </table>
    <iframe src="https://pay.example.com" title="Secure payment frame"></iframe>
    <video controls muted>
      <source src="guide.mp4" type="video/mp4">
      <track kind="captions" src="guide.vtt" srclang="en" label="English">
    </video>
  </main>
</body>
</html>
"""


EXPECTED_DISCLAIMER = (
    "Disclaimer: Automated technical pre-check only; "
    "does not constitute legal advice or guaranteed EU EAA compliance."
)


class TestEAAShield(unittest.TestCase):
    def test_defective_html_catches_12_plus_rules_and_scores_below_65(self) -> None:
        result = scan_html(DEFECTIVE_HTML, target="defective.html")
        triggered_rules = {f.rule_id for f in result.findings}
        self.assertGreaterEqual(len(triggered_rules), 12)
        self.assertEqual(len(triggered_rules), 18)
        self.assertLess(result.score, 65)
        self.assertEqual(result.conformance_tier, "High EAA Enforcement Risk")
        self.assertGreater(result.severity_counts["critical"], 0)
        self.assertGreater(result.severity_counts["serious"], 0)
        self.assertGreater(result.severity_counts["moderate"], 0)
        for finding in result.findings:
            self.assertTrue(finding.fix_snippet.strip())
            self.assertIn("EN 301 549", finding.clause)

    def test_compliant_html_scores_95_plus_with_zero_critical_or_serious(self) -> None:
        result = scan_html(COMPLIANT_HTML, target="compliant.html")
        self.assertGreaterEqual(result.score, 95)
        self.assertEqual(result.conformance_tier, "Conformant Preview")
        self.assertEqual(result.severity_counts["critical"], 0)
        self.assertEqual(result.severity_counts["serious"], 0)
        self.assertEqual(len(result.findings), 0)

    def test_white_label_agency_html_report(self) -> None:
        result = scan_html(DEFECTIVE_HTML, target="https://client.example.eu/checkout")
        report_html = render_agency_html_report(
            result,
            agency_name="Alpine Web Partners",
            client_name="Velo Commerce GmbH",
            brand_color="#1d4ed8",
        )
        self.assertIn("Alpine Web Partners", report_html)
        self.assertIn("Velo Commerce GmbH", report_html)
        self.assertIn("@media print", report_html)
        self.assertIn("EN 301 549", report_html)
        self.assertIn("2019/882", report_html)
        self.assertIn("Before (Detected Markup)", report_html)
        self.assertIn("After (Recommended Remediation)", report_html)
        self.assertIn(EXPECTED_DISCLAIMER, report_html)
        self.assertIn("manual keyboard-only", report_html)

    def test_annex_v_statement_markdown_and_html(self) -> None:
        result = scan_html(DEFECTIVE_HTML, target="https://shop.example.eu")
        md_stmt = render_annex_v_statement(
            result,
            organization_name="Shop Example EU",
            contact_email="a11y@shop.example.eu",
            format="md",
        )
        self.assertIn("2019/882", md_stmt)
        self.assertIn("Annex V", md_stmt)
        self.assertIn("EN 301 549", md_stmt)
        self.assertIn("Screen Reader Verification", md_stmt)
        self.assertIn("Keyboard-Only Navigation", md_stmt)
        self.assertIn("does not constitute legal certification", md_stmt)
        self.assertIn(EXPECTED_DISCLAIMER, md_stmt)

        html_stmt = render_annex_v_statement(
            result,
            organization_name="Shop Example EU",
            contact_email="a11y@shop.example.eu",
            format="html",
        )
        self.assertIn("<!DOCTYPE html>", html_stmt)
        self.assertIn("2019/882", html_stmt)
        self.assertIn("Annex V", html_stmt)
        self.assertIn("Mandatory Manual Assistive-Technology Verification Checklist", html_stmt)
        self.assertIn(EXPECTED_DISCLAIMER, html_stmt)
        self.assertIn("manual assistive-tech testing", html_stmt)

    def test_templates_valid(self) -> None:
        n8n_path = ROOT_DIR / "templates" / "n8n-eaa-drift-monitor.json"
        n8n_data = json.loads(n8n_path.read_text(encoding="utf-8"))
        self.assertIn("name", n8n_data)
        self.assertIn("nodes", n8n_data)
        self.assertIn("connections", n8n_data)
        self.assertIs(n8n_data["active"], False)
        self.assertIn("settings", n8n_data)
        self.assertGreaterEqual(len(n8n_data["nodes"]), 5)

        gha_path = ROOT_DIR / "templates" / "eaa-compliance-gate.yml"
        gha_text = gha_path.read_text(encoding="utf-8")
        self.assertIn("--fail-under 85", gha_text)
        self.assertIn("--format agency-html", gha_text)
        self.assertIn("eaa-report.html", gha_text)
        self.assertIn("upload-artifact", gha_text)

    def test_build_release_creates_non_empty_zip_and_samples(self) -> None:
        outputs = build_release.build_release()
        zip_path = outputs["release_zip"]
        self.assertTrue(zip_path.is_file())
        self.assertGreater(zip_path.stat().st_size, 0)
        self.assertTrue(outputs["sample_report"].is_file())
        self.assertTrue(outputs["sample_statement"].is_file())

        with zipfile.ZipFile(zip_path, "r") as zf:
            names = set(zf.namelist())
            expected = {
                "src/eaa_shield/__init__.py",
                "src/eaa_shield/scanner.py",
                "src/eaa_shield/pro_kit.py",
                "templates/eaa-compliance-gate.yml",
                "templates/n8n-eaa-drift-monitor.json",
                "AGENCY_SOP_QUICKSTART.md",
            }
            self.assertTrue(expected.issubset(names), f"Missing zip entries: {expected - names}")

    def test_cli_execution_writes_outputs_and_enforces_fail_under(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            html_file = tmp_dir / "bad.html"
            html_file.write_text(DEFECTIVE_HTML, encoding="utf-8")
            report_file = tmp_dir / "report.html"
            stmt_file = tmp_dir / "statement.md"

            exit_code = scanner_main(
                [
                    str(html_file),
                    "--format",
                    "agency-html",
                    "--output",
                    str(report_file),
                    "--generate-statement",
                    "--statement-output",
                    str(stmt_file),
                    "--agency-name",
                    "Test Agency",
                    "--client-name",
                    "Test Client",
                    "--fail-under",
                    "85",
                ]
            )
            self.assertEqual(exit_code, 1)
            self.assertTrue(report_file.is_file())
            self.assertTrue(stmt_file.is_file())
            self.assertIn("Test Agency", report_file.read_text(encoding="utf-8"))
            self.assertIn("Annex V", stmt_file.read_text(encoding="utf-8"))

    def test_github_action_manifest_valid(self) -> None:
        action_path = ROOT_DIR / "action.yml"
        self.assertTrue(action_path.is_file(), "Root action.yml must exist")
        action_text = action_path.read_text(encoding="utf-8")
        self.assertIn('name: "EAA-Shield EU Accessibility Act Gate"', action_text)
        self.assertIn("runs:", action_text)
        self.assertIn('using: "composite"', action_text)
        self.assertIn("actions/setup-python@v5", action_text)
        self.assertIn("python -m src.eaa_shield.scanner", action_text)
        self.assertIn("GITHUB_STEP_SUMMARY", action_text)
        self.assertIn("Gumroad", action_text)

    def test_autonomy_loop_bootstrap_constraint_ok(self) -> None:
        status = autonomy_loop.run_cycle(sync_checkout=False)
        self.assertTrue(status["bootstrap_constraint_ok"])


if __name__ == "__main__":
    unittest.main()
