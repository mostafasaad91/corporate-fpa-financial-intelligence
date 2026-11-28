"""
Fetch 10+ years of 100% official audited GAAP financial statements (10-K & 10-Q)
from the U.S. SEC EDGAR XBRL CompanyFacts API for 12 global public corporations
across 4 industry sectors.

Output:
  data/raw/sec_companyfacts/<TICKER>.json
  data/processed/sec_audited_financials_raw.csv
"""

from __future__ import annotations

import json
import time
import urllib.request
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw" / "sec_companyfacts"
PROC_DIR = ROOT / "data" / "processed"
RAW_DIR.mkdir(parents=True, exist_ok=True)
PROC_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "MostafaSaad-FPnA-BI-Portfolio/1.0 (mostafasaad0091@gmail.com)",
    "Accept-Encoding": "gzip, deflate",
}

COMPANIES = [
    {"ticker": "AAPL",  "cik": "0000320193", "company_name": "Apple Inc.",             "sector": "Big Tech & Cloud",    "hq_region": "US West"},
    {"ticker": "MSFT",  "cik": "0000789019", "company_name": "Microsoft Corp.",        "sector": "Big Tech & Cloud",    "hq_region": "US West"},
    {"ticker": "GOOGL", "cik": "0001652044", "company_name": "Alphabet Inc.",          "sector": "Big Tech & Cloud",    "hq_region": "US West"},
    {"ticker": "META",  "cik": "0001326801", "company_name": "Meta Platforms Inc.",    "sector": "Big Tech & Cloud",    "hq_region": "US West"},
    {"ticker": "NVDA",  "cik": "0001045810", "company_name": "NVIDIA Corp.",           "sector": "AI & Semiconductors", "hq_region": "US West"},
    {"ticker": "AMD",   "cik": "0000002488", "company_name": "Advanced Micro Devices", "sector": "AI & Semiconductors", "hq_region": "US West"},
    {"ticker": "INTC",  "cik": "0000050863", "company_name": "Intel Corp.",            "sector": "AI & Semiconductors", "hq_region": "US West"},
    {"ticker": "AMZN",  "cik": "0001018724", "company_name": "Amazon.com Inc.",        "sector": "Global Retail",       "hq_region": "US West"},
    {"ticker": "WMT",   "cik": "0000104169", "company_name": "Walmart Inc.",           "sector": "Global Retail",       "hq_region": "US Central"},
    {"ticker": "COST",  "cik": "0000909832", "company_name": "Costco Wholesale",       "sector": "Global Retail",       "hq_region": "US West"},
    {"ticker": "V",     "cik": "0001403161", "company_name": "Visa Inc.",              "sector": "Consumer & Payments", "hq_region": "US West"},
    {"ticker": "KO",    "cik": "0000021344", "company_name": "The Coca-Cola Co.",      "sector": "Consumer & Payments", "hq_region": "US East"},
]

# Ordered priority lists of official US-GAAP XBRL tags per canonical FP&A line item
ACCOUNT_MAP = {
    "revenue": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": [
            "RevenueFromContractWithCustomerExcludingAssessedTax",
            "Revenues",
            "SalesRevenueNet",
            "RevenueFromContractWithCustomerIncludingAssessedTax",
            "SalesRevenueGoodsNet",
        ],
    },
    "cost_of_revenue": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": [
            "CostOfGoodsAndServicesSold",
            "CostOfRevenue",
            "CostOfGoodsSold",
            "CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization",
        ],
    },
    "gross_profit": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": ["GrossProfit"],
    },
    "rd_expense": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": ["ResearchAndDevelopmentExpense"],
    },
    "sga_expense": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": [
            "SellingGeneralAndAdministrativeExpense",
            "GeneralAndAdministrativeExpense",
        ],
    },
    "operating_income": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": ["OperatingIncomeLoss"],
    },
    "income_tax": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": ["IncomeTaxExpenseBenefit"],
    },
    "net_income": {
        "statement": "Income Statement",
        "unit": "USD",
        "is_flow": True,
        "tags": ["NetIncomeLoss", "ProfitLoss"],
    },
    "operating_cash_flow": {
        "statement": "Cash Flow",
        "unit": "USD",
        "is_flow": True,
        "tags": ["NetCashProvidedByUsedInOperatingActivities"],
    },
    "capex": {
        "statement": "Cash Flow",
        "unit": "USD",
        "is_flow": True,
        "tags": [
            "PaymentsToAcquirePropertyPlantAndEquipment",
            "PaymentsToAcquireProductiveAssets",
            "CapitalExpendituresIncurredButNotYetPaid",
        ],
    },
    "cash_and_equivalents": {
        "statement": "Balance Sheet",
        "unit": "USD",
        "is_flow": False,
        "tags": [
            "CashAndCashEquivalentsAtCarryingValue",
            "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents",
        ],
    },
    "total_assets": {
        "statement": "Balance Sheet",
        "unit": "USD",
        "is_flow": False,
        "tags": ["Assets"],
    },
    "total_liabilities": {
        "statement": "Balance Sheet",
        "unit": "USD",
        "is_flow": False,
        "tags": ["Liabilities"],
    },
    "stockholders_equity": {
        "statement": "Balance Sheet",
        "unit": "USD",
        "is_flow": False,
        "tags": [
            "StockholdersEquity",
            "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
        ],
    },
    "long_term_debt": {
        "statement": "Balance Sheet",
        "unit": "USD",
        "is_flow": False,
        "tags": [
            "LongTermDebtNoncurrent",
            "LongTermDebt",
            "LongTermDebtAndCapitalLeaseObligations",
        ],
    },
    "eps_diluted": {
        "statement": "Per Share",
        "unit": "USD/shares",
        "is_flow": True,
        "tags": ["EarningsPerShareDiluted"],
    },
}


