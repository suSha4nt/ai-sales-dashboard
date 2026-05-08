import pandas as pd
from src.clean    import load_and_clean
from src.kpis     import calculate_kpis
from src.insights import generate_insights

RAW_PATH       = "data/raw/sales_data_sample.csv"
PROCESSED_PATH = "data/processed/"

def main():
    print("── Step 1: Loading and cleaning data ──")
    df = load_and_clean(RAW_PATH)
    df.to_csv(f"{PROCESSED_PATH}cleaned_sales.csv", index=False)
    print(f"  Cleaned rows: {len(df)}")

    print("── Step 2: Calculating KPIs ──")
    kpis, monthly, by_product, by_customer = calculate_kpis(df)

    for k, v in kpis.items():
        print(f"  {k}: {v}")

    monthly.to_csv(f"{PROCESSED_PATH}monthly_sales.csv",    index=False)
    by_product.to_csv(f"{PROCESSED_PATH}by_product.csv",   index=False)
    by_customer.to_csv(f"{PROCESSED_PATH}by_customer.csv", index=False)

    print("── Step 3: Generating AI insights ──")
    insights = generate_insights(kpis)
    print(insights)

    with open(f"{PROCESSED_PATH}insights.txt", "w") as f:
        f.write(insights)

    print("\n✅ All files saved to data/processed/")
    print("   Now open Power BI and load the CSV files.")

if __name__ == "__main__":
    main()