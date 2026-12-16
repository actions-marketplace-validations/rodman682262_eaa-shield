# 人工介入待辦清單（HUMAN_INBOX.md）

以下項目屬於**不可逆單向門（One-Way Doors）**，需由 Rodman 本人操作（全部 **$0 預付成本**，預計 5 分鐘內完成）。**請勿喺聊天視窗貼上任何密碼、Token 或銀行卡號。**

---

## INBOX-001：設定 $0 收款結帳連結（Polar.sh / Gumroad）— 【最優先】
- **原因**：建立收款帳戶涉及個人／公司 KYC 驗證與綁定出金方式，代理無權代辦。
- **建議方案（$0 月費、平台自動代扣歐盟 VAT）**：
  1. 登入或註冊 **Gumroad**（10%＋手續費，自帶 Gumroad Discover 搜尋流量）及／或 **Polar.sh**（5%＋$0.50，開發者友好）。
  2. 建立兩個數碼產品（上架文案與封面圖 `docs/cover-gumroad.svg` 已備妥於 `scratch/distribution_drafts.md`）：
     - **Pro Kit ($29)**：上載 `dist/eaa-shield-pro-kit-v1.0.0.zip`
     - **Agency Unlimited White-Label Kit ($59)**：上載同一 `dist/eaa-shield-pro-kit-v1.0.0.zip`（連商業白牌授權）
  3. 複製 `.env.example` 為本地 `.env`，填入實際公開結帳網址：
     ```dotenv
     CHECKOUT_URL_PRO=https://...
     CHECKOUT_URL_AGENCY=https://...
     ```
  4. 填好後通知代理，代理會執行 `python src/autonomy_loop.py --sync-checkout` 自動把連結寫入靜態網頁。

## INBOX-002：啟用 $0 公開託管（GitHub Pages）
- **原因**：公開推送程式碼與綁定公開儲存庫屬外部狀態變更。
- **操作步驟**：
  1. 於 GitHub 建立公開儲存庫（建議名稱：`eaa-shield`），並於 `Settings > Pages` 設定從 `main` 分支的 `/docs` 目錄發佈。
  2. 將公開網址填入 `.env` 的 `PUBLIC_LANDING_URL=`，並於本地執行 `git remote add origin <你的repo網址>; git push -u origin main`（或喺對話確認授權代理協助推送）。

## INBOX-003：審核並發佈 $0 自然流量帖文（可選）
- **原因**：以真實身分於社群發帖屬對外公開發聲（One-Way Door）。
- **操作步驟**：產品上線後，檢視 `scratch/distribution_drafts.md` 內已準備好的 `r/webdev`、`r/shopify`、`r/freelance` 與 `Show HN` 草稿，確認無誤後由你手動發佈。