def download_company_json(ticker: str, cik: str) -> dict:
    out_file = RAW_DIR / f"{ticker}.json"
    if out_file.exists() and out_file.stat().st_size > 10_000:
        return json.loads(out_file.read_text(encoding="utf-8"))

    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as resp:
        raw_bytes = resp.read()
        if resp.info().get("Content-Encoding") == "gzip":
            import gzip
            raw_bytes = gzip.decompress(raw_bytes)
    text = raw_bytes.decode("utf-8")
    out_file.write_text(text, encoding="utf-8")
    time.sleep(0.25)
    return json.loads(text)


def extract_records(comp: dict, data: dict) -> list[dict]:
    us_gaap = data.get("facts", {}).get("us-gaap", {})
    rows = []
    for account_key, cfg in ACCOUNT_MAP.items():
        unit_key = cfg["unit"]
        is_flow = cfg["is_flow"]
        for tag_priority, tag in enumerate(cfg["tags"]):
            tag_obj = us_gaap.get(tag)
            if not tag_obj:
                continue
            entries = tag_obj.get("units", {}).get(unit_key, [])
            for e in entries:
                form = str(e.get("form", ""))
                if form not in ("10-K", "10-Q"):
                    continue
                end_dt = e.get("end")
                start_dt = e.get("start")
                filed = e.get("filed", "")
                val = e.get("val")
                if end_dt is None or val is None:
                    continue
                if end_dt < "2014-01-01" or end_dt > "2026-12-31":
                    continue

                period_type = "PointInTime"
                dur_days = 0
                if is_flow:
                    if not start_dt:
                        continue
                    dur_days = (pd.Timestamp(end_dt) - pd.Timestamp(start_dt)).days
                    if 330 <= dur_days <= 395:
                        period_type = "Annual"
                    elif 70 <= dur_days <= 110:
                        period_type = "Quarterly"
                    else:
                        continue
                else:
                    # Balance sheet snapshots: keep 10-K annual and 10-Q quarterly ends
                    period_type = "Annual" if form == "10-K" else "Quarterly"

                rows.append({
                    "ticker": comp["ticker"],
                    "cik": comp["cik"],
                    "company_name": comp["company_name"],
                    "sector": comp["sector"],
                    "hq_region": comp["hq_region"],
                    "account_key": account_key,
                    "statement": cfg["statement"],
                    "gaap_tag": tag,
                    "tag_priority": tag_priority,
                    "form": form,
                    "period_type": period_type,
                    "start_date": start_dt or end_dt,
                    "end_date": end_dt,
                    "duration_days": dur_days,
                    "filed_date": filed,
                    "fiscal_year_sec": e.get("fy"),
                    "fiscal_period_sec": e.get("fp"),
                    "val": float(val),
                })
    return rows


def main():
    all_rows = []
    for c in COMPANIES:
        print(f"Fetching SEC EDGAR XBRL for {c['ticker']} ({c['company_name']})...")
        data = download_company_json(c["ticker"], c["cik"])
        recs = extract_records(c, data)
        print(f"  -> Extracted {len(recs):,} audited XBRL observations")
        all_rows.extend(recs)

    df = pd.DataFrame(all_rows)
    out_csv = PROC_DIR / "sec_audited_financials_raw.csv"
    df.to_csv(out_csv, index=False)
    print(f"\nSaved {len(df):,} total official SEC EDGAR XBRL records -> {out_csv}")
    print(df.groupby(["ticker", "period_type"]).size().unstack(fill_value=0))


if __name__ == "__main__":
    main()
