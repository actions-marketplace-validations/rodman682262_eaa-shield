# EAA-Shield — $0 Organic Distribution & Launch Copy Pack

> **Note for Operator:** All copy below is ready to paste once `docs/checkout-config.js` is wired to your live Polar.sh / Gumroad checkout links and GitHub Pages URL. Replace `[LIVE_SCANNER_URL]` and `[GITHUB_REPO_URL]` before posting.

---

## 1. Polar.sh / Gumroad Product Listing

### Product Title
`EAA-Shield: EU Accessibility Act (EN 301 549) Audit & White-Label Agency Kit`

### Subtitle
`Turn raw HTML into Print-PDF client audit reports, Directive (EU) 2019/882 Annex V legal statements, GitHub CI gates, and n8n drift alerts in 30 seconds.`

### Recommended Tags
`european-accessibility-act`, `en-301-549`, `wcag-2-2`, `accessibility-audit`, `a11y`, `web-agency`, `shopify-compliance`, `python-cli`, `github-actions`, `n8n`

### Pricing Tiers
- **Tier 1 — Pro Kit ($29 one-time)**
  - Best for solo SaaS founders, indie hackers, and freelance developers.
  - Includes: Full offline Python 3.12 CLI (`0` external dependencies), Print-PDF Executive HTML Report generator (`--format agency-html`), Directive (EU) 2019/882 Annex V Legal Statement generator (`.html` & `.md`), GitHub Actions CI Compliance Gate (`eaa-gate.yml`), and n8n Accessibility Drift Monitor (`n8n-eaa-drift-monitor.json`).
- **Tier 2 — Agency Unlimited White-Label Kit ($59 one-time)**
  - Best for Shopify/Webflow/SaaS agencies billing €500–€2,000+ per compliance audit.
  - Includes: Everything in Pro + unlimited client white-label branding rights (custom Agency & Client headers/footers), Agency EAA Audit Delivery SOP, and a Client Pitch & Remediation Sign-Off Checklist.

### Full Markdown Description (Polar.sh / Gumroad)

```markdown
## Stop Shipping Raw JSON Logs to Non-Technical Clients

With **Directive (EU) 2019/882 (European Accessibility Act)** enforcement active across EU member states, e-commerce storefronts, SaaS checkouts, and digital agencies face real compliance pressure under **EN 301 549 v3.2.1** and **WCAG 2.2 AA**.

Most open-source accessibility scanners stop at a raw terminal dump or a noisy JSON file. Your client—or your legal compliance folder—needs two things developers hate building by hand:
1. A clean, **Print-PDF Executive Audit Report** with exact EN 301 549 clause citations and copy-paste remediation code.
2. A structured **Directive (EU) 2019/882 Annex V Accessibility Statement** ready for their footer.

**EAA-Shield** bridges that gap with a **100% offline, zero-dependency Python 3.12 toolkit** you own outright for a single one-time payment.

---

### What You Get Inside the Kit

- **Zero-Dependency Python 3.12 CLI Scanner** (`python -m src.eaa_shield.scanner`): Audits local HTML snapshots or build outputs against 14 deterministic EN 301 549 / WCAG 2.2 AA rules (`9.3.1.1` lang, `9.1.4.4` viewport zoom, `9.1.1.1` alt & filename alt, `9.1.3.1/9.3.3.2` form labels, `9.1.3.5` autocomplete, `9.4.1.2` empty buttons & iframes, `9.2.4.4` vague links, `9.2.4.6` heading order, `9.2.4.1` landmarks & skip links, `9.1.3.1` table headers, `9.1.4.2` media autoplay/captions, `9.2.4.3` positive tabindex, `9.2.4.7` focus suppression).
- **1-Click Print-PDF White-Label Executive Report (`--format agency-html`)**: Clean typography, 0–100 EAA Readiness Score, Critical/Serious/Moderate severity breakdown, and print-ready `@media print` CSS for instant Save-as-PDF client delivery.
- **Directive (EU) 2019/882 Annex V Legal Statement Generator**: Automatically populates `.html` and `.md` accessibility statement drafts mapped to your scan results.
- **GitHub Actions Compliance Gate (`eaa-gate.yml`)**: Block PR merges automatically when Critical EN 301 549 blockers are introduced.
- **n8n Drift Monitor Workflow (`n8n-eaa-drift-monitor.json`)**: Scheduled monitoring template to catch accessibility regressions after theme or CMS updates.
- **Agency White-Label License & SOP ($59 Tier)**: Unlimited client branding rights + step-by-step Agency Audit Delivery SOP and client pitch checklist.

### Transparent Scope Note
EAA-Shield automates deterministic DOM and structural EN 301 549 checks to accelerate triage, CI gating, and client reporting. It complements—and does not replace—manual keyboard walkthroughs, assistive-technology testing (NVDA/VoiceOver/JAWS), and formal legal counsel.
```

