# 全球市場即時看板（market-monitor）｜Global Market Monitor

> 匿名維護帳號：`null-byte-0x`（顯示名稱：Null）｜正式版：`v1.0.0`（`/releases/tag/v1.0.0`）

## 專案特色（Features）
* **資料口徑分層（Data Provenance Tiers）**：明確區分「公開行情（API）」、「快取代理（Proxy）」、「規則試算（Rule）」與「快照／模擬（Snapshot / Simulated）」，避免模擬均線混充成交價。
* **主清單與體檢面板同步**：風險體檢總覽、投組損益與警報規則共用同一份標的狀態。
* **跨市場投組損益追蹤**：支援美元／新台幣參考換算、曝險占比與未實現損益試算。
* **警報規則與異動紀錄**：支援自訂門檻、一鍵評估與匯出 `alerts_log.csv`。
* **防呆啟動與 Chrome 一鍵開啟**：內建 `safeRun` 錯誤隔離、Chart.js 載入備援提示與 `用Chrome開啟.bat`。

## 隱私與上傳安全清單（Privacy & Upload Checklist）
* 嚴禁上傳本機路徑（如 `C:\Users\...`）或個人快取／設定檔（`apple_v18_cfg.json`、`news_zh_cache.json`、`crypto_daily_rank.json`、`coin_icons/`、`__pycache__/`）。
* 倉庫內僅提供 `.gitignore` 與設定範本 `config.example.json`。

## 快速開始（Quick Start）
1. 解壓縮後雙擊 **`用Chrome開啟.bat`**（或直接以 Google Chrome 開啟 `index.html`）。
2. 點擊「一鍵抓公開行情」同步加密貨幣參考報價；若受限會自動降級至快照備援。
