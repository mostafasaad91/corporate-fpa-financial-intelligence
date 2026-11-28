"""
Load the reconciled Corporate FP&A Star Schema (7 tables) directly into
SQL Server (`localhost\\SQLEXPRESS`, database `CorporateFPnA`, schema `pbi`)
so Power BI Desktop (`CorporateFPnA.pbip`) refreshes straight from SQL Server.
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd
import pyodbc

ROOT = Path(__file__).resolve().parents[1]
STAR_DIR = ROOT / "outputs" / "star_schema"

SERVER = r"localhost\SQLEXPRESS"
DATABASE = "CorporateFPnA"


def get_driver() -> str:
    drivers = pyodbc.drivers()
    for pref in ("ODBC Driver 18 for SQL Server", "ODBC Driver 17 for SQL Server", "SQL Server"):
        if pref in drivers:
            return pref
    raise RuntimeError(f"No SQL Server ODBC driver found. Installed: {drivers}")


def connect(db: str = "master") -> pyodbc.Connection:
    drv = get_driver()
    extra = "TrustServerCertificate=yes;Encrypt=yes;" if "18" in drv else "TrustServerCertificate=yes;"
    conn_str = f"DRIVER={{{drv}}};SERVER={SERVER};DATABASE={db};Trusted_Connection=yes;{extra}"
    return pyodbc.connect(conn_str, autocommit=True)


DDL_STATEMENTS = [
    "IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = 'pbi') EXEC('CREATE SCHEMA pbi');",
    """
    IF OBJECT_ID('pbi.DimCompany', 'U') IS NOT NULL DROP TABLE pbi.DimCompany;
    CREATE TABLE pbi.DimCompany (
        company_key   INT           NOT NULL PRIMARY KEY,
        ticker        NVARCHAR(16)  NOT NULL,
        company_name  NVARCHAR(120) NOT NULL,
        sector        NVARCHAR(64)  NOT NULL,
        hq_region     NVARCHAR(32)  NOT NULL,
        fy_end_month  NVARCHAR(12)  NOT NULL
    );
    """,
    """
    IF OBJECT_ID('pbi.DimDate', 'U') IS NOT NULL DROP TABLE pbi.DimDate;
    CREATE TABLE pbi.DimDate (
        date_key      INT          NOT NULL PRIMARY KEY,
        [date]        DATE         NOT NULL,
        fiscal_year   INT          NOT NULL,
        quarter_num   INT          NOT NULL,
        quarter_label NVARCHAR(8)  NOT NULL,
        year_quarter  NVARCHAR(12) NOT NULL,
        month_num     INT          NOT NULL,
        month_name    NVARCHAR(12) NOT NULL,
        is_year_end   BIT          NOT NULL
    );
    """,
    """
    IF OBJECT_ID('pbi.DimAccount', 'U') IS NOT NULL DROP TABLE pbi.DimAccount;
    CREATE TABLE pbi.DimAccount (
        account_key   INT          NOT NULL PRIMARY KEY,
        account_code  NVARCHAR(16) NOT NULL,
        account_name  NVARCHAR(64) NOT NULL,
        statement     NVARCHAR(32) NOT NULL,
        category      NVARCHAR(32) NOT NULL,
        [sign]        INT          NOT NULL,
        sort_order    INT          NOT NULL,
        is_subtotal   BIT          NOT NULL
    );
    """,
    """
    IF OBJECT_ID('pbi.FactFinancials', 'U') IS NOT NULL DROP TABLE pbi.FactFinancials;
    CREATE TABLE pbi.FactFinancials (
        company_key           INT            NOT NULL,
        date_key              INT            NOT NULL,
        fiscal_date           DATE           NOT NULL,
        fiscal_year           INT            NOT NULL,
        end_date              DATE           NOT NULL,
        revenue               DECIMAL(18,2)  NOT NULL,
        cost_of_revenue       DECIMAL(18,2)  NOT NULL,
        gross_profit          DECIMAL(18,2)  NOT NULL,
        rd_expense            DECIMAL(18,2)  NOT NULL,
        sga_expense           DECIMAL(18,2)  NOT NULL,
        other_opex            DECIMAL(18,2)  NOT NULL,
        total_opex            DECIMAL(18,2)  NOT NULL,
        operating_income      DECIMAL(18,2)  NOT NULL,
        income_tax            DECIMAL(18,2)  NOT NULL,
        non_op_other          DECIMAL(18,2)  NOT NULL,
        net_income            DECIMAL(18,2)  NOT NULL,
        operating_cash_flow   DECIMAL(18,2)  NOT NULL,
        capex                 DECIMAL(18,2)  NOT NULL,
        free_cash_flow        DECIMAL(18,2)  NOT NULL,
        cash_and_equivalents  DECIMAL(18,2)  NOT NULL,
        total_assets          DECIMAL(18,2)  NOT NULL,
        total_liabilities     DECIMAL(18,2)  NOT NULL,
        stockholders_equity   DECIMAL(18,2)  NOT NULL,
        long_term_debt        DECIMAL(18,2)  NOT NULL,
        plan_revenue          DECIMAL(18,2)  NOT NULL,
        plan_operating_income DECIMAL(18,2)  NOT NULL,
        plan_net_income       DECIMAL(18,2)  NOT NULL,
        plan_fcf              DECIMAL(18,2)  NOT NULL
    );
    """,
    """
    IF OBJECT_ID('pbi.FactPnLStatement', 'U') IS NOT NULL DROP TABLE pbi.FactPnLStatement;
    CREATE TABLE pbi.FactPnLStatement (
        company_key    INT           NOT NULL,
        date_key       INT           NOT NULL,
        fiscal_date    DATE          NOT NULL,
        fiscal_year    INT           NOT NULL,
        account_key    INT           NOT NULL,
        actual_usd_m   DECIMAL(18,2) NOT NULL,
        plan_usd_m     DECIMAL(18,2) NOT NULL,
        variance_usd_m DECIMAL(18,2) NOT NULL
    );
    """,
    """
    IF OBJECT_ID('pbi.FactVarianceBridge', 'U') IS NOT NULL DROP TABLE pbi.FactVarianceBridge;
    CREATE TABLE pbi.FactVarianceBridge (
        company_key  INT           NOT NULL,
        date_key     INT           NOT NULL,
        fiscal_date  DATE          NOT NULL,
        fiscal_year  INT           NOT NULL,
        step_order   INT           NOT NULL,
        bridge_step  NVARCHAR(64)  NOT NULL,
        amount_usd_m DECIMAL(18,2) NOT NULL
    );
    """,
    """
    IF OBJECT_ID('pbi.FactDuPontAnalysis', 'U') IS NOT NULL DROP TABLE pbi.FactDuPontAnalysis;
    CREATE TABLE pbi.FactDuPontAnalysis (
        company_key          INT           NOT NULL,
        date_key             INT           NOT NULL,
        fiscal_date          DATE          NOT NULL,
        fiscal_year          INT           NOT NULL,
        gross_margin_pct     DECIMAL(10,2) NULL,
        operating_margin_pct DECIMAL(10,2) NULL,
        net_margin_pct       DECIMAL(10,2) NULL,
        fcf_margin_pct       DECIMAL(10,2) NULL,
        rd_pct_rev           DECIMAL(10,2) NULL,
        capex_pct_rev        DECIMAL(10,2) NULL,
        cash_conversion_pct  DECIMAL(10,2) NULL,
        yoy_rev_growth_pct   DECIMAL(10,2) NULL,
        rule_of_40           DECIMAL(10,2) NULL,
        asset_turnover       DECIMAL(10,3) NULL,
        equity_multiplier    DECIMAL(10,3) NULL,
        roa_pct              DECIMAL(10,2) NULL,
        roe_pct              DECIMAL(10,2) NULL,
        debt_to_equity       DECIMAL(10,3) NULL
    );
    """,
]


def load_table(cur: pyodbc.Cursor, table_name: str, csv_path: Path):
    df = pd.read_csv(csv_path)
    cols = list(df.columns)
    col_sql = ", ".join(f"[{c}]" for c in cols)
    placeholders = ", ".join("?" for _ in cols)
    sql = f"INSERT INTO pbi.{table_name} ({col_sql}) VALUES ({placeholders})"

    rows = []
    for rec in df.itertuples(index=False, name=None):
        rows.append(tuple(None if pd.isna(v) else v for v in rec))

    cur.fast_executemany = True
    cur.executemany(sql, rows)
    print(f"  Loaded pbi.{table_name:<20} -> {len(rows):>5,} rows")


def main():
    print(f"Connecting to SQL Server ({SERVER})...")
    with connect("master") as conn:
        cur = conn.cursor()
        cur.execute(f"IF DB_ID(N'{DATABASE}') IS NULL CREATE DATABASE [{DATABASE}];")
    print(f"Database [{DATABASE}] ready.")

    with connect(DATABASE) as conn:
        cur = conn.cursor()
        for ddl in DDL_STATEMENTS:
            cur.execute(ddl)

        for tbl in [
            "DimCompany",
            "DimDate",
            "DimAccount",
            "FactFinancials",
            "FactPnLStatement",
            "FactVarianceBridge",
            "FactDuPontAnalysis",
        ]:
            load_table(cur, tbl, STAR_DIR / f"{tbl}.csv")

        # Execute executive SQL views from sql/02_fpa_analytical_views.sql
        views_sql = (ROOT / "sql" / "02_fpa_analytical_views.sql").read_text(encoding="utf-8")
        for batch in views_sql.split("\nGO"):
            stmt = batch.strip()
            if stmt:
                cur.execute(stmt)

        # Verify row counts
        print("\nSQL Server Star Schema Verification:")
        for tbl in ["DimCompany", "DimDate", "DimAccount", "FactFinancials", "FactPnLStatement", "FactVarianceBridge", "FactDuPontAnalysis"]:
            cnt = cur.execute(f"SELECT COUNT(*) FROM pbi.{tbl}").fetchone()[0]
            print(f"  pbi.{tbl:<20} = {cnt:>5,} rows")
        rev24 = cur.execute("SELECT SUM(revenue) / 1000.0 FROM pbi.FactFinancials WHERE fiscal_year = 2024").fetchone()[0]
        print(f"  FY2024 Combined Revenue (SQL Check) = ${rev24:,.2f}B")


if __name__ == "__main__":
    main()