---

## 2. GitHub Repository Metadata

### Short Description (<= 160 chars)
`Zero-dependency EU Accessibility Act (Directive 2019/882 / EN 301 549) HTML scanner + browser preview. Built with Python 3.12 stdlib & vanilla JS.`

### Recommended Topics
`european-accessibility-act`, `en-301-549`, `wcag`, `accessibility-audit`, `a11y`, `n8n`, `github-actions`

---

## 3. Value-First Community Launch Drafts

### Draft A — `r/webdev`
**Title:** `I built a zero-dependency EN 301 549 / EU Accessibility Act HTML scanner that runs 100% in your browser (no tracking, no npm install)`

**Body:**
> With EU Accessibility Act (Directive 2019/882) enforcement hitting e-commerce checkouts and SaaS dashboards, I noticed most agencies and freelancers get stuck in the same loop: running Lighthouse/axe gives you a wall of JSON, but clients actually ask for an **EN 301 549 clause breakdown** and an **Annex V Accessibility Statement** draft.
>
> I put together **EAA-Shield**—a small open-core tool built purely with vanilla HTML/JS (`DOMParser`) and Python 3.12 stdlib (zero pip/npm dependencies).
>
> **What the free browser tool & open-core CLI check deterministically:**
> - `9.3.1.1` Missing `<html>` `lang` attribute
> - `9.1.4.4` Disabled pinch-zoom (`user-scalable=no` / `maximum-scale < 2`)
> - `9.1.1.1` Missing `alt` attributes AND raw-filename alt text (e.g., `alt="hero_banner.png"`)
> - `9.1.3.1 / 9.3.3.2` Unlabeled inputs (relying solely on `placeholder`)
> - `9.1.3.5` Missing `autocomplete` on identity/email/phone fields
> - `9.4.1.2` Empty icon `<button>`s and untitled `<iframe>` payment embeds
> - `9.2.4.1 / 9.2.4.6 / 9.2.4.7` Missing `<main>`/skip links, skipped heading levels, and `outline: none` focus suppression
>
> You can paste any checkout snippet or page HTML into the live client-side scanner here (nothing leaves your browser): [LIVE_SCANNER_URL]
> Source / Python CLI: [GITHUB_REPO_URL]
>
> *Caveat:* Automated DOM checks only catch deterministic rules—you still need manual keyboard tabbing and NVDA/VoiceOver checks for full conformance. Feedback on the rule mappings or false positives is super welcome! (There's also an optional paid $29/$59 pack for white-label Print-PDF reports & n8n/CI templates, but the browser scanner and CLI core are free.)

---

### Draft B — `r/shopify`
**Title:** `Free browser check: 5 EN 301 549 / EU Accessibility Act mistakes hiding in most Shopify checkout & cart drawers`

**Body:**
> If your store sells into the EU, the European Accessibility Act (Directive 2019/882) maps directly to **EN 301 549 / WCAG 2.2 AA**—and theme edits + third-party cart/upsell apps quietly break compliance all the time.
>
> Looking across typical storefront HTML, these 5 issues pop up constantly:
> 1. **Empty icon buttons** in the header cart/search drawer (`<button><svg>...</svg></button>` with no `aria-label`).
> 2. **Placeholder-only inputs** in newsletter/checkout modals (screen readers lose the label as soon as someone types).
> 3. **Pinch-zoom locked** (`user-scalable=no` in `theme.liquid`).
> 4. **Filename alt text** synced from suppliers (`alt="IMG_4029.jpg"`).
> 5. **Focus rings stripped** (`*:focus { outline: none; }`) in custom CSS overrides.
>
> I built a 100% client-side HTML scanner that lets you paste any rendered page source (`Ctrl+U` -> copy) and get an instant **0–100 EAA Readiness Score** mapped to exact EN 301 549 clauses, with copy-paste fixes: [LIVE_SCANNER_URL]
>
> Nothing is uploaded—it parses locally in your browser. Hope it saves a few store owners and theme devs an afternoon of manual inspection!

---

### Draft C — `r/freelance`
**Title:** `How I packaged EU Accessibility Act (EN 301 549) pre-audits into a repeatable client deliverable without enterprise SaaS bloat`

**Body:**
> A lot of EU-facing SMBs and Shopify stores are scrambling for EU Accessibility Act (Directive 2019/882) checks right now, and most freelancers I talk to either turn down the work or spend 4 hours manually formatting Lighthouse screenshots into a Google Doc.
>
> To speed up my own triage workflow, I built **EAA-Shield**:
> - A **free live browser scanner** ([LIVE_SCANNER_URL]) + **zero-dependency Python CLI** ([GITHUB_REPO_URL]) that checks raw HTML against 14 deterministic EN 301 549 clauses (`9.3.1.1` through `9.4.1.2`) and gives exact code fixes.
> - For client handoffs, I also bundled a **$29/$59 Pro & Agency White-Label Kit** that outputs Print-PDF Executive Reports, Directive 2019/882 Annex V accessibility statement drafts, a GitHub Actions PR gate, and an n8n drift-monitoring workflow.
>
> Even if you only use the free browser scanner for discovery calls, pasting a prospect's homepage HTML and walking them through their Critical blockers (like unlabeled checkout fields or disabled zoom) makes the value of a remediation retainer obvious in 2 minutes.
>
> Happy to share the checklist or hear how other freelancers are scoping accessibility retainers!

---

### Draft D — `Show HN`
**Title:** `Show HN: EAA-Shield – Zero-dependency EN 301 549 / EU Accessibility Act HTML scanner`

**Body:**
> Hi HN,
>
> I built **EAA-Shield**, a zero-dependency EN 301 549 (EU Accessibility Act / Directive 2019/882) pre-audit scanner in vanilla JS (`DOMParser`) and Python 3.12 stdlib.
>
> Live client-side scanner (zero external requests, zero trackers): [LIVE_SCANNER_URL]
> Open-core Python CLI: [GITHUB_REPO_URL]
>
> **Why build this?**
> Existing accessibility tools like axe-core and Lighthouse are great for engineering teams, but agencies and indie SaaS founders dealing with EU 2019/882 compliance keep hitting two gaps:
> 1. Mapping findings directly to **EN 301 549 clauses** (`9.3.1.1`, `9.1.4.4`, `9.1.3.5`, `9.4.1.2`, etc.) rather than generic best-practice buckets.
> 2. Translating deterministic DOM issues into a **Print-PDF executive summary** and an **Annex V accessibility statement** draft.
>
> **Technical choices:**
> - **Zero dependencies**: Runs purely on Python 3.12 stdlib (`html.parser`) on the CLI and native `DOMParser` in the single-file browser UI—no Node build step, no `pip install`, no external fonts or analytics.
> - **Honest automation boundary**: It only claims coverage for deterministic DOM/structural checks (language tags, viewport zoom locks, unlabeled controls, missing autocomplete on identity fields, empty buttons, untitled iframes, vague links, heading skips, landmarks, table headers, media captions/autoplay, positive tabindex, and `outline: none`). It explicitly flags that manual keyboard & screen-reader testing is still required.
>
> The open-core scanner and CLI are free; there is an optional paid Pro/Agency pack ($29/$59) for white-label Print-PDF reports, Annex V export templates, a GitHub Action gate, and an n8n drift monitor.
>
> Would love technical feedback on the EN 301 549 clause heuristics and edge cases in `DOMParser` vs. `html.parser`!
