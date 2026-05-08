import pandas as pd

def load_and_clean(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath, encoding="latin1")

    # Standardise column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Drop rows with missing critical fields
    df.dropna(subset=["sales", "orderdate", "customername"], inplace=True)

    # Parse dates — handles mixed formats in this dataset
    df["orderdate"] = pd.to_datetime(
        df["orderdate"],
        dayfirst=False,
        infer_datetime_format=True,
        errors="coerce"
    )

    df["year"]       = df["orderdate"].dt.year
    df["month"]      = df["orderdate"].dt.month
    df["month_name"] = df["orderdate"].dt.strftime("%b")

    # Clean numeric columns
    df["sales"]            = pd.to_numeric(df["sales"],            errors="coerce").fillna(0)
    df["quantityordered"]  = pd.to_numeric(df["quantityordered"],  errors="coerce").fillna(0)

    return df