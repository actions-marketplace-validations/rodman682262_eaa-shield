# 人工介入待辦清單（HUMAN_INBOX.md）

以下項目屬於**不可逆單向門（One-Way Doors）**，需由 Rodman 本人操作（全部 **$0 預付成本**，預計 5 分鐘內完成）。**請勿喺聊天視窗貼上任何密碼、Token 或銀行卡號。**

---

## INBOX-001：設定 Gumroad $0 收款結帳連結（單一平台）— 【最優先】
- **原因**：建立收款帳戶涉及個人／公司 KYC 驗證與綁定出金方式，代理無權代辦。已按決策統一單用 **Gumroad**（$0 月費、自帶 Discover 搜尋流量及自動代扣歐盟 VAT）。
- **操作步驟**：
  1. 登入或註冊 **Gumroad**。
  2. 建立產品（上架文案與封面圖 `docs/cover-gumroad.svg` 已備妥於 `scratch/distribution_drafts.md`）：
     - **Pro Kit ($29)**：上載 `dist/eaa-shield-pro-kit-v1.0.0.zip`
     - **Agency Unlimited White-Label Kit ($59)**：上載同一 `dist/eaa-shield-pro-kit-v1.0.0.zip`（連商業白牌授權）
  3. 複製 `.env.example` 為本地 `.env`，填入實際公開結帳網址：
     ```dotenv
     CHECKOUT_URL_PRO=https://...
     CHECKOUT_URL_AGENCY=https://...
     ```
  4. 填好後通知代理，代理會執行 `python src/autonomy_loop.py --sync-checkout` 自動把連結寫入靜態網頁。

## INBOX-002：GitHub 公開託管與 Release — 【已完成 ✅】
- 已自動建立公開儲存庫 `https://github.com/rodman682262/eaa-shield`、啟用 GitHub Pages（`https://rodman682262.github.io/eaa-shield/`）、發佈 `v1.0.0` Release，並寫入 `.env` 的 `PUBLIC_LANDING_URL`。
- （選填）如需將 `action.yml` 額外發佈至 GitHub Marketplace，可於 Repo 頁面點擊「Draft a release / Publish Action to Marketplace」一鍵勾選即可。
