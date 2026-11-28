<div align="center">

![Corporate FP&A Financial Intelligence](assets/social-preview.png)

# Corporate FP&A — Executive P&L, Cash Flow & Margin Intelligence (Power BI + SQL Server)

**End-to-End Enterprise BI & Financial Planning Architecture: Official U.S. SEC EDGAR XBRL (`21,451+` Audited 10-K/10-Q GAAP Observations across `12` Global Giants, `FY2015–FY2024`) → SQL Server Star Schema (`CorporateFPnA`, `7` Tables + `2` T-SQL Window Views) → Source-Controlled 6-Page Power BI Project (`PBIP` + `PBIR` + `TMDL`, `34` DAX Measures, What-If Margin Simulator & Custom AMOLED Finance Theme) + `6` Executive AMOLED Visuals**

[![Live Power BI](https://img.shields.io/badge/Live_Power_BI-6_Interactive_Pages-F2C811?style=flat&logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiMjFjMTllYzQtZDcyYi00MGJlLTlmZGYtMTg4NmY5YzdlNDBjIiwidCI6ImI3YTMxZDI1LWYyMzMtNGM4ZC05ODM0LTdiMjVlZDVlMWU4YSIsImMiOjh9)
[![pytest Suite](https://img.shields.io/badge/pytest_Accounting_QA-4%2F4_Passing-10B981?style=flat&logo=pytest&logoColor=white)](tests/test_fpa_pipeline.py)
[![Power BI PBIP](https://img.shields.io/badge/Power_BI_PBIP-6_Pages_%7C_34_DAX_%7C_TMDL-00E5FF?style=flat&logo=powerbi&logoColor=white)](powerbi/CorporateFPnA.pbip)
[![SQL Server](https://img.shields.io/badge/SQL_Server-Star_Schema_%7C_T--SQL_Views-CC2927?style=flat&logo=microsoftsqlserver&logoColor=white)](sql/02_fpa_analytical_views.sql)
[![SEC EDGAR](https://img.shields.io/badge/Official_SEC_EDGAR-12_Giants_%7C_$3.01T_Rev-8B5CF6?style=flat)](outputs/metrics.json)
[![Story EN/AR](https://img.shields.io/badge/Project_Story-Bilingual_EN_%2F_AR-A78BFA?style=flat)](docs/PROJECT_STORY.md)

**[▶ Launch Live 6-Page Power BI Dashboard](https://app.powerbi.com/view?r=eyJrIjoiMjFjMTllYzQtZDcyYi00MGJlLTlmZGYtMTg4NmY5YzdlNDBjIiwidCI6ImI3YTMxZDI1LWYyMzMtNGM4ZC05ODM0LTdiMjVlZDVlMWU4YSIsImMiOjh9)** · **[📊 Power BI Project (`CorporateFPnA.pbip`)](powerbi/CorporateFPnA.pbip)** · **[📘 Setup Guide](powerbi/powerbi_guide.md)** · **[📖 Bilingual Story (EN / AR)](docs/PROJECT_STORY.md)**

</div>

---

## Executive Summary & Verified Audited KPIs (FY2024)

Built directly on **100% official audited U.S. SEC EDGAR XBRL filings** (`10-K` / `10-Q`) spanning **10 fiscal years (`FY2015–FY2024`)** across **12 iconic corporations in 4 sectors** (`Apple`, `Microsoft`, `Alphabet`, `Meta`, `NVIDIA`, `AMD`, `Intel`, `Amazon`, `Walmart`, `Costco`, `Visa`, `Coca-Cola`), this project delivers a boardroom **CFO & FP&A Power BI Platform** engineered with strict Big-4 accounting tie-outs, SQL Server Star Schema modeling, and zero-leakage FP&A Plan benchmarking.

| FP&A Dimension | Verified FY2024 Metric | Boardroom Finding (Audited SEC 10-K) |
| :--- | :---: | :--- |
| **Combined Audited Scale** | **`$3.01 Trillion` Revenue** | **`$3,010.0B`** FY2024 combined revenue (**`+10.93% YoY`**, **`10.28%` 10-Year CAGR**) across 12 companies in 4 sectors; beat FP&A Plan by **`+$89.54B` (`+3.07%`)**. |
| **Operating & Bottom-Line Profit** | **`$626.91B` EBIT · `$516.54B` NI** | **`20.83%`** blended operating margin; Net Income surged **`+30.85% YoY`** (`$395B → $517B`), reconciled penny-for-penny in a 6-step Waterfall Bridge (`+$297B Rev − $94B COGS − $47B OpEx − $34B Tax/Other`). |
| **The Great AI Semiconductor Split** | **`NVDA 26.0x` vs `INTC -22.0%`** | **NVIDIA** scaled `26.0x` in 10 years to **`$130.50B`** revenue at **`62.42%`** operating margin (`+78.5%` beat vs Plan), while **Intel** compressed to **`-21.99%`** operating margin (`-$15.7B` FCF). |
| **Cash Flow & Hyperscaler AI CapEx** | **`$432.92B` FCF · `$217.27B` AI CapEx** | Blended FCF margin **`14.38%`** (led by **Apple `$108.81B` FCF**); Hyperscalers (`AMZN`, `MSFT`, `GOOGL`, `META`) surged CapEx **`+55.04% YoY`** to **`$217.27B`** funding AI data centers. |
| **Capital Efficiency (DuPont ROE)** | **`Visa 65.7%` · `Costco 3.6x`** | DuPont frontier separates high-margin asset-light compounders (**Visa `65.68%` EBIT margin**, **NVIDIA `91.9%` ROE**, **Apple `164.6%` ROE**) from high-velocity retail (**Costco `3.6x`** & **Walmart `2.6x`** asset turnover). |
| **Power BI Architecture (`PBIP` + `TMDL`)** | **`6` Pages · `34` DAX · What-If** | Source-controlled **`CorporateFPnA.pbip`** connected directly to **`localhost\SQLEXPRESS` (`CorporateFPnA`, `pbi` schema)** with `DimDate` Time Intelligence, `DimAccount` sorted P&L Matrix, `WhatIf_MarginShift` slider (`-500` to `+1000 bps`), and True AMOLED Finance Theme. |

---

## End-to-End Enterprise BI Architecture

```mermaid
flowchart LR
    A["Official SEC EDGAR XBRL API<br/>21,451 Audited GAAP Facts<br/>12 Giants · FY2015–FY2024"] --> B["Python Accounting ETL<br/>Restatement Dedup + GAAP Tie-Out<br/>Zero-Leakage FP&A Plan"]
    B --> C["SQL Server Star Schema<br/>localhost\\SQLEXPRESS · CorporateFPnA<br/>7 pbi Tables + 2 T-SQL Views"]
    B --> D["Portable SQLite & CSV Mart<br/>outputs/star_schema/*.csv<br/>pytest Accounting QA (4/4)"]
    C --> E["Power BI Project (.pbip + TMDL)<br/>6 Executive Pages · 34 DAX Measures<br/>What-If Margin Sim · AMOLED Theme"]
    B --> F["6 AMOLED CFO Figures<br/>outputs/figures/01..06.png"]
```

---

## 6-Page Power BI Dashboard Blueprint (`powerbi/CorporateFPnA.pbip`)

| Page | Tab Name | Core Executive Visuals & DAX Capabilities |
| :---: | :--- | :--- |
| **01** | `01 · Executive Overview` | 5 CFO KPI Cards (`Revenue $B`, `Gross Margin %`, `EBIT $B`, `Net Income $B`, `FCF $B`), 10-Year Revenue vs Prior Year (`SAMEPERIODLASTYEAR`) vs Plan Line Chart, Sector Share Donut, Company Scorecard Table. |
| **02** | `02 · Dynamic P&L Statement` | Strict Accounting-Ordered P&L & Cash Flow Matrix (`DimAccount[sort_order]`: `Revenue → COGS → Gross Profit → R&D → SG&A → EBIT → Tax → Net Income → FCF`) with `Actual / Plan / Variance $ / Variance %` + Beat/Miss Ranking. |
| **03** | `03 · Margins & R&D` | Gross vs Operating vs Net Margin Clustered Bar Stack, Scale vs Profitability Scatter Quadrant, R&D Intensity (`% of Revenue`), and 10-Year Sector Operating Margin Evolution. |
| **04** | `04 · Cash Flow & AI CapEx` | Operating Cash Flow, CapEx, Free Cash Flow & Cash Conversion (`FCF / Net Income`) KPIs, 10-Year Cash vs CapEx Trajectory, FCF Ranking & Capital Intensity Audit Table. |
| **05** | `05 · DuPont ROE & Capital` | `ROE %`, `ROA %`, `Asset Turnover`, and `Equity Multiplier` KPIs + Asset Turnover vs Net Margin DuPont Frontier Scatter + Complete 3-Factor DuPont Table. |
| **06** | `06 · Bridge & What-If Sim` | **Interactive `WhatIf_MarginShift` Slicer (`-500` to `+1000 bps`)** driving live `[Simulated EBIT ($B)]` & `[Simulated EBIT Uplift ($B)]`, plus YoY Net Income Waterfall Bridge Components. |

---

## Visual Proof Gallery (6 True AMOLED CFO Figures)

### 1. 10-Year Sector Revenue Trajectory & Operating Margin Evolution
![Sector Revenue and Operating Margin](outputs/figures/01_sector_revenue_margin_landscape.png)

### 2. AI & Semiconductor Structural Inflection — NVIDIA vs AMD vs Intel
![Semiconductor Divergence NVDA vs AMD vs INTC](outputs/figures/02_ai_semiconductor_inflection.png)

### 3. CFO Margin Architecture & R&D Investment Intensity (FY2024)
![CFO Margin Stack and R&D Intensity](outputs/figures/03_cfo_pnl_margin_decomposition.png)

### 4. Cash Flow Quality & Hyperscaler AI CapEx Explosion (`+55.0% YoY`)
![Free Cash Flow and Hyperscaler AI CapEx](outputs/figures/04_fcf_conversion_capex_intensity.png)

### 5. DuPont ROE Decomposition & Capital Efficiency Frontier
![DuPont ROE Frontier and Breakdown](outputs/figures/05_dupont_roe_decomposition.png)

### 6. CFO Variance Intelligence — Net Income Bridge & Actual vs Plan Beat/Miss
![Net Income Waterfall Bridge and Actual vs Plan](outputs/figures/06_actual_vs_plan_variance_bridge.png)

---

## Reproduce Locally (SQL Server + Power BI Desktop)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Fetch official SEC EDGAR XBRL filings (12 giants, 10+ years)
python scripts/fetch_sec_financials.py

# 3. Run Big-4 GAAP reconciliation, Star Schema export & 6 AMOLED visuals
python src/run_fpa_pipeline.py

# 4. Load all 7 Star Schema tables & T-SQL views into local SQL Server (localhost\SQLEXPRESS)
python sql/01_load_sql_server.py

# 5. Run automated accounting & Power BI PBIP integrity tests
python -m pytest -v tests/test_fpa_pipeline.py

# 6. Open powerbi/CorporateFPnA.pbip in Power BI Desktop -> Click Refresh!
```

---

## Author

**Mostafa Saad** — Senior Data Analyst & Analytics Engineer (SQL · Power BI · Python ML · Excel)  
- 🌐 **Live Portfolio:** [mostafasaad91.github.io](https://mostafasaad91.github.io/)  
- 💼 **LinkedIn:** [linkedin.com/in/mostafa-saad-171086191](https://www.linkedin.com/in/mostafa-saad-171086191/)  
- 🐙 **GitHub:** [github.com/mostafasaad91](https://github.com/mostafasaad91)
