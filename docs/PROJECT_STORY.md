# Project Story — Corporate FP&A Financial Intelligence (Power BI + SQL Server)

**[English Executive Case Study](#english-executive-case-study)** | **[القصة الكاملة بالعربية](#القصة-الكاملة-بالعربية)**

---

## English Executive Case Study

### 1. Why FP&A Financial Intelligence?
Executive CFO teams, Big-4 consultancies, and enterprise finance groups rely on Power BI not for vanity charts, but for **audit-reconciled Income Statements (P&L), Cash Flow Quality, Actual vs Plan Variance Bridges, and Capital Efficiency (DuPont ROE)**. Rather than using synthetic toy spreadsheets, this project pulls **100% official audited U.S. SEC EDGAR XBRL filings (`10-K` / `10-Q`)** covering **10 fiscal years (`FY2015–FY2024`)** across **12 iconic corporations in 4 sectors**:
- **Big Tech & Cloud:** Apple (`AAPL`), Microsoft (`MSFT`), Alphabet (`GOOGL`), Meta (`META`)
- **AI & Semiconductors:** NVIDIA (`NVDA`), AMD (`AMD`), Intel (`INTC`)
- **Global Retail:** Amazon (`AMZN`), Walmart (`WMT`), Costco (`COST`)
- **Consumer & Payments:** Visa (`V`), Coca-Cola (`KO`)

### 2. Engineering & Accounting Discipline
- **SEC Restatement Deduplication & GAAP Tie-Out:** Parsed `21,451` raw XBRL observations, kept the latest restated `filed_date` per company-year-account, and enforced strict accounting identities (`Gross Profit = Revenue − COGS`, `Total Liabilities = Assets − Equity`, `Free Cash Flow = OCF − CapEx`, `Net Income Bridge` penny-for-penny tie-out — verified automatically by `pytest`).
- **SQL Server Star Schema (`localhost\SQLEXPRESS`, `CorporateFPnA`, schema `pbi`):** Deployed `DimCompany`, continuous daily `DimDate` (for DAX Time Intelligence), sorted `DimAccount` (13-line CFO hierarchy), `FactFinancials`, `FactPnLStatement`, `FactVarianceBridge`, `FactDuPontAnalysis`, plus T-SQL window-function views (`vw_ExecutiveScorecard`, `vw_SectorMarginTrend`).
- **Source-Controlled 6-Page Power BI Project (`CorporateFPnA.pbip` + `TMDL`):** 34 production DAX measures (`SAMEPERIODLASTYEAR`, `DIVIDE`, DuPont factors, Actual vs Plan variances), an interactive `WhatIf_MarginShift` parameter (`-500` to `+1000 bps`), and a custom True AMOLED Dark Finance theme.

### 3. Headline Audited Insights (`FY2024`)
- **Scale & Profitability:** `$3.01 Trillion` combined revenue (`+10.93% YoY`, `10.28%` 10Y CAGR), `$626.91B` EBIT (`20.83%` margin), `$516.54B` Net Income (`+30.85% YoY`), and `$432.92B` Free Cash Flow (`14.38%` FCF margin).
- **The AI CapEx Wave:** Hyperscalers (`AMZN`, `MSFT`, `GOOGL`, `META`) surged annual CapEx **`+55.04% YoY` to `$217.27B`**.
- **Semiconductor Structural Split:** **NVIDIA** expanded `26.0x` over 10 years to `$130.50B` revenue at `62.42%` operating margin (`+78.5%` beat vs FP&A Plan), while **Intel** fell to `-21.99%` operating margin and `-$15.7B` Free Cash Flow.

---

## القصة الكاملة بالعربية

### ١. ليه مشروع FP&A مالي على Power BI؟
أقوى طلب حقيقي لمحللي **Power BI** في الشركات الكبرى والمجموعات المالية (في مصر والخليج وأوروبا) هو **لوحات الـ CFO و FP&A**: قائمة الدخل الديناميكية (P&L)، تحليل الفجوة بين المخطط والفعلي (Actual vs Plan Variance Bridge)، جودة التدفقات النقدية (Free Cash Flow)، وتحليل كفاءة رأس المال (**DuPont ROE**).

بدلاً من استخدام بيانات وهمية، سحبنا **21,451 قيد مالي رسمي مُدقّق 100%** مباشرة من هيئة الأوراق المالية الأمريكية (**SEC EDGAR XBRL**) لـ **12 شركة عالمية كبرى عبر 4 قطاعات** على مدار **10 سنوات مالية كاملة (`FY2015–FY2024`)**.

### ٢. البنية الهندسية (SQL Server → Power BI PBIP + TMDL)
- **تنظيف وتدقيق محاسبي (Big-4 Standard):** إزالة تكرار الإفصاحات المعدّلة (الاحتفاظ بأحدث تاريخ إيداع `filed_date`) وضبط جميع المعادلات المحاسبية (`Gross Profit = Revenue - COGS` و `Assets = Liabilities + Equity` و `FCF = OCF - CapEx`) مع اختبارات `pytest` تلقائية.
- **مستودع SQL Server Star Schema:** إنشاء قاعدة بيانات **`CorporateFPnA`** مباشرة على **`localhost\SQLEXPRESS`** بـ 7 جداول تحت سكيما `pbi` + عرضين T-SQL متقدمين بـ `LAG` و `RANK`.
- **مشروع Power BI متكامل (`CorporateFPnA.pbip`):** 6 صفحات تنفيذية بـ **34 مقياس DAX**، وقائمة دخل مرتّبة محاسبياً (`DimAccount`)، ومحاكي تفاعلي **What-If Margin Shift (`-500` إلى `+1000 bps`)**، وثيم **AMOLED Dark Finance** مخصص.

### ٣. أبرز الاكتشافات المالية الموثّقة (`FY2024`)
- **حجم المحفظة:** إجمالي إيرادات الـ 12 شركة وصل إلى **`$3.01 Trillion`** (`+10.93% YoY`، ونمو سنوي مركب `10.28%` خلال 10 سنوات)، وأرباح تشغيلية **`$626.91B`** (`20.83%`)، وصافي ربح **`$516.54B`** (`+30.85% YoY`)، وتدفقات نقدية حرة **`$432.92B`**.
- **انفجار إنفاق الذكاء الاصطناعي (AI CapEx):** استثمارات الـ Hyperscalers (`Amazon`, `Microsoft`, `Alphabet`, `Meta`) قفزت بنسبة **`+55.04%`** في عام واحد لتصل إلى **`$217.27B`**.
- **التحول التاريخي في أشباه الموصلات:** **NVIDIA** تضاعفت إيراداتها **`26.0` مرة** خلال 10 سنوات لتصل إلى **`$130.50B`** بهامش تشغيلي **`62.42%`**، مقابل تراجع **Intel** إلى هامش **`-21.99%`** وتدفقات نقدية حرة **`-$15.7B`**.
