# 實驗日誌與商業假設驗證（EXPERIMENTS.md）

## 1. 五大 $0 啟動變現模式評分矩陣（滿分 30 分）

針對當前本地具備的能力（Python 3.12、Node.js、Git、原生靜態網頁開發、零預算 $0.00 啟動）評分：
- **Time-to-First-Dollar (TTFD / 10)**：能否於 24–72 小時內跑通首筆收款。
- **$0 Distribution Feasibility (/ 10)**：無廣告費下的自然搜尋／市集／開源社群觸達能力。
- **Automation Level (/ 10)**：產出、交付與驗證的可自動化程度。

| 排名 | 模式名稱 | TTFD | $0 分發 | 自動化 | 總分 | 評估結論 |
| :---: | --- | :---: | :---: | :---: | :---: | --- |
| **1** | **EXP-001：`EAA-Shield` 歐盟無障礙法案（EN 301 549）掃描器 ＋ $29/$59 白牌代理商 Pro Kit** | **9** | **9** | **9** | **27/30** | **入選執行**：EU 2019/882 法規強剛需；一般開源掃描器只出 JSON，缺乏給客戶簽核的 Print-PDF 白牌報告與 Annex V 法規聲明；$29/$59 對收取 €1,000+ 審計費的代理商屬高 ROI 衝動採購。 |
| 2 | Apify Store Pay-Per-Event B2B 爬蟲 Actor | 5 | 8 | 9 | 22/30 | 暫緩：需完整身份 KYC、$20 提現門檻且每月 11 號結算，難於 72 小時內驗證首筆實收。 |
| 3 | 獨立 n8n 自動化工作流模板包（Gumroad） | 7 | 7 | 8 | 22/30 | 整合：單賣模板過於擁擠，已將 `n8n-eaa-drift-monitor.json` 直接吸收進 `EXP-001` Pro Kit 作為高價值加值項目。 |
| 4 | 開源專案 GitHub Bounty 賞金（Algora / Opire） | 6 | 6 | 5 | 17/30 | 淘汰：依賴外部 Maintainer 審核週期，且大量主動 PR 易觸發帳號封鎖風險。 |
| 5 | Programmatic SEO 計算機 ＋ 聯盟行銷套利 | 2 | 4 | 9 | 15/30 | 淘汰：新免費子域名 Google 索引沙盒期長，加上 30–60 日聯盟佣金鎖定期，完全不符 72 小時驗證原則。 |

---

## 2. 進行中實驗：EXP-001 — `EAA-Shield`

- **實驗狀態**：`ACTIVE`（本地建置中，待完成單向門上架與託管）
- **核心假設（Hypothesis）**：
  面對歐盟無障礙法案（European Accessibility Act, EU 2019/882）執法壓力，自由接案工程師、Shopify/Webflow 代理商及面向歐洲市場的獨立 SaaS 創辦人需要零安裝的即時合規預檢與可交付客戶的白牌審計報告。透過免費版開源 CLI ＋ 網頁即時掃描器吸納自然流量，再以 **$29（Pro Kit，單人／SaaS）** 及 **$59（Agency Unlimited White-Label Kit）** 銷售完整白牌 HTML-to-PDF 報告生成器、Annex V 法規聲明生成器、GitHub Action 合規閘門與 n8n 飄移監控模板，預計轉換率可達 `>= 2%`。
- **定價與產品結構**：
  - **Free Open-Core**：[docs/index.html](file:///d:/test%20for%20money%20auto/docs/index.html) 瀏覽器即時 HTML 掃描器 ＋ 基礎 CLI 掃描（`src/eaa_shield/scanner.py`）。
  - **$29 Pro Kit**（Single SaaS / Freelancer）：完整離線 Pro 報告套件、Annex V 聲明生成器、CI/CD GitHub Action 範本、n8n 監控 JSON。
  - **$59 Agency Unlimited White-Label Kit**：可自訂代理商名稱與客戶品牌標頭的無限客戶白牌 PDF 報告生成權限與 SOP 手冊（`dist/eaa-shield-pro-kit-v1.0.0.zip`）。
- **$0 自然分發渠道（Distribution First）**：
  1. **零預付單一 MoR 平台（Gumroad）**：統一單用 **Gumroad**（$0 月費、自帶 Gumroad Discover 搜尋流量，自動處理歐盟 VAT）。
  2. **GitHub 開源生態 ＋ GitHub Marketplace**：公開儲存庫搭配 `action.yml` 上架 GitHub Marketplace（免費引流至 Pro Kit），配合 GitHub Pages 免費靜態體驗頁。
  3. **高意圖靜態 SEO 導流頁**：於 `docs/` 建立針對 Shopify、WordPress 及 SaaS EAA Compliance Checklist 的靜態長尾搜尋頁，零封號風險自動獲客（不採用個人 Reddit 帳號硬推銷）。
- **驗證成功指標（Target Metrics）**：
  1. `>= 100` 次自然瀏覽（Organic Views）
  2. `>= 10` 次掃描器實際執行或 GitHub Stars
  3. `>= $29.00` 首筆真實淨銷售額（First Real Net Sale）
- **硬性止損 / 轉向死線（Hard 72-Hour Kill Deadline）**：`2026-12-19T11:00:00+08:00`

### 72 小時強制 Post-Mortem 檢討範本（到期未達標必填）
- **實際數據**：Views: `__` | Scans/Stars: `__` | Sales: `$__`
- **失敗根因分類**：`[ ] 流量獲取失敗 (Traffic)` / `[ ] 產品價值主張不足 (Offer)` / `[ ] 結帳與信任摩擦 (Conversion)`
- **決策（OODA）**：執行 **1 次** 基於數據的精準修正，或 **立即 KILL 本專案** 並啟動全新方向（如高剛需 B2B 合規／自動化微工具）。

---

## 3. 備案實驗：EXP-002 Pivot Plan（若 EXP-001 於 2026-12-19 11:00 未達標即啟動）

- **觸發條件**：`autonomy_loop.py` 於 `2026-12-19T11:00:00+08:00` 偵測到 `gross_rev_usd == $0.00`，自動生成 `scratch/postmortem_EXP-001.md` 並標記啟動 `EXP-002`。
- **Pivot 方向**：**EU AI Act（Article 50 透明度標示）＋ GDPR Consent-Mode v2 靜態合規檢查器與 Agency 報告套件**（或 **Shopify/WooCommerce 自動發票合規 PDF 產生器**），複用同一套「零依賴 Python 3.12 CLI ＋ GitHub Action ＋ Gumroad $29/$59 白牌報告」商業引擎。
- **$0 驗證指標（72h）**：`>= 150` Views、`>= 15` CLI/Action 執行、`>= $29.00` 首筆實收。
