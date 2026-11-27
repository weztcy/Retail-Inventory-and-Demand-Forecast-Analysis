"""Stage 4 & 5: Data cleaning and feature transformation for retail_store_inventory.csv."""
from pathlib import Path
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
RAW_CSV = ROOT / "dataset" / "retail_store_inventory.csv"
CLEAN_CSV = ROOT / "dataset" / "retail_store_inventory_cleaned.csv"


def build_cleaned_dataset(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["Date"] = pd.to_datetime(out["Date"])

    # Trim strings consistently
    for col in ["Store ID", "Product ID", "Category", "Region", "Weather Condition", "Seasonality"]:
        out[col] = out[col].astype(str).str.strip()

    # Stage 4: Handle invalid negative Demand Forecast values
    out["Demand_Forecast_Raw"] = out["Demand Forecast"].astype(float)
    out["Is_Negative_Forecast"] = (out["Demand_Forecast_Raw"] < 0).astype(int)
    out["Demand_Forecast_Clean"] = out["Demand_Forecast_Raw"].clip(lower=0.0).round(2)

    # Stage 5: Calendar & temporal features
    out["Year"] = out["Date"].dt.year
    out["Quarter"] = "Q" + out["Date"].dt.quarter.astype(str)
    out["Month"] = out["Date"].dt.month
    out["Month_Name"] = out["Date"].dt.strftime("%b")
    out["Year_Month"] = out["Date"].dt.strftime("%Y-%m")
    out["Day_of_Week"] = out["Date"].dt.day_name()
    out["Is_Weekend"] = out["Date"].dt.dayofweek.isin([5, 6]).astype(int)
    out["Is_Complete_Year"] = out["Year"].isin([2022, 2023]).astype(int)

    # Pricing & revenue features
    out["Effective_Price"] = (out["Price"] * (1.0 - out["Discount"] / 100.0)).round(4)
    out["Revenue_Gross"] = (out["Units Sold"] * out["Price"]).round(2)
    out["Revenue_Net"] = (out["Units Sold"] * out["Effective_Price"]).round(2)
    out["Discount_Impact"] = (out["Revenue_Gross"] - out["Revenue_Net"]).round(2)
    out["Price_Diff_Competitor"] = (out["Price"] - out["Competitor Pricing"]).round(2)
    out["Effective_Price_Diff_Comp"] = (out["Effective_Price"] - out["Competitor Pricing"]).round(2)

    rel_diff = (out["Effective_Price"] - out["Competitor Pricing"]) / out["Competitor Pricing"]
    out["Price_Position"] = np.select(
        [rel_diff < -0.05, rel_diff > 0.05],
        ["Lebih Murah (>5%)", "Lebih Mahal (>5%)"],
        default="Setara (±5%)",
    )

    # Forecast accuracy features (Actual - Forecast)
    out["Forecast_Error_Raw"] = (out["Units Sold"] - out["Demand_Forecast_Raw"]).round(4)
    out["Forecast_Error"] = (out["Units Sold"] - out["Demand_Forecast_Clean"]).round(4)
    out["Forecast_Abs_Error"] = out["Forecast_Error"].abs().round(4)
    out["Forecast_Sq_Error"] = (out["Forecast_Error"] ** 2).round(4)

    # Inventory & replenishment features
    out["Post_Sale_Inventory"] = out["Inventory Level"] - out["Units Sold"]
    out["Projected_End_Inventory"] = out["Post_Sale_Inventory"] + out["Units Ordered"]
    out["Sell_Through_Rate"] = (out["Units Sold"] / out["Inventory Level"]).round(4)
    out["Order_to_Sales_Ratio"] = np.where(
        out["Units Sold"] > 0,
        (out["Units Ordered"] / out["Units Sold"]).round(4),
        np.nan,
    )
    out["Stock_Status"] = np.select(
        [out["Sell_Through_Rate"] >= 0.80, out["Sell_Through_Rate"] < 0.30],
        ["Stok Ketat (>=80%)", "Overstock (<30%)"],
        default="Seimbang (30-80%)",
    )

    # Format Date back to ISO string for universal CSV / Power Query compatibility
    out["Date"] = out["Date"].dt.strftime("%Y-%m-%d")
    return out


def main() -> None:
    raw = pd.read_csv(RAW_CSV)
    cleaned = build_cleaned_dataset(raw)
    cleaned.to_csv(CLEAN_CSV, index=False)

    print(f"Saved cleaned dataset to {CLEAN_CSV}")
    print(f"Raw shape: {raw.shape} -> Cleaned shape: {cleaned.shape}")
    print("Negative Demand Forecast before:", int((raw["Demand Forecast"] < 0).sum()))
    print("Negative Demand Forecast after (Clean):", int((cleaned["Demand_Forecast_Clean"] < 0).sum()))
    print("Null counts in cleaned key columns:", cleaned[["Date", "Store ID", "Product ID", "Demand_Forecast_Clean", "Revenue_Net", "Sell_Through_Rate"]].isnull().sum().to_dict())
    print("Stock_Status counts:\n", cleaned["Stock_Status"].value_counts().to_dict())
    print("Price_Position counts:\n", cleaned["Price_Position"].value_counts().to_dict())
    print("Raw vs Clean MAE:", round((raw["Units Sold"] - raw["Demand Forecast"]).abs().mean(), 4), "vs", round(cleaned["Forecast_Abs_Error"].mean(), 4))
    print("Raw vs Clean Bias:", round((raw["Units Sold"] - raw["Demand Forecast"]).mean(), 4), "vs", round(cleaned["Forecast_Error"].mean(), 4))


if __name__ == "__main__":
    main()
