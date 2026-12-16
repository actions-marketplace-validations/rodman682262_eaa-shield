# EAA-Shield — $0 Organic Distribution & Launch Copy Pack

> **Note for Operator:** All copy below is Gumroad-only and zero-ban-risk (no outbound Reddit/HN cold-promo risk). Replace `[LIVE_SCANNER_URL]` and `[GITHUB_REPO_URL]` once `docs/checkout-config.js` is wired to your live Gumroad checkout links and GitHub Pages URL.

---

## 1. Gumroad Product Listing

### Product Title
`EAA-Shield: EU Accessibility Act (EN 301 549) Audit & White-Label Agency Kit`

### Subtitle
`Turn raw HTML into Print-PDF client audit reports, Directive (EU) 2019/882 Annex V legal statements, GitHub CI gates, and n8n drift alerts in 30 seconds.`

### Recommended Tags
`european-accessibility-act`, `en-301-549`, `wcag-2-2`, `accessibility-audit`, `a11y`, `web-agency`, `shopify-compliance`, `python-cli`, `github-actions`, `n8n`

### Pricing Tiers
- **Tier 1 — Pro Kit ($29 one-time)**
  - Best for solo SaaS founders, indie hackers, and freelance developers.
  - Includes: Full offline Python 3.12 CLI (`0` external dependencies), Print-PDF Executive HTML Report generator (`--format agency-html`), Directive (EU) 2019/882 Annex V Legal Statement generator (`.html` & `.md`), GitHub Actions CI Compliance Gate (`templates/eaa-compliance-gate.yml`), and n8n Accessibility Drift Monitor (`templates/n8n-eaa-drift-monitor.json`).
- **Tier 2 — Agency Unlimited White-Label Kit ($59 one-time)**
  - Best for Shopify/WordPress/SaaS agencies billing €500–€2,000+ per compliance audit.
  - Includes: Everything in Pro + unlimited client white-label branding rights (custom Agency & Client headers/footers), Agency EAA Audit Delivery SOP (`AGENCY_SOP_QUICKSTART.md`), and a Client Pitch & Remediation Sign-Off Checklist.

### Full Markdown Description (Gumroad)

```markdown
## Stop Shipping Raw JSON Logs to Non-Technical Clients

With **Directive (EU) 2019/882 (European Accessibility Act)** enforcement active across EU member states, e-commerce storefronts, SaaS checkouts, and digital agencies face real compliance pressure under **EN 301 549 v3.2.1** and **WCAG 2.2 AA**.

Most open-source accessibility scanners stop at a raw terminal dump or a noisy JSON file. Your client—or your legal compliance folder—needs two things developers hate building by hand:
1. A clean, **Print-PDF Executive Audit Report** with exact EN 301 549 clause citations and copy-paste remediation code.
2. A structured **Directive (EU) 2019/882 Annex V Accessibility Statement** ready for their footer.

**EAA-Shield** bridges that gap with a **100% offline, zero-dependency Python 3.12 toolkit** you own outright for a single one-time payment.

---

### What You Get Inside the Kit

- **Zero-Dependency Python 3.12 CLI Scanner** (`python -m src.eaa_shield.scanner`): Audits local HTML snapshots or live URLs (no browser CORS limits) against deterministic EN 301 549 / WCAG 2.2 AA rules (`9.3.1.1` lang, `9.2.4.2` title, `9.1.4.4` viewport zoom, `9.1.1.1` alt & filename alt, `9.1.3.1/9.3.3.2` form labels, `9.1.3.5` autocomplete, `9.4.1.2` empty buttons & iframes, `9.2.4.4` vague links, `9.2.4.6` heading order, `9.2.4.1` landmarks & skip links, `9.1.3.1` table headers, `9.1.4.2/9.1.2.2` media autoplay/captions, `9.2.4.3` positive tabindex, `9.2.4.7` focus suppression).
- **1-Click Print-PDF White-Label Executive Report (`--format agency-html`)**: Clean typography, 0–100 EAA Readiness Score, Critical/Serious/Moderate severity breakdown, and print-ready `@media print` CSS for instant Save-as-PDF client delivery.
- **Directive (EU) 2019/882 Annex V Legal Statement Generator**: Automatically populates `.html` and `.md` accessibility statement drafts mapped to your scan results.
- **GitHub Actions Compliance Gate (`eaa-compliance-gate.yml`)**: Block PR merges automatically when EN 301 549 scores fall below your `--fail-under` threshold.
- **n8n Drift Monitor Workflow (`n8n-eaa-drift-monitor.json`)**: Scheduled monitoring template to catch accessibility regressions after theme or CMS updates.
- **Agency White-Label License & SOP ($59 Tier)**: Unlimited client branding rights + step-by-step Agency Audit Delivery SOP.

### Transparent Scope Note
Disclaimer: Automated technical pre-check only; does not constitute legal advice or guaranteed EU EAA compliance. EAA-Shield automates deterministic DOM and structural EN 301 549 checks to accelerate triage, CI gating, and client reporting, and complements manual keyboard walkthroughs, assistive-technology testing (NVDA/VoiceOver/JAWS), and formal legal counsel.
```

