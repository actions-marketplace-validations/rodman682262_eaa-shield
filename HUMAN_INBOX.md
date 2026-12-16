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

## INBOX-002：啟用 $0 公開託管（GitHub Pages）與 GitHub Marketplace 上架
- **原因**：公開推送程式碼、啟用公開託管及上架 GitHub Action 至 Marketplace 屬外部狀態變更。
- **操作步驟**：
  1. 於 GitHub 建立公開儲存庫（建議名稱：`eaa-shield`），並於 `Settings > Pages` 設定從 `main` 分支的 `/docs` 目錄發佈。
  2. 推送後於 GitHub Repo 頁面按指示將根目錄 `action.yml` 發佈至 **GitHub Marketplace**（免費引流至 Pro Kit）。
  3. 將公開網址填入 `.env` 的 `PUBLIC_LANDING_URL=`。
