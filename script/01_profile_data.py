"""Data profiling and quality assessment for retail_store_inventory.csv."""
from pathlib import Path
import json
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
RAW_CSV = ROOT / "dataset" / "retail_store_inventory.csv"


def main() -> None:
    df = pd.read_csv(RAW_CSV)
    print("=== BASIC DIMENSIONS ===")
    print(f"Rows: {len(df)}, Cols: {df.shape[1]}")
    print("Columns:", list(df.columns))

    print("\n=== MISSING & WHITESPACE ===")
    print("Null counts:\n", df.isnull().sum().to_dict())
    for col in df.select_dtypes(include="object").columns:
        ws = (df[col].str.strip() != df[col]).sum()
        if ws > 0:
            print(f"Whitespace mismatch in {col}: {ws}")

    print("\n=== DUPLICATES ===")
    print("Exact duplicate rows:", int(df.duplicated().sum()))
    print("Duplicate (Date, Store ID, Product ID):", int(df.duplicated(subset=["Date", "Store ID", "Product ID"]).sum()))

    print("\n=== DATE COVERAGE ===")
    dates = pd.to_datetime(df["Date"])
    full_range = pd.date_range(dates.min(), dates.max(), freq="D")
    missing_dates = sorted(set(full_range) - set(dates.unique()))
    print(f"Min: {dates.min().date()}, Max: {dates.max().date()}, Unique dates: {dates.nunique()}, Expected daily: {len(full_range)}, Missing dates: {len(missing_dates)}")
    print("Rows per year:\n", dates.dt.year.value_counts().sort_index().to_dict())

    print("\n=== DIMENSION CONSISTENCY / MAPPINGS ===")
    print("Store ID -> unique Regions:", df.groupby("Store ID")["Region"].nunique().to_dict())
    print("Product ID -> unique Categories:", df.groupby("Product ID")["Category"].nunique().to_dict())
    print("Date -> unique Seasonality:", int((df.groupby("Date")["Seasonality"].nunique() > 1).sum()))
    print("Date -> unique Weather Condition:", int((df.groupby("Date")["Weather Condition"].nunique() > 1).sum()))
    print("Store ID x Region counts:\n", df.groupby(["Store ID", "Region"]).size().unstack(fill_value=0))
    print("Category distribution:\n", df["Category"].value_counts().to_dict())
    print("Region distribution:\n", df["Region"].value_counts().to_dict())
    print("Weather distribution:\n", df["Weather Condition"].value_counts().to_dict())
    print("Seasonality distribution:\n", df["Seasonality"].value_counts().to_dict())
    print("Discount unique values:\n", df["Discount"].value_counts().sort_index().to_dict())
    print("Holiday/Promotion unique values:\n", df["Holiday/Promotion"].value_counts().sort_index().to_dict())

    print("\n=== VALIDITY & DOMAIN CHECKS ===")
    print("Demand Forecast < 0 count:", int((df["Demand Forecast"] < 0).sum()), f"({(df['Demand Forecast'] < 0).mean()*100:.2f}%)")
    print("Demand Forecast < 0 min/max:", df.loc[df["Demand Forecast"] < 0, "Demand Forecast"].min(), df.loc[df["Demand Forecast"] < 0, "Demand Forecast"].max())
    print("Units Sold == 0 count:", int((df["Units Sold"] == 0).sum()))
    print("Units Sold > Inventory Level count:", int((df["Units Sold"] > df["Inventory Level"]).sum()))
    print("Inventory Level <= 0 count:", int((df["Inventory Level"] <= 0).sum()))
    print("Price <= 0 count:", int((df["Price"] <= 0).sum()))
    print("Competitor Pricing <= 0 count:", int((df["Competitor Pricing"] <= 0).sum()))

    print("\n=== DESCRIPTIVE STATS (NUMERIC) ===")
    num_cols = ["Inventory Level", "Units Sold", "Units Ordered", "Demand Forecast", "Price", "Discount", "Competitor Pricing"]
    stats = df[num_cols].agg(["count", "mean", "std", "min", "median", "max", "skew"]).T
    stats["q25"] = df[num_cols].quantile(0.25)
    stats["q75"] = df[num_cols].quantile(0.75)
    stats["iqr"] = stats["q75"] - stats["q25"]
    print(stats.round(4).to_string())

    print("\n=== OUTLIERS (IQR 1.5x) ===")
    for c in num_cols:
        q1, q3 = df[c].quantile([0.25, 0.75])
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        cnt = int(((df[c] < lo) | (df[c] > hi)).sum())
        print(f"{c}: IQR bounds [{lo:.2f}, {hi:.2f}], outliers = {cnt} ({cnt/len(df)*100:.3f}%)")

    print("\n=== FORECAST ERROR PREVIEW ===")
    err = df["Units Sold"] - df["Demand Forecast"]
    abs_err = err.abs()
    print(f"Bias (Units Sold - Forecast) mean: {err.mean():.4f}, median: {err.median():.4f}")
    print(f"MAE: {abs_err.mean():.4f}, RMSE: {np.sqrt((err**2).mean()):.4f}")
    print(f"Abs error min/max: {abs_err.min():.4f} / {abs_err.max():.4f}")


if __name__ == "__main__":
    main()
