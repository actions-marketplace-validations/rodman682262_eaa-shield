# 人工介入待辦清單（HUMAN_INBOX.md）

以下項目屬於**不可逆單向門（One-Way Doors）**，需由 Rodman 本人操作（全部 **$0 預付成本**，預計 5 分鐘內完成）。**請勿喺聊天視窗貼上任何密碼、Token 或銀行卡號。**

---

## INBOX-001：設定 Gumroad $0 收款結帳連結（單一平台）— 【已完成 ✅】
- 已於 Gumroad 發佈 `https://rodmankkk.gumroad.com/l/hzropv`（$29 Pro Kit ＋ $59 Agency White-Label Kit，雙版本均已上載 `eaa-shield-pro-kit-v1.0.0.zip`）。
- 已自動將兩條正式結帳連結寫入 `.env` 並透過 `--sync-checkout` 同步至 `docs/checkout-config.js`。

## INBOX-002：GitHub 公開託管與 Release — 【已完成 ✅】
- 已自動建立公開儲存庫 `https://github.com/rodman682262/eaa-shield`、啟用 GitHub Pages（`https://rodman682262.github.io/eaa-shield/`）、發佈 `v1.0.0` Release，並寫入 `.env` 的 `PUBLIC_LANDING_URL`。
- （選填）如需將 `action.yml` 額外發佈至 GitHub Marketplace，可於 Repo 頁面點擊「Draft a release / Publish Action to Marketplace」一鍵勾選即可。

## INBOX-003：Awesome Lists 開源工具收錄 PR（一鍵批核）
- **原因**：向第三方公開儲存庫發起 Pull Request 屬外部狀態變更，需 Rodman 批核才可送出。
- **已備妥清單與條目草稿**（詳見 [scratch/awesome_pr_drafts.md](file:///d:/test%20for%20money%20auto/scratch/awesome_pr_drafts.md)）：
  1. `sdras/awesome-actions`（28.5k⭐）— 加入 `EAA-Shield`（Testing / Code Quality）
  2. `brunopulis/awesome-a11y`（2.0k⭐）— 加入 `EAA-Shield`（Automated Testing / CLI）
  3. `lukeslp/awesome-accessibility`（126⭐）— 加入 `EAA-Shield`（EN 301 549 / EAA Auditing）
- **批核方式**：回覆「批准送出 Awesome PR」即可由代理執行 Fork & PR（零洗版、嚴格遵守各庫 `CONTRIBUTING.md`）。
