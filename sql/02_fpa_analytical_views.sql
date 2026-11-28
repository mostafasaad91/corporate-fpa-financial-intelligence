-- ============================================================================
-- Corporate FP&A Financial Intelligence — T-SQL Analytical Views (SQL Server)
-- Database: CorporateFPnA | Schema: pbi | Compatible with SQL Server 2019/2022/2025
-- ============================================================================

CREATE OR ALTER VIEW pbi.vw_ExecutiveScorecard AS
WITH Base AS (
    SELECT
        f.company_key,
        c.ticker,
        c.company_name,
        c.sector,
        f.fiscal_year,
        f.fiscal_date,
        f.revenue,
        f.gross_profit,
        f.operating_income,
        f.net_income,
        f.operating_cash_flow,
        f.capex,
        f.free_cash_flow,
        f.plan_revenue,
        f.plan_operating_income,
        f.plan_net_income,
        LAG(f.revenue) OVER (PARTITION BY f.company_key ORDER BY f.fiscal_year) AS prior_year_revenue,
        LAG(f.operating_income) OVER (PARTITION BY f.company_key ORDER BY f.fiscal_year) AS prior_year_ebit,
        LAG(f.net_income) OVER (PARTITION BY f.company_key ORDER BY f.fiscal_year) AS prior_year_net_income
    FROM pbi.FactFinancials f
    INNER JOIN pbi.DimCompany c ON c.company_key = f.company_key
)
SELECT
    company_key,
    ticker,
    company_name,
    sector,
    fiscal_year,
    fiscal_date,
    revenue,
    gross_profit,
    operating_income,
    net_income,
    operating_cash_flow,
    capex,
    free_cash_flow,
    plan_revenue,
    CAST(revenue - plan_revenue AS DECIMAL(18,2)) AS revenue_vs_plan_usd_m,
    CAST(CASE WHEN plan_revenue <> 0 THEN ((revenue - plan_revenue) / plan_revenue) * 100.0 END AS DECIMAL(10,2)) AS revenue_vs_plan_pct,
    CAST(CASE WHEN prior_year_revenue > 0 THEN ((revenue - prior_year_revenue) / prior_year_revenue) * 100.0 END AS DECIMAL(10,2)) AS yoy_revenue_growth_pct,
    CAST(CASE WHEN revenue > 0 THEN (gross_profit / revenue) * 100.0 END AS DECIMAL(10,2)) AS gross_margin_pct,
    CAST(CASE WHEN revenue > 0 THEN (operating_income / revenue) * 100.0 END AS DECIMAL(10,2)) AS operating_margin_pct,
    CAST(CASE WHEN revenue > 0 THEN (net_income / revenue) * 100.0 END AS DECIMAL(10,2)) AS net_margin_pct,
    CAST(CASE WHEN revenue > 0 THEN (free_cash_flow / revenue) * 100.0 END AS DECIMAL(10,2)) AS fcf_margin_pct,
    CAST(CASE WHEN net_income > 0 THEN (free_cash_flow / net_income) * 100.0 END AS DECIMAL(10,2)) AS cash_conversion_pct,
    RANK() OVER (PARTITION BY fiscal_year ORDER BY revenue DESC) AS revenue_rank_in_year,
    RANK() OVER (PARTITION BY fiscal_year, sector ORDER BY CASE WHEN revenue > 0 THEN operating_income / revenue ELSE -999 END DESC) AS sector_margin_rank
FROM Base;
GO

CREATE OR ALTER VIEW pbi.vw_SectorMarginTrend AS
SELECT
    c.sector,
    f.fiscal_year,
    COUNT(DISTINCT f.company_key) AS companies,
    CAST(SUM(f.revenue) AS DECIMAL(18,2)) AS sector_revenue_usd_m,
    CAST(SUM(f.gross_profit) AS DECIMAL(18,2)) AS sector_gross_profit_usd_m,
    CAST(SUM(f.operating_income) AS DECIMAL(18,2)) AS sector_ebit_usd_m,
    CAST(SUM(f.net_income) AS DECIMAL(18,2)) AS sector_net_income_usd_m,
    CAST(SUM(f.free_cash_flow) AS DECIMAL(18,2)) AS sector_fcf_usd_m,
    CAST(SUM(f.capex) AS DECIMAL(18,2)) AS sector_capex_usd_m,
    CAST((SUM(f.gross_profit) / NULLIF(SUM(f.revenue), 0)) * 100.0 AS DECIMAL(10,2)) AS sector_gross_margin_pct,
    CAST((SUM(f.operating_income) / NULLIF(SUM(f.revenue), 0)) * 100.0 AS DECIMAL(10,2)) AS sector_operating_margin_pct,
    CAST((SUM(f.net_income) / NULLIF(SUM(f.revenue), 0)) * 100.0 AS DECIMAL(10,2)) AS sector_net_margin_pct
FROM pbi.FactFinancials f
INNER JOIN pbi.DimCompany c ON c.company_key = f.company_key
GROUP BY c.sector, f.fiscal_year;
GO