---

## 2. GitHub Repository & GitHub Marketplace (`action.yml`) Listing Copy

### GitHub Repo Short Description (<= 160 chars)
`Zero-dependency EU Accessibility Act (Directive 2019/882 / EN 301 549) HTML scanner + browser preview. Built with Python 3.12 stdlib & vanilla JS.`

### Recommended Repository Topics
`european-accessibility-act`, `en-301-549`, `wcag`, `accessibility-audit`, `a11y`, `n8n`, `github-actions`

### GitHub Marketplace (`action.yml`) Listing Copy
- **Action Name:** `EAA-Shield: EU Accessibility Act (EN 301 549) PR Gate`
- **Category:** `Code quality` / `Testing`
- **Short Summary (<= 125 chars):** `Zero-dependency EN 301 549 / EU Accessibility Act HTML scanner & CI PR score gate in Python 3.12 stdlib.`
- **Marketplace Overview Copy:**
  ```markdown
  ## Gate Pull Requests Against Directive (EU) 2019/882 & EN 301 549

  **EAA-Shield** runs deterministic EN 301 549 / WCAG 2.2 AA structural checks on your built HTML artifacts (`dist/`, SSR snapshots, or staging URLs) using pure Python 3.12 stdlib—with zero `npm install`, zero `pip install`, and zero headless-browser bloat.

  ### Example Workflow Usage (`action.yml`)
  ```yaml
  - name: Run EAA-Shield Compliance Gate
    uses: ./
    with:
      target: "dist/index.html"
      fail-under: "85"
      format: "agency-html"
      output: "eaa-pr-report.html"
  ```

  ### Why Teams Use EAA-Shield in CI
  - **Sub-second execution:** Pure stdlib `html.parser`, zero container or Playwright startup overhead.
  - **Exact EN 301 549 mapping:** Reports map directly to clauses `9.1.1.1` through `9.4.1.2`.
  - **Honest scope:** Deterministic HTML pre-check for regression prevention; pair with manual keyboard & screen-reader QA before formal Annex V conformance claims.
  ```

---

## 3. Static SEO Checklist Strategy Notes ($0 Inbound Search Funnel)

1. **Zero-Ban-Risk Inbound Architecture**:
   - Instead of cold-posting outbound self-promotion links on developer forums or social news aggregators where account/domain ban risk is high, all organic traffic targets high-intent long-tail search queries via static HTML pages in `docs/`.
2. **Deployed Pillar Pages & Internal Linking**:
   - `docs/index.html` — Core Free Browser HTML Scanner (explicitly documented as *Browser Mode: Paste HTML Source*, paired with the Local CLI command for live URLs to eliminate CORS confusion) + Gumroad Pro/Agency Kit checkout.
   - `docs/shopify-eaa-compliance-checklist.html` — Targets Shopify Liquid & checkout queries (`9.1.3.5` autocomplete, `9.4.1.2` cart drawer icon buttons, `9.1.1.1` product alt text, `9.2.4.7` focus rings, Annex V statement).
   - `docs/wordpress-eaa-compliance-checklist.html` — Targets WordPress & WooCommerce queries (`9.2.4.1` skip links, `9.4.1.2` plugin iframe titles, `9.3.3.2` form labels, `9.2.4.6` heading hierarchy, CI/n8n drift monitoring).
   - `docs/saas-eu-accessibility-act-checklist.html` — Targets B2B SaaS engineering & procurement queries (onboarding forms, dashboard `<th>` tables, `9.2.4.3` tabindex, `action.yml` PR gates, Print-PDF audit reports).
   - `docs/sitemap.xml` & `docs/robots.txt` — Ensures search engines discover and index `index.html` plus all 3 checklist pages cleanly on GitHub Pages.
3. **Conversion Path**:
   - Every checklist page passes automated EN 301 549 checks (100/100 baseline), links directly to `./index.html#scanner` (free interactive proof-of-value) and `./index.html#pricing` (Gumroad $29 Pro / $59 Agency conversion), and displays the legal pre-check disclaimer in the footer.
4. **Next Operator Steps (One-Way Doors in `HUMAN_INBOX.md`)**:
   - Push `docs/` to GitHub and enable GitHub Pages.
   - Update `docs/sitemap.xml` and `docs/robots.txt` base URLs to match the live GitHub Pages URL, and submit `sitemap.xml` in Google Search Console.
   - Wire live Gumroad product URLs into `docs/checkout-config.js` via `.env`.
