import pandas as pd

def calculate_kpis(df: pd.DataFrame) -> dict:
    kpis = {}

    kpis["total_revenue"]   = round(df["sales"].sum(), 2)
    kpis["total_orders"]    = df["ordernumber"].nunique()
    kpis["avg_order_value"] = round(df["sales"].mean(), 2)
    kpis["top_product"]     = df.groupby("productline")["sales"].sum().idxmax()
    kpis["top_customer"]    = df.groupby("customername")["sales"].sum().idxmax()
    kpis["best_month"]      = (
        df.groupby("month_name")["sales"].sum().idxmax()
    )

    # Monthly trend — saved as CSV for Power BI
    monthly = (
        df.groupby(["year", "month", "month_name"])["sales"]
        .sum()
        .reset_index()
        .sort_values(["year", "month"])
    )

    # Product breakdown
    by_product = (
        df.groupby("productline")["sales"]
        .sum()
        .reset_index()
        .rename(columns={"sales": "total_sales"})
    )

    # Customer ranking
    by_customer = (
        df.groupby("customername")["sales"]
        .sum()
        .reset_index()
        .sort_values("sales", ascending=False)
        .head(10)
    )

    return kpis, monthly, by_product, by_customer