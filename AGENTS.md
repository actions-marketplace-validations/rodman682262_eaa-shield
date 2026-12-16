# 專案硬規則（AGENTS.md）

本工作區為 $0.00 啟動自主創業代理（Autonomous Entrepreneurial AI Agent）專用專案，所有代理與指令必須嚴格遵守以下硬約束：

## 1. $0.00 啟動資金硬約束（不可協商）
- 在 `LEDGER.md` 累計淨利潤（Cumulative Net Profit）大於 `$0.00` 之前，**嚴禁任何付費支出**，包括域名、付費主機、付費 API、SaaS 訂閱、付費廣告，以及任何須預先綁定信用卡的「免費試用」。
- 僅可使用 100% 免費層（GitHub Pages/Actions、Cloudflare Pages/Workers 免費額度、Python 標準庫／無依賴前端、以及僅於成交後抽成的 Merchant of Record 平台如 Polar.sh / Gumroad / LemonSqueezy）。
- 獲利後的自我投資上限：任何再投資提案金額**不得超過 `LEDGER.md` 已實現淨利潤的 50%**。

## 2. 雙向門（Two-Way Doors）vs 單向門（One-Way Doors）邊界
- **雙向門（可逆，直接執行）**：市場研究、本地編碼、單元測試、靜態網頁及打包產出（`dist/`）、本地自動化迴圈健康檢查、寫入 `scratch/` 草稿。
- **單向門（不可逆，必須停手並寫入 `HUMAN_INBOX.md` 等候 Rodman 該輪明確確認）**：
  - 註冊須 KYC、身份驗證、CAPTCHA 或綁定收款帳戶（Polar.sh / Gumroad / Stripe / PayPal / 銀行帳戶）之操作。
  - 公開推送程式碼至 GitHub、啟用公開託管（GitHub Pages）、對外發佈社群帖文或發送電郵。
- **安全紅線**：嚴禁要求 Rodman 在聊天視窗貼上密碼、API Token、解鎖碼或銀行卡號。所有密鑰／結帳連結僅透過本地 `.env`（已加入 `.gitignore`）讀取。

## 3. 執行環境與編碼規範
- 作業系統為 Windows PowerShell 5.1：指令串接只用 `;` 並檢查 `$LASTEXITCODE`，禁止使用 `&&`、`||` 或被 ExecutionPolicy 封鎖的 `npm.ps1`。
- 所有 Python 檔案讀寫（`open` / `read_text` / `write_text`）必須明確指定 `encoding="utf-8"`，避免 Windows `cp950`/`cp1252` 編碼錯誤。
- 本專案採用零外部依賴架構（Python 3.12 標準庫 ＋ 原生 HTML/CSS/JS），不得引入未經核准的付費 SDK 或需額外建置步驟的複雜依賴。

## 4. 自動化與止損紀律
- `src/autonomy_loop.py` 必須設有明確 `--max-iterations` 上限（預設 `1`，硬上限 `10`）與 72 小時止損檢查，僅限本地唯讀核對與靜態結帳連結同步，禁止無人值守自動對外發帖、推送或交易。
- **防死循環斷路器**：同一技術任務、建置或 Sub-agent 連續失敗 3 次必須立即停止重試，記錄卡點並切換至更簡單的技術方案。
- 每個實驗必須於 `EXPERIMENTS.md` 事前定明驗證指標與 48–72 小時止損死線（Kill Deadline），到期未達標必須執行 Post-Mortem 檢討並修正一次或立即淘汰轉向。
