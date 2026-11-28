# Power BI Desktop Build & Publish Guide — Corporate FP&A Financial Intelligence

This repository ships with a **complete, source-controlled Power BI Project (`PBIP` + `PBIR` + `TMDL`)** in [`powerbi/CorporateFPnA.pbip`](CorporateFPnA.pbip) with **6 executive pages**, **46 pre-configured visuals**, **34 DAX measures**, a **live What-If Margin Expansion Parameter**, and a **custom True AMOLED Dark Finance theme**.

## 1. Open & Refresh in Power BI Desktop (2 Minutes)
1. Ensure **SQL Server (`localhost\SQLEXPRESS`)** is running (`services.msc` → `SQL Server (SQLEXPRESS)` → `Start`).
2. Confirm database **`CorporateFPnA`** is populated (already loaded via `python sql/01_load_sql_server.py`, or re-run any time).
3. Double-click **`powerbi/CorporateFPnA.pbip`** in Power BI Desktop (Developer Mode / PBIP supported natively in Power BI Desktop 2024–2026).
4. Click **Refresh** on the Home ribbon (if prompted for SQL Server credentials, choose **Windows → Use my current credentials** and click **Connect**).
5. All **6 pages** populate immediately with **10 years of audited SEC EDGAR 10-K financials (`FY2015–FY2024`, `$3.01T` FY2024 combined revenue)**.

## 2. Semantic Model Architecture (TMDL Star Schema)
- **Dimensions:** `DimCompany` (12 giants, 4 sectors), `DimDate` (continuous daily calendar marked as Date table for `SAMEPERIODLASTYEAR`), `DimAccount` (13-row accounting hierarchy sorted by `sort_order` for boardroom P&L layout).
- **Facts:** `FactFinancials` (120 audited company-years), `FactPnLStatement` (1,560 P&L/CF Actual vs Plan lines), `FactVarianceBridge` (648 YoY Net Income bridge steps), `FactDuPontAnalysis` (120 capital-efficiency rows).
- **Interactive Simulation:** `WhatIf_MarginShift` (`GENERATESERIES(-500, 1000, 50)` bps) dynamically recalculating `[Simulated EBIT ($B)]` and `[Simulated EBIT Uplift ($B)]`.

## 3. Publish Live to Power BI Service (Web Embed)
1. In Power BI Desktop, click **Home → Publish** → select your Workspace.
2. Open the report in Power BI Service → **File → Embed report → Publish to web (public)** to generate your interactive public iframe URL.
3. Export 6 high-resolution screenshots (1 per page) into `docs/screenshots/01..06_*.png` if sharing on LinkedIn / Portfolio.
