"""
Automated Big-4 Accounting, Star Schema & Power BI PBIP Verification Suite.
"""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STAR = ROOT / "outputs" / "star_schema"
FIGS = ROOT / "outputs" / "figures"
PBI = ROOT / "powerbi"


def test_accounting_identities_and_completeness():
    ff = pd.read_csv(STAR / "FactFinancials.csv")
    assert len(ff) == 120, f"Expected 12 companies x 10 years = 120 rows, got {len(ff)}"
    assert ff["company_key"].nunique() == 12
    assert set(ff["fiscal_year"].unique()) == set(range(2015, 2025))

    # 1. Gross Profit = Revenue - COGS
    gp_diff = (ff["revenue"] - ff["cost_of_revenue"] - ff["gross_profit"]).abs().max()
    assert gp_diff < 1.0, f"GP accounting identity drift: {gp_diff}"

    # 2. Free Cash Flow = OCF - CapEx
    fcf_diff = (ff["operating_cash_flow"] - ff["capex"] - ff["free_cash_flow"]).abs().max()
    assert fcf_diff < 1.0, f"FCF identity drift: {fcf_diff}"

    # 3. Balance Sheet: Assets = Liabilities + Equity
    bs_diff = (ff["total_assets"] - ff["total_liabilities"] - ff["stockholders_equity"]).abs().max()
    assert bs_diff < 5.0, f"Balance sheet identity drift: {bs_diff}"


def test_waterfall_bridge_exact_tie_out():
    fb = pd.read_csv(STAR / "FactVarianceBridge.csv")
    # Every company-year bridge (FY2016..FY2024) must reconcile: Step1 + Step2 + Step3 + Step4 + Step5 == Step6
    for (ck, fy), grp in fb.groupby(["company_key", "fiscal_year"]):
        g = grp.set_index("step_order")["amount_usd_m"]
        lhs = g[1] + g[2] + g[3] + g[4] + g[5]
        rhs = g[6]
        assert abs(lhs - rhs) < 0.5, f"Bridge mismatch for company {ck} FY{fy}: {lhs} vs {rhs}"


def test_six_amoled_visuals_and_metrics():
    metrics = json.loads((ROOT / "outputs" / "metrics.json").read_text(encoding="utf-8"))
    assert metrics["fy2024_portfolio_kpis"]["total_revenue_usd_b"] > 3000.0
    assert len(metrics["fy2024_company_scorecard"]) == 12
    pngs = list(FIGS.glob("0*.png"))
    assert len(pngs) == 6, f"Expected 6 AMOLED PNGs, found {len(pngs)}"
    for p in pngs:
        assert p.stat().st_size > 30_000


def test_powerbi_pbip_json_and_tmdl_integrity():
    pbip = json.loads((PBI / "CorporateFPnA.pbip").read_text(encoding="utf-8"))
    assert pbip["artifacts"][0]["report"]["path"] == "CorporateFPnA.Report"

    pages_meta = json.loads((PBI / "CorporateFPnA.Report" / "definition" / "pages" / "pages.json").read_text(encoding="utf-8"))
    assert len(pages_meta["pageOrder"]) == 6

    # Validate every JSON file inside CorporateFPnA.Report parses cleanly
    vis_count = 0
    for jf in (PBI / "CorporateFPnA.Report").rglob("*.json"):
        data = json.loads(jf.read_text(encoding="utf-8"))
        if jf.name == "visual.json":
            vis_count += 1
            assert "visual" in data and "position" in data
    assert vis_count >= 40, f"Expected 40+ Power BI visuals, found {vis_count}"

    measures_tmdl = (PBI / "CorporateFPnA.SemanticModel" / "definition" / "tables" / "_Measures.tmdl").read_text(encoding="utf-8")
    assert measures_tmdl.count("measure '") >= 30
