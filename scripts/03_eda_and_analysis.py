"""Stage 6 & 7: Exploratory Data Analysis and Statistical Analysis."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy import stats


ROOT = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT / "dataset" / "retail_store_inventory_cleaned.csv"
OUT_JSON = ROOT / "script" / "analysis_summary.json"


def compute_metrics(g: pd.DataFrame) -> dict:
    sold = g["Units Sold"].sum()
    inv = g["Inventory Level"].sum()
    ordered = g["Units Ordered"].sum()
    fc_clean = g["Demand_Forecast_Clean"].sum()
    abs_err = g["Forecast_Abs_Error"].sum()
    err = g["Forecast_Error"].sum()
    rmse = float(np.sqrt(g["Forecast_Sq_Error"].mean()))
    mae = float(g["Forecast_Abs_Error"].mean())
    bias = float(g["Forecast_Error"].mean())
    wape = float(abs_err / sold * 100.0) if sold > 0 else np.nan
    fc_acc = float(100.0 - wape) if not np.isnan(wape) else np.nan
    sell_through = float(sold / inv * 100.0) if inv > 0 else np.nan
    return {
        "rows": int(len(g)),
        "total_units_sold": int(sold),
        "avg_units_sold": round(float(g["Units Sold"].mean()), 2),
        "total_inventory": int(inv),
        "avg_inventory": round(float(g["Inventory Level"].mean()), 2),
        "total_units_ordered": int(ordered),
        "avg_units_ordered": round(float(g["Units Ordered"].mean()), 2),
        "total_forecast_clean": round(float(fc_clean), 2),
        "revenue_gross": round(float(g["Revenue_Gross"].sum()), 2),
        "revenue_net": round(float(g["Revenue_Net"].sum()), 2),
        "avg_price": round(float(g["Price"].mean()), 2),
        "avg_effective_price": round(float(g["Effective_Price"].mean()), 2),
        "avg_discount_pct": round(float(g["Discount"].mean()), 2),
        "mae": round(mae, 3),
        "rmse": round(rmse, 3),
        "bias": round(bias, 3),
        "wape_pct": round(wape, 2),
        "forecast_accuracy_pct": round(fc_acc, 2),
        "sell_through_pct": round(sell_through, 2),
        "overstock_share_pct": round(float((g["Stock_Status"] == "Overstock (<30%)").mean() * 100.0), 2),
        "tight_stock_share_pct": round(float((g["Stock_Status"] == "Stok Ketat (>=80%)").mean() * 100.0), 2),
    }


def group_summary(df: pd.DataFrame, col: str) -> list[dict]:
    rows = []
    for key, g in df.groupby(col):
        d = {col: str(key)}
        d.update(compute_metrics(g))
        rows.append(d)
    return sorted(rows, key=lambda x: x["total_units_sold"], reverse=True)


def main() -> None:
    df = pd.read_csv(CLEAN_CSV)
    overall = compute_metrics(df)

    # Check negative forecast investigation
    neg = df[df["Is_Negative_Forecast"] == 1]
    neg_info = {
        "count": int(len(neg)),
        "pct": round(float(len(neg) / len(df) * 100.0), 3),
        "units_sold_min": int(neg["Units Sold"].min()),
        "units_sold_max": int(neg["Units Sold"].max()),
        "units_sold_mean": round(float(neg["Units Sold"].mean()), 2),
        "raw_fc_min": round(float(neg["Demand_Forecast_Raw"].min()), 2),
        "raw_fc_max": round(float(neg["Demand_Forecast_Raw"].max()), 2),
    }

    # Yearly & Monthly trends
    by_year = group_summary(df, "Year")
    by_ym = []
    for ym, g in df.groupby("Year_Month"):
        d = {"Year_Month": ym}
        d.update(compute_metrics(g))
        by_ym.append(d)
    by_ym.sort(key=lambda x: x["Year_Month"])

    # Complete years only (2022 & 2023) for YoY comparison
    df_22_23 = df[df["Is_Complete_Year"] == 1]
    yoy_22 = compute_metrics(df_22_23[df_22_23["Year"] == 2022])
    yoy_23 = compute_metrics(df_22_23[df_22_23["Year"] == 2023])

    # Segmentations
    by_category = group_summary(df, "Category")
    by_region = group_summary(df, "Region")
    by_store = group_summary(df, "Store ID")
    by_product = group_summary(df, "Product ID")
    by_season = group_summary(df, "Seasonality")
    by_weather = group_summary(df, "Weather Condition")
    by_promo = group_summary(df, "Holiday/Promotion")
    by_discount = group_summary(df, "Discount")
    by_price_pos = group_summary(df, "Price_Position")
    by_stock_status = group_summary(df, "Stock_Status")

    # Correlations
    corr_cols = [
        "Inventory Level",
        "Units Sold",
        "Units Ordered",
        "Demand_Forecast_Clean",
        "Price",
        "Discount",
        "Effective_Price",
        "Competitor Pricing",
        "Holiday/Promotion",
        "Forecast_Abs_Error",
        "Sell_Through_Rate",
    ]
    corr_pearson = df[corr_cols].corr(method="pearson").round(4).to_dict()
    corr_spearman = df[corr_cols].corr(method="spearman").round(4).to_dict()

    # Statistical hypothesis tests
    # 1. Holiday/Promotion effect on Units Sold
    promo_0 = df.loc[df["Holiday/Promotion"] == 0, "Units Sold"]
    promo_1 = df.loc[df["Holiday/Promotion"] == 1, "Units Sold"]
    t_promo, p_promo = stats.ttest_ind(promo_1, promo_0, equal_var=False)

    # 2. Category differences in Units Sold (one-way ANOVA)
    cat_groups = [g["Units Sold"].values for _, g in df.groupby("Category")]
    f_cat, p_cat = stats.f_oneway(*cat_groups)

    # 3. Region differences in Units Sold (one-way ANOVA)
    reg_groups = [g["Units Sold"].values for _, g in df.groupby("Region")]
    f_reg, p_reg = stats.f_oneway(*reg_groups)

    # 4. Weather differences in Units Sold (one-way ANOVA)
    w_groups = [g["Units Sold"].values for _, g in df.groupby("Weather Condition")]
    f_weather, p_weather = stats.f_oneway(*w_groups)

    # 5. Seasonality differences in Units Sold (one-way ANOVA)
    s_groups = [g["Units Sold"].values for _, g in df.groupby("Seasonality")]
    f_season, p_season = stats.f_oneway(*s_groups)

    # 6. Discount levels effect on Units Sold (one-way ANOVA)
    d_groups = [g["Units Sold"].values for _, g in df.groupby("Discount")]
    f_disc, p_disc = stats.f_oneway(*d_groups)

    # 7. Store differences in Units Sold (one-way ANOVA)
    st_groups = [g["Units Sold"].values for _, g in df.groupby("Store ID")]
    f_store, p_store = stats.f_oneway(*st_groups)

    # 8. Weekend vs Weekday Units Sold
    wknd = df.loc[df["Is_Weekend"] == 1, "Units Sold"]
    wkdy = df.loc[df["Is_Weekend"] == 0, "Units Sold"]
    t_wknd, p_wknd = stats.ttest_ind(wknd, wkdy, equal_var=False)

    # 9. One-sample t-test on Forecast Error (is bias != 0 statistically significant?)
    t_bias, p_bias = stats.ttest_1samp(df["Forecast_Error"], 0.0)

    # 10. Pearson r between Inventory Level and Units Sold, Price and Units Sold, Forecast and Units Sold
    r_inv_sold, p_inv_sold = stats.pearsonr(df["Inventory Level"], df["Units Sold"])
    r_fc_sold, p_fc_sold = stats.pearsonr(df["Demand_Forecast_Clean"], df["Units Sold"])
    r_price_sold, p_price_sold = stats.pearsonr(df["Price"], df["Units Sold"])
    r_effp_sold, p_effp_sold = stats.pearsonr(df["Effective_Price"], df["Units Sold"])
    r_inv_ord, p_inv_ord = stats.pearsonr(df["Inventory Level"], df["Units Ordered"])

    tests = {
        "promo_ttest": {"mean_no_promo": round(float(promo_0.mean()), 3), "mean_promo": round(float(promo_1.mean()), 3), "t": round(float(t_promo), 4), "p": float(p_promo)},
        "weekend_ttest": {"mean_weekday": round(float(wkdy.mean()), 3), "mean_weekend": round(float(wknd.mean()), 3), "t": round(float(t_wknd), 4), "p": float(p_wknd)},
        "forecast_bias_1samp": {"mean_bias": round(float(df["Forecast_Error"].mean()), 4), "t": round(float(t_bias), 4), "p": float(p_bias)},
        "anova_category": {"F": round(float(f_cat), 4), "p": float(p_cat)},
        "anova_region": {"F": round(float(f_reg), 4), "p": float(p_reg)},
        "anova_store": {"F": round(float(f_store), 4), "p": float(p_store)},
        "anova_weather": {"F": round(float(f_weather), 4), "p": float(p_weather)},
        "anova_season": {"F": round(float(f_season), 4), "p": float(p_season)},
        "anova_discount": {"F": round(float(f_disc), 4), "p": float(p_disc)},
        "corr_inventory_sold": {"r": round(float(r_inv_sold), 4), "p": float(p_inv_sold)},
        "corr_forecast_sold": {"r": round(float(r_fc_sold), 4), "p": float(p_fc_sold)},
        "corr_price_sold": {"r": round(float(r_price_sold), 4), "p": float(p_price_sold)},
        "corr_eff_price_sold": {"r": round(float(r_effp_sold), 4), "p": float(p_effp_sold)},
        "corr_inventory_ordered": {"r": round(float(r_inv_ord), 4), "p": float(p_inv_ord)},
    }

    summary = {
        "overall": overall,
        "negative_forecast_info": neg_info,
        "yoy_2022": yoy_22,
        "yoy_2023": yoy_23,
        "by_year": by_year,
        "by_year_month": by_ym,
        "by_category": by_category,
        "by_region": by_region,
        "by_store": by_store,
        "by_product": by_product,
        "by_season": by_season,
        "by_weather": by_weather,
        "by_promo": by_promo,
        "by_discount": by_discount,
        "by_price_pos": by_price_pos,
        "by_stock_status": by_stock_status,
        "tests": tests,
        "corr_pearson_units_sold": corr_pearson["Units Sold"],
        "corr_spearman_units_sold": corr_spearman["Units Sold"],
    }

    OUT_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("=== OVERALL KPI ===")
    print(json.dumps(overall, indent=2))
    print("\n=== TESTS ===")
    print(json.dumps(tests, indent=2))
    print("\n=== BY CATEGORY ===")
    for row in by_category:
        print(row)
    print("\n=== BY STOCK STATUS ===")
    for row in by_stock_status:
        print(row)
    print("\n=== TOP/BOTTOM 3 PRODUCTS ===")
    print("Top 3:", [(p["Product ID"], p["total_units_sold"], p["wape_pct"]) for p in by_product[:3]])
    print("Bottom 3:", [(p["Product ID"], p["total_units_sold"], p["wape_pct"]) for p in by_product[-3:]])


if __name__ == "__main__":
    main()
