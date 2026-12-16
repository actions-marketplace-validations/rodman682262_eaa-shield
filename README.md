# EAA-Shield

**Zero-dependency EU Accessibility Act (Directive 2019/882) & EN 301 549 / WCAG 2.2 AA Scanner, White-Label Agency Report & Annex V Statement Generator.**

> **[Try Free Browser Scanner](https://rodman682262.github.io/eaa-shield/)** · **[Get Pro ($29) / Agency White-Label ($59) Kit](https://rodmankkk.gumroad.com/l/hzropv)** · **[v1.0.0 Release](https://github.com/rodman682262/eaa-shield/releases/tag/v1.0.0)**

Built in pure **Python 3.12 stdlib** (zero `pip` or `npm` dependencies) for EU/US freelance developers, Shopify/Webflow agencies, and SaaS founders who need fast, repeatable pre-audits, CI PR gates, and client-ready compliance deliverables.

### 1-Click Copy: GitHub Actions PR Compliance Gate
```yaml
- name: Run EAA-Shield Compliance Gate
  uses: rodman682262/eaa-shield@v1.0.0
  with:
    target: "docs/index.html"
    fail_under: "85"
    output_report: "eaa-report.html"
```

---

## Why EU 2019/882 & EN 301 549 Matter Now

Since **28 June 2025**, the **European Accessibility Act (Directive (EU) 2019/882)** requires e-commerce storefronts, SaaS platforms, banking/checkout flows, and digital consumer services serving EU users to conform to **EN 301 549** (mapped to **WCAG 2.2 Level AA**) and publish an **Annex V Accessibility Statement**.

Most existing accessibility tools either:
- Output noisy raw axe/Lighthouse dumps without **EN 301 549 clause mapping** or **Annex V legal statements**, or
- Require heavy headless-browser stacks or expensive monthly SaaS contracts just to gate a pull request or audit a client checkout template.

**EAA-Shield** bridges that gap in a single zero-dependency Python 3.12 toolkit.

---

## Quickstart CLI Usage

Scan any local HTML file or live URL (`http://` / `https://`) with Python 3.12+:

```bash
# 1. Terminal audit summary
python -m src.eaa_shield.scanner path/to/checkout.html

# 2. Scan a live URL and fail CI if EAA Readiness Score < 85
python -m src.eaa_shield.scanner https://example.com --fail-under 85

# 3. Export structured JSON for dashboards or automation
python -m src.eaa_shield.scanner index.html --format json --output eaa-results.json

# 4. Generate a White-Label Agency HTML Report (1-click Print-to-PDF) + Annex V Statement
python -m src.eaa_shield.scanner https://client-store.example.com \
  --format agency-html \
  --output client-audit.html \
  --agency-name "Your Digital Agency" \
  --client-name "Client Store GmbH" \
  --brand-color "#0f172a" \
  --generate-statement \
  --statement-output annex-v-statement.md \
  --contact-email "accessibility@client-store.example.com"
```

---

## 18 Automated EN 301 549 / WCAG 2.2 AA Checks

| Rule | EN 301 549 Clause | Severity | Check Description |
| :--- | :--- | :--- | :--- |
| `EAA-01` | `9.3.1.1` | Serious | Missing or empty `<html lang>` attribute |
| `EAA-02` | `9.2.4.2` | Serious | Missing or empty `<title>` element |
| `EAA-03` | `9.1.4.4` | Critical | Viewport disables zoom (`user-scalable=no` or `maximum-scale < 2`) |
| `EAA-04` | `9.1.1.1` | Critical | `<img>` missing `alt` attribute |
| `EAA-05` | `9.1.1.1` | Moderate | `<img>` uses raw filename in `alt` (`.jpg`, `.png`, `.webp`, `IMG_`, etc.) |
| `EAA-06` | `9.1.3.1 / 9.3.3.2` | Critical | Form `<input>`/`<select>`/`<textarea>` missing `<label>`, `aria-label`, or `aria-labelledby` |
| `EAA-07` | `9.1.3.5` | Moderate | Checkout/identity inputs (`email`, `tel`, `postal`, `name`, `address`) missing `autocomplete` |
| `EAA-08` | `9.4.1.2` | Critical | Empty `<button>` without accessible text, `aria-label`, or `aria-labelledby` |
| `EAA-09` | `9.2.4.4` | Serious | `<a>` link missing accessible text or using generic text (`click here`, `read more`, etc.) |
| `EAA-10` | `9.1.3.1 / 9.2.4.6` | Serious | Missing primary `<h1>` or skipped heading levels (`h1 -> h3`) |
| `EAA-11` | `9.2.4.1` | Serious | Missing `<main>` landmark (or `role="main"`) |
| `EAA-12` | `9.2.4.1` | Moderate | Missing skip-navigation link (`<a href="#...">`) near top of body |
| `EAA-13` | `9.4.1.2` | Serious | `<iframe>` missing non-empty `title` attribute |
| `EAA-14` | `9.1.3.1` | Serious | Data `<table>` missing `<th>` header cells |
| `EAA-15` | `9.1.4.2` | Serious | `<video>`/`<audio>` using unmuted `autoplay` |
| `EAA-16` | `9.1.2.2` | Critical | `<video>` missing `<track kind="captions">` |
| `EAA-17` | `9.2.4.3` | Moderate | Positive `tabindex > 0` disrupting keyboard focus order |
| `EAA-18` | `9.2.4.7` | Serious | Inline `style=` or `<style>` removing `outline` without `:focus-visible` |

### Scoring & Conformance Tiers
- Starts at **100** (`critical = -12`, `serious = -7`, `moderate = -4`, clamped `0..100`).
- **90–100**: `Conformant Preview`
- **65–89**: `Partially Conformant`
- **0–64**: `High EAA Enforcement Risk`

---

## GitHub Marketplace Action (`action.yml`)

Gate pull requests and deployments directly in GitHub Actions using the composite action (`action.yml`):

```yaml
name: EAA Accessibility Gate
on: [pull_request]

jobs:
  eaa-gate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Run EAA-Shield Gate
        id: eaa
        uses: rodman682262/eaa-shield@v1.0.0
        with:
          target: "docs/index.html"
          fail_under: "85"
          output_report: "eaa-report.html"

      - name: Upload EAA-Shield Report
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: eaa-report
          path: ${{ steps.eaa.outputs.report_path }}
```

### Action Inputs & Outputs
- **Inputs**:
  - `target` (required, default `"docs/index.html"`): Local HTML file path or `http(s)` URL to scan.
  - `fail_under` (optional, default `"85"`): Minimum EAA Readiness Score required to pass.
  - `output_report` (optional, default `"eaa-report.html"`): Path to write the HTML audit report.
- **Outputs**:
  - `score`: Computed EAA Readiness Score (`0–100`).
  - `report_path`: Path to the generated HTML report.

---

## Pro / Agency Kit Contents & Distribution

Available via **GitHub Marketplace (`action.yml`)** for CI/CD gating and **[Gumroad ($29 Pro / $59 Agency White-Label)](https://rodmankkk.gumroad.com/l/hzropv)** for the full turnkey **EAA-Shield Pro / Agency Kit**.

Package everything cleanly with `python src/build_release.py` to generate `dist/eaa-shield-pro-kit-v1.0.0.zip` and sample deliverables:

- `action.yml` — GitHub Marketplace composite action for automated EN 301 549 PR gating
- `src/eaa_shield/scanner.py` — Core 18-rule EN 301 549 CLI scanner (`text`, `json`, `agency-html`)
- `src/eaa_shield/pro_kit.py`:
  - `render_agency_html_report()` — White-label client audit report with `@media print` CSS for 1-click PDF export, EU 2019/882 risk overview, EN 301 549 clause table, and before/after code snippets
  - `render_annex_v_statement()` — Dynamic Directive (EU) 2019/882 **Annex V** statement generator (`.md` & `.html`) with a mandatory manual assistive-tech verification checklist
- `templates/eaa-compliance-gate.yml` — GitHub Actions PR compliance gate (`--fail-under 85`) with automatic HTML artifact upload
- `templates/n8n-eaa-drift-monitor.json` — Importable n8n workflow (`Schedule Trigger` -> `HTTP Request` -> `Code` EAA check -> `IF` score < 85 -> `Webhook` alert)
- `AGENCY_SOP_QUICKSTART.md` — Turnkey agency delivery SOP included inside the release archive

---

## Automated vs. Manual Audit Disclaimer

> **Disclaimer: Automated technical pre-check only; does not constitute legal advice or guaranteed EU EAA compliance.**
>
> Automated DOM/HTML scanning can only verify deterministic structural rules (roughly 30–40% of WCAG 2.2 AA). Always complete manual keyboard-only testing, screen-reader verification (NVDA/VoiceOver/JAWS), and color contrast checks before publishing a formal Directive (EU) 2019/882 / EN 301 549 Annex V conformance claim.
