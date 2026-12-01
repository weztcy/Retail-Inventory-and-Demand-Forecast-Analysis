# Retail Inventory and Demand Forecast Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Hybrid_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python_%7C_DAX-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-Power_BI_%7C_SciPy-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_Power_Query-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Power_BI_Charts-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Power_BI_Desktop-blueviolet)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV_%2F_JSON-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This repository presents a hybrid Business Intelligence and statistical analytics audit of daily multi-store retail inventory, replenishment, pricing, and demand forecasting operations across 73,100 records covering 5 stores and 20 products from January 1, 2022 to January 1, 2024. The project pairs reproducible Python data profiling, cleaning, feature engineering, and inferential hypothesis testing with a Power BI star-schema semantic model and dark-mode executive dashboard to evaluate forecast bias, stock efficiency, and segment performance.

## Business Understanding

Multi-store retail operations rely on accurate demand forecasts and responsive stock replenishment to balance working capital against product availability. Excess inventory ties up capital and slows stock turnover, while tight stock positions expose stores to lost sales and lower service levels. Using daily store-product operational records, this analysis addresses the following core business questions:

- **BQ1 (Performance & Trends):** How do unit sales, net revenue, inventory levels, and demand forecasts evolve across 2022–2024, and is there structural year-over-year growth between complete calendar years 2022 and 2023?
- **BQ2 (Forecast Accuracy & Bias):** What are the aggregate and segmented forecast error rates (`WAPE`, `MAE`, `RMSE`), and does the forecasting system exhibit statistically significant bias or invalid negative projections?
- **BQ3 (Replenishment Efficiency):** How are stock health regimes (`Overstock <30%`, `Balanced 30-80%`, `Tight Stock >=80%`) distributed, and do replenishment order quantities (`Units Ordered`) respond dynamically to current `Inventory Level` and actual sales?
- **BQ4 (Segment Comparison):** How do sales volume, net revenue, sell-through rate, and forecast accuracy vary across `Category`, `Region`, `Store ID`, and `Product ID`?
- **BQ5 (Pricing, Promotions & External Factors):** Do discounts, holiday/promotion flags, effective price, competitor pricing, seasonality, or weather conditions demonstrate statistically significant associations with `Units Sold`?

## Dataset & Data Sources

The analysis operates on a balanced daily panel dataset (`5 stores × 20 products × 731 days = 73,100 rows`) stored in `dataset/`, accompanied by a cleaned and feature-engineered dataset generated via Python and an identical Power Query M pipeline inside Power BI. Note that year `2024` contains only a single day (`2024-01-01`, 100 rows), so full-year comparisons evaluate `2022` vs `2023`.

| Dataset | Source | Period | Rows | Columns | Format |
|---|---|---|---:|---:|---|
| [retail_store_inventory.csv](dataset/retail_store_inventory.csv) | Raw multi-store daily inventory & demand panel (`dataset/`) | 2022-01-01 to 2024-01-01 | 73,100 | 15 | CSV |
| [retail_store_inventory_cleaned.csv](dataset/retail_store_inventory_cleaned.csv) | Cleaned & feature-engineered output (`scripts/02_clean_transform.py`) | 2022-01-01 to 2024-01-01 | 73,100 | 42 | CSV |

## Tech Stack

| Category | Technology | Purpose |
|---|---|---|
| Programming & Scripting | Python | Automated data profiling, cleaning, feature engineering, and statistical validation |
| Data Processing | pandas, NumPy | Panel integrity checks, non-negative clipping, pricing/revenue/error feature derivation |
| Statistical Testing | SciPy | One-sample t-tests, Welch two-sample t-tests, one-way ANOVA, Pearson & Spearman correlations |
| BI Modeling & ETL | Power BI Desktop, Power Query M | Star-schema semantic modeling (`PBIP` / `TMDL`) and M-query ingestion pipeline |
| Semantic Metrics | DAX | Dynamic KPI measures (`WAPE`, forecast accuracy, bias, sell-through rate, net revenue) |
| Presentation & Reporting | Canva, Markdown | 15-slide executive presentation deck (`.pptx`) and 10-stage analytical documentation |

## Analytical Workflow

All ten analytical stages are completed and documented in sequence inside the `reports/` directory. Each stage below links directly to its full Markdown artifact.

| No. | Workflow | Status | Documentation |
|---:|---|---|---|
| 1 | Business Understanding | Mandatory (Completed) | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) |
| 2 | Data Understanding & Inspection | Mandatory (Completed) | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) |
| 3 | Data Profiling & Quality Assessment | Mandatory (Completed) | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) |
| 4 | Data Cleaning | Conditional (Performed) | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) |
| 5 | Data Transformation & Preparation | Conditional (Performed) | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) |
| 6 | Exploratory Data Analysis (EDA) | Mandatory (Completed) | [06. Exploratory Data Analysis.md](reports/06.%20Exploratory%20Data%20Analysis.md) |
| 7 | Statistical Analysis | Conditional (Performed) | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) |
| 8 | Data Visualization | Mandatory (Completed) | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) |
| 9 | Insight Generation & Interpretation | Mandatory (Completed) | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) |
| 10 | Reporting & Business Recommendation | Mandatory (Completed) | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) |

## Data Cleaning

Data profiling across all 73,100 rows and 15 raw columns confirmed `100%` completeness (`0` missing cells) and `100%` composite-key uniqueness across `(Date, Store ID, Product ID)`, while exposing `673` invalid negative `Demand Forecast` entries (`-9.99` to `-0.01`) occurring exclusively on low-sales days (`0`–`9` units sold). All cleaning rules are preserved identically in [02_clean_transform.py](scripts/02_clean_transform.py) and the Power Query M script in [dax_and_m_definitions.md](scripts/dax_and_m_definitions.md).

| Issue Identified | Affected Field | Row Count | Treatment Applied | Impact |
|---|---|---:|---|---|
| Negative demand forecasts (`-9.99` to `-0.01`) | `Demand Forecast` | 673 (0.921%) | Created `Is_Negative_Forecast` audit flag and `Demand_Forecast_Clean = MAX(0, Demand Forecast)` | Eliminated impossible negative demand while preserving raw values; MAE improved from `8.338` to `8.304` |
| Potential trailing/leading whitespace | Dimension text fields | 0 found (preventive) | Applied `Text.Trim` in Power Query M and `.str.strip()` in Python | Guaranteed clean 1-to-many star-schema dimension joins |
| Upper-tail `Units Sold` & `Demand Forecast` outliers | `Units Sold` (715 rows), `Demand Forecast` (732 rows) | 1,447 combined | Retained without removal or winsorization | Preserved valid peak-demand days where `Units Sold <= Inventory Level` (`<= 500`) |

1. Retain the raw source file [retail_store_inventory.csv](dataset/retail_store_inventory.csv) untouched for full auditability.
2. Enforce explicit schema types for dates, integer inventory/sales/order/discount fields, and decimal pricing/forecast fields.
3. Trim all categorical dimension strings (`Store ID`, `Product ID`, `Category`, `Region`, `Weather Condition`, `Seasonality`).
4. Flag negative forecast rows (`Is_Negative_Forecast = 1`) and clip `Demand_Forecast_Clean` at `0.00` without dropping any rows from the balanced 731-day panel.

## Data Transformation & Preparation

Cardinality profiling revealed that `Store ID` appears across all four `Region` values and `Product ID` appears across all five `Category` values, meaning neither region nor category is a static 1:1 store or product attribute. Consequently, both Python and Power BI separate those entities into independent dimensions and derive financial, forecast-error, and stock-efficiency metrics.

| Derived Field | Formula / Rule | Type | Analytical Purpose |
|---|---|---|---|
| `Effective_Price` | `Price * (1 - Discount / 100)` | Decimal | Net realized unit selling price after discount |
| `Revenue_Gross` / `Revenue_Net` | `Units Sold * Price` / `Units Sold * Effective_Price` | Decimal | Quantifies gross revenue and post-discount net revenue |
| `Discount_Impact` | `Revenue_Gross - Revenue_Net` | Decimal | Measures total gross revenue erosion from discounting |
| `Forecast_Error` | `Units Sold - Demand_Forecast_Clean` | Decimal | Signed error where negative values indicate over-forecasting |
| `Forecast_Abs_Error` / `Forecast_Sq_Error` | `ABS(Forecast_Error)` / `Forecast_Error ^ 2` | Decimal | Observation-level components for `MAE`, `WAPE`, and `RMSE` |
| `Sell_Through_Rate` | `Units Sold / Inventory Level` | Decimal | Daily stock absorption efficiency ratio |
| `Stock_Status` | `>= 0.80` Tight Stock; `< 0.30` Overstock; `0.30–0.80` Balanced | Text | Segments daily store-product records into operational stock regimes |
| `Price_Position` | Effective price delta vs `Competitor Pricing` (`±5%` band) | Text | Classifies competitive pricing posture (`Cheaper`, `Parity`, `More Expensive`) |

1. Derive calendar attributes (`Year`, `Quarter`, `Month`, `Year_Month`, `Is_Weekend`, `Is_Complete_Year`) to isolate complete calendar years (`2022`–`2023`) from partial `2024`.
2. Compute net pricing, revenue, and competitor price-gap metrics across all 73,100 daily records.
3. Calculate signed, absolute, and squared forecast errors alongside `Sell_Through_Rate` and `Stock_Status` classifications.
4. Structure the Power BI semantic model into a Star Schema centered on `Fact_Inventory_Daily` connected via single-direction `1:*` relationships to `Dim_Date`, `Dim_Store`, `Dim_Product`, `Dim_Category`, `Dim_Region`, and `Dim_Stock_Status`.

## Statistical Analysis

Formal parametric and non-parametric tests executed in [03_eda_and_analysis.py](scripts/03_eda_and_analysis.py) evaluate whether observed differences across bias, promotions, pricing, segments, and replenishment orders reflect genuine operational signals or random uniformity.

| Statistical Test | Variables Tested | Test Statistic | p-value | Conclusion |
|---|---|---|---|---|
| One-sample t-test | `Forecast_Error` vs `0` | `t = -158.7897` | `< 0.0001` | Highly significant systematic over-forecasting bias (`-5.064` units/obs) |
| Pearson correlation | `Demand_Forecast_Clean` vs `Units Sold` | `r = 0.9969` | `< 0.0001` | Very strong linear tracking despite constant positive forecast offset |
| Pearson correlation | `Inventory Level` vs `Units Sold` | `r = 0.5900` | `< 0.0001` | Moderate-strong positive association; available stock caps realized sales |
| Pearson correlation | `Inventory Level` vs `Units Ordered` | `r = 0.0011` | `0.7744` | No linear responsiveness; orders remain flat near `~110` units/day |
| One-way ANOVA | `Units Sold` across `Store ID` (`S001`–`S005`) | `F = 2.4061` | `0.0473` | Borderline store-level difference (`S003` highest at `138.35` vs `S001` `135.14`) |
| Welch t-test | `Units Sold` by `Holiday/Promotion` | `t = -0.1011` | `0.9195` | No significant sales lift during promotional/holiday flags |
| One-way ANOVA | `Units Sold` across `Discount` (`0%`–`20%`) | `F = 0.2358` | `0.9183` | No significant volume change across discount tiers |
| One-way ANOVA | `Units Sold` across `Category` / `Region` / `Season` / `Weather` | `F = 0.651–2.333` | `0.072–0.582` | Uniform sales distributions across segments (characteristic of synthetic benchmarks) |

```python
# Excerpt from scripts/03_eda_and_analysis.py
t_bias, p_bias = stats.ttest_1samp(df["Forecast_Error"], 0.0)
r_inv_sold, p_inv_sold = stats.pearsonr(df["Inventory Level"], df["Units Sold"])
r_inv_ord, p_inv_ord = stats.pearsonr(df["Inventory Level"], df["Units Ordered"])
t_promo, p_promo = stats.ttest_ind(promo_1, promo_0, equal_var=False)
f_disc, p_disc = stats.f_oneway(*[g["Units Sold"].values for _, g in df.groupby("Discount")])
```

## Data Dictionary

| Field | Data Type | Description |
|---|---|---|
| `Date` | Date | Daily observation date (`2022-01-01` to `2024-01-01`) |
| `Store ID` | String | Store identifier (`S001` through `S005`) |
| `Product ID` | String | Product SKU identifier (`P0001` through `P0020`) |
| `Category` | String | Product category (`Furniture`, `Groceries`, `Clothing`, `Toys`, `Electronics`) |
| `Region` | String | Operational region (`East`, `South`, `North`, `West`) |
| `Inventory Level` | Integer | On-hand inventory units recorded for the store-product-day (`50`–`500`) |
| `Units Sold` | Integer | Actual daily units sold (`0`–`499`, never exceeding `Inventory Level`) |
| `Units Ordered` | Integer | Daily replenishment order quantity (`20`–`200`, mean `110.00`) |
| `Demand Forecast` | Float | Raw demand forecast output (`-9.99` to `518.55`) |
| `Demand_Forecast_Clean` | Float | Clipped non-negative forecast (`MAX(0, Demand Forecast)`) |
| `Price` / `Effective_Price` | Float | Gross list unit price (`$10`–`$100`) and net price after `Discount` (`0%`–`20%`) |
| `Competitor Pricing` | Float | Reference competitor unit price (`$5.03`–`$104.94`) |
| `Holiday/Promotion` | Integer | Binary indicator (`1` = holiday or promotion active, `0` = standard day) |
| `Weather Condition` / `Seasonality` | String | Daily weather (`Sunny`, `Rainy`, `Snowy`, `Cloudy`) and season (`Spring`–`Winter`) |
| `Sell_Through_Rate` / `Stock_Status` | Float / String | `Units Sold / Inventory Level` ratio and stock regime (`Overstock`, `Balanced`, `Tight Stock`) |

## Data Pipeline & ETL

Raw daily retail records flow through dual synchronized validation and transformation tracks: a Python pipeline producing a 42-column analytical dataset plus JSON statistical summaries, and a Power Query M + TMDL Star Schema model feeding the Power BI dashboard.

```mermaid
flowchart LR
    A["Raw CSV<br/>retail_store_inventory.csv<br/>(73,100 x 15)"] --> B["Python Profiling<br/>01_profile_data.py"]
    A --> C["Python Cleaning & Features<br/>02_clean_transform.py"]
    A --> D["Power Query M<br/>Fact_Inventory_Daily"]
    C --> E["Cleaned CSV<br/>retail_store_inventory_cleaned.csv<br/>(73,100 x 42)"]
    E --> F["EDA & Hypothesis Tests<br/>03_eda_and_analysis.py"]
    F --> G["Statistical Summary<br/>analysis_summary.json"]
    D --> H["Power BI Star Schema<br/>Fact + 6 Dimensions + DAX _Measures"]
    H --> I["Power BI Dashboard & Export<br/>dashboard_power_bi_16x9.png"]
    G --> J["10-Stage Reports & Deck<br/>reports/ & presentation/"]
```

1. **Profile Raw Data:** [01_profile_data.py](scripts/01_profile_data.py) inspects schema types, null counts, composite keys, and domain anomalies (`673` negative forecasts).
2. **Clean & Engineer Features:** [02_clean_transform.py](scripts/02_clean_transform.py) outputs [retail_store_inventory_cleaned.csv](dataset/retail_store_inventory_cleaned.csv) with clipped forecasts, net pricing/revenue, error metrics, and stock regimes.
3. **Run Statistical Validation:** [03_eda_and_analysis.py](scripts/03_eda_and_analysis.py) computes segmented KPIs, correlations, t-tests, and ANOVA results into [analysis_summary.json](scripts/analysis_summary.json).
4. **Build Semantic Model & Dashboard:** [RetailInventoryForecast.pbip](dashboard/power_bi/RetailInventoryForecast.pbip) applies identical Power Query M logic, builds a 7-table Star Schema (`TMDL`), evaluates 17 DAX measures, and renders the single-page executive dashboard.

## Dashboard

The single-page dark-mode Power BI executive dashboard provides operations managers, demand planners, and merchandising analysts with unified visibility into sales volume, net revenue, forecast accuracy, systematic bias, sell-through efficiency, and overstock exposure across all 73,100 daily observations.

![Retail Inventory and Demand Forecast Power BI Dashboard](dashboard/exports/dashboard_power_bi_16x9.png)

The `1920 × 1080` (`16:9`) canvas places the title and four global dropdown slicers (`Year`, `Category`, `Region`, `Store ID`) along the top header, followed by six executive KPI cards summarizing volume, net revenue, forecast accuracy, bias, sell-through rate, and overstock share. The middle analytical band contrasts monthly actual sales versus cleaned demand forecasts, highlights the nearly sixfold `WAPE` disparity across stock status regimes, and exposes flat replenishment ordering (`~110` units/day) against wildly divergent sales rates; the bottom band pairs category volume rankings and a store-level multi-KPI scorecard with prioritized recommendations and methodology footnotes. *(Note: Store `S005` is cross-highlighted in the exported snapshot above; unfiltered aggregate metrics across all 73,100 rows are `9,975,582` units sold, `$494.97M` Net Revenue, `93.91%` Forecast Accuracy, `-5.06` Bias, `49.72%` Sell-Through Rate, and `30.27%` Overstock Share.)*

**Key Performance Indicators (KPIs):**
- **Total Units Sold (`Total Unit Terjual`)**: `9,975,582` units (`136.46` units/obs average across 73,100 records).
- **Net Revenue (`Net Revenue`)**: `$494,971,376.69` after `10.01%` average discount (`$550,228,884.91` Gross Revenue).
- **Forecast Accuracy (`Akurasi Forecast (%)`)**: `93.91%` computed dynamically as `1 - WAPE (%)` (`WAPE = 6.09%`, `MAE = 8.304`, `RMSE = 9.999`).
- **Forecast Bias (`Bias Forecast`)**: `-5.064` units/obs (`AVERAGE(Units Sold - Demand_Forecast_Clean)`), confirming systematic over-forecasting.
- **Sell-Through Rate (`Sell-Through Rate (%)`)**: `49.72%` aggregate ratio of `SUM(Units Sold) / SUM(Inventory Level)`.
- **Overstock Share (`Overstock Share (%)`)**: `30.27%` share of daily observations with `Sell-Through Rate < 30%`, contrasted against `20.00%` tight stock (`>= 80%`).

**Interactive Features & Slicers:**
- **Global Context Slicers:** Four top-right dropdown filters for `Dim_Date[Tahun]`, `Dim_Category[Category]`, `Dim_Region[Region]`, and `Dim_Store[Store ID]`.
- **Bi-Directional Cross-Filtering:** Clicking any store row in the scorecard, category bar, or stock-status column dynamically recalculates all six KPI cards and time-series trajectories.
- **Partial-Year Isolation:** Includes `Is_Complete_Year` logic and explicit visual annotations flagging `2024-01` as a single-day (`2024-01-01`) observation.

**Deliverable & Live Access:**
- **Power BI Project File:** [RetailInventoryForecast.pbip](dashboard/power_bi/RetailInventoryForecast.pbip)
- **M & DAX Reference:** [dax_and_m_definitions.md](scripts/dax_and_m_definitions.md)
- **Full-Resolution Export:** [dashboard_power_bi_16x9.png](dashboard/exports/dashboard_power_bi_16x9.png)

## Data Visualizations

The analytical narrative and quantitative findings are presented across 15 structured executive slides in `screenshots/` (`Slide 01` through `Slide 15`), progressing from business framing and data quality remediation to statistical testing and a 30-60-90 day operational roadmap:

### Slide 01 — Cover Slide: Retail Inventory and Demand Forecast Analysis

![Slide 01 — Cover Slide: Retail Inventory and Demand Forecast Analysis](screenshots/Slide%2001.webp)

This title slide establishes the scope and ownership of the Retail Inventory and Demand Forecast Analysis project for 2026. It frames the executive presentation authored by Yohanes Dimas Pratama in a consistent dark-mode visual system matching the Power BI dashboard.

### Slide 02 — Executive Summary

![Slide 02 — Executive Summary](screenshots/Slide%2002.webp)

The executive summary consolidates the primary operational and analytical KPIs across `73,100` store-product-day records (`5` stores, `20` products, `731` days), highlighting `9,975,582` units sold and `$494.97M` in net revenue. Alongside strong aggregate forecast accuracy (`93.91%`, `WAPE 6.09%`), the bottom metric cards immediately spotlight three structural inefficiencies: a `-5.06` unit over-forecasting bias (`p < 0.0001`), `30.27%` overstock incidence (`WAPE 20.12%`), and flat daily replenishment orders (`~110` units, `r = 0.0011` vs inventory).

### Slide 03 — Business Context & Problem Statement

![Slide 03 — Business Context & Problem Statement](screenshots/Slide%2003.webp)

This conceptual diagram illustrates the core retail inventory trade-off between overstock (which traps working capital on slow-moving goods) and tight stock (which risks stockouts and lost sales). It links this operational tension directly to two empirical issues discovered in the data: `673` invalid negative demand forecasts requiring non-negative correction and a static `Units Ordered` policy decoupled from real-time stock and demand signals.

### Slide 04 — Business Objectives & Analytical Questions

![Slide 04 — Business Objectives & Analytical Questions](screenshots/Slide%2004.webp)

This slide structures the analytical investigation around five focused business questions (`BQ1`–`BQ5`). They span forecast accuracy and bias (`BQ1`), sell-through performance across stock regimes (`BQ2`), replenishment responsiveness (`BQ3`), segment leadership across categories, regions, and stores (`BQ4`), and the empirical impact of discounting on sales volume (`BQ5`).

### Slide 05 — Dataset Overview & Scope

![Slide 05 — Dataset Overview & Scope](screenshots/Slide%2005.webp)

The dataset overview documents the exact dimensions of `retail_store_inventory.csv`: `73,100` rows and `15` variables forming a complete, balanced panel of `100` store-product pairs (`5 stores × 20 products`) observed over `731` consecutive calendar days from `2022-01-01` to `2024-01-01`. Highlighting this balanced panel structure clarifies why preserving row integrity during cleaning was prioritized over row deletion.

### Slide 06 — Data Quality & Preparation

![Slide 06 — Data Quality & Preparation](screenshots/Slide%2006.webp)

This pipeline diagram traces the four data-preparation stages applied identically in Python and Power Query M. Starting from `0` nulls and `0` duplicates, the pipeline clips `673` negative forecast rows to zero while preserving an `Is_Negative_Forecast` audit flag, then derives five core analytical metrics (`Effective_Price`, `Revenue_Net`, `Forecast_Error`, `Sell_Through_Rate`, and `Stock_Status`).

### Slide 07 — Analytical Methodology & Approach

![Slide 07 — Analytical Methodology & Approach](screenshots/Slide%2007.webp)

The methodology slide illustrates the Power BI Star Schema architecture built around the central `Fact_Inventory_Daily` table (`73,100` rows) and six independent dimension tables (`Dim_Date`, `Dim_Store`, `Dim_Product`, `Dim_Category`, `Dim_Region`, and `Dim_Stock_Status`). Separating `Dim_Store` from `Dim_Region` and `Dim_Product` from `Dim_Category` prevents many-to-many join ambiguity, while Python statistical tests (`t-test`, `one-way ANOVA`, and `Pearson correlation`) validate every observed pattern.

### Slide 08 — Overall Performance Overview

![Slide 08 — Overall Performance Overview](screenshots/Slide%2008.webp)

This 3×3 KPI scorecard presents baseline aggregate performance across the full evaluation period: `9.98M` units sold, `$494.97M` net revenue against `$550.23M` gross revenue, `93.91%` forecast accuracy, `-5.06` unit bias, `49.72%` sell-through rate, `30.27%` overstock share, `20.00%` tight-stock share, and `-0.42%` year-over-year unit volume change between `2022` and `2023`. These figures confirm stable multi-year demand with substantial headroom in inventory allocation rather than top-line demand volatility.

### Slide 09 — Forecast Accuracy & Systematic Bias

![Slide 09 — Forecast Accuracy & Systematic Bias](screenshots/Slide%2009.webp)

This slide contrasts `WAPE` across opposing inventory regimes, showing that while tight-stock days (`>= 80%` sell-through) achieve `3.37%` `WAPE`, overstock days (`< 30%` sell-through) suffer a nearly sixfold jump to `20.12%` `WAPE`. Coupled with a statistically significant `-5.064` unit mean bias (`t = -158.79, p < 0.0001`), the forecasting model accumulates `+370,168` surplus projected units above actual demand, inflating replenishment expectations on slow-moving items.

### Slide 10 — Replenishment Responsiveness & Stock Correlation

![Slide 10 — Replenishment Responsiveness & Stock Correlation](screenshots/Slide%2010.webp)

The left scatter plot illustrates the positive correlation (`r = 0.5900`) between available `Inventory Level` and realized `Units Sold`, showing how stock availability bounds sales volume. In stark contrast, the right bar chart reveals that `Units Ordered` remains flat at `~110` units/day across all stock regimes (`r = 0.0011` vs inventory), resulting in over-ordering at `2.67×` actual sales during overstock days and under-ordering at `0.45×` actual sales during tight-stock days.

### Slide 11 — Segment Leadership & Pricing Driver Tests

![Slide 11 — Segment Leadership & Pricing Driver Tests](screenshots/Slide%2011.webp)

This segmentation summary identifies `Furniture` (`2.03M` units), `East` region (`2.51M` units), and `Store S003` (`2.02M` units) as nominal volume leaders, though store-level differences are modest (`ANOVA p = 0.047`). Below, inferential tests show no statistically significant sales effect from `Discount` (`p = 0.918`), `Holiday/Promotion` (`p = 0.919`), `Seasonality` (`p = 0.161`), or `Weather Condition` (`p = 0.072`), indicating uniform synthetic data generation and warning against extrapolating zero price elasticity to live store pricing.

### Slide 12 — Business Insights & Financial Implications

![Slide 12 — Business Insights & Financial Implications](screenshots/Slide%2012.webp)

This impact summary translates statistical findings into three primary business risks: trapped working capital across `30.27%` of daily observations in overstock, lost-sales exposure across `20.00%` of observations operating in tight stock (`90.06%` sell-through), and `$55.26M` in gross-to-net revenue erosion (`$550.23M` gross vs `$494.97M` net) from across-the-board discounting that showed no measurable volume lift in historical records.

### Slide 13 — Business Recommendations & Action Plan

![Slide 13 — Business Recommendations & Action Plan](screenshots/Slide%2013.webp)

Four prioritized action tracks convert analytical findings into operational interventions: `P1` forecast bias calibration (`-5.0` unit offset with a non-negative floor), `P2` dynamic reorder formulas driven by `Sell-Through Rate` and projected stock instead of static `~110`-unit orders, `P3` controlled A/B testing of discount elasticity per segment, and `P4` master-data and full-calendar governance (`COGS`, lead time, and 1:1 store-region hierarchies).

### Slide 14 — Conclusion & 30-60-90 Day Roadmap

![Slide 14 — Conclusion & 30-60-90 Day Roadmap](screenshots/Slide%2014.webp)

The conclusion synthesizes the core takeaway—aggregate forecast tracking is strong (`r = 0.9969`), so the highest operational upside lies in bias calibration and dynamic replenishment—within a phased 30-60-90 day rollout. Days `1–30` focus on rolling backtesting of the bias correction and negative-forecast audit, days `31–60` pilot dynamic reorder rules on selected stores and SKUs, and days `61–90` institutionalize automated KPI monitoring across `WAPE`, bias, sell-through rate, and stock status.

### Slide 15 — Appendix: KPI Formulas, Statistical Validation & Data Limitations

![Slide 15 — Appendix: KPI Formulas, Statistical Validation & Data Limitations](screenshots/Slide%2015.webp)

The appendix documents exact analytical definitions (`WAPE`, `Bias`, `Sell-Through Rate`, `Revenue_Net`), key inferential test outputs (`Bias t = -158.79`, `Store ANOVA p = 0.047`, `Inventory vs Sales r = 0.5900`, `Order vs Inventory r = 0.0011`), and critical interpretation boundaries—specifically the absence of `COGS` and supplier lead times, single-day coverage in `2024`, observational correlation vs causality, and synthetic uniformity in promotional variables.

## Key Findings & Insights

- **Systematic Over-Forecasting Bias:** Although aggregate forecast accuracy is `93.91%` (`WAPE = 6.09%`, `r = 0.9969`), a one-sample t-test confirms a statistically significant negative mean error (`Bias = -5.064` units/obs, `t = -158.79, p < 0.0001`), accumulating `+370,168` surplus forecast units over `9,975,582` actual units sold.
- **Severe Accuracy Disparity Across Stock Regimes:** Absolute error remains nearly constant (`MAE ~8.3` units), causing `WAPE` to drop to `3.37%` on high-volume `Tight Stock (>=80%)` days (`245.80` avg sold) but surge nearly 6× to `20.12%` on `Overstock (<30%)` days (`41.11` avg sold).
- **Non-Responsive Replenishment Policy:** `Units Ordered` averages `~110` units/day across every stock regime (`109.82` in overstock vs `110.02` in tight stock; `r = 0.0011` vs inventory), creating `2.67×` over-ordering when stock is stagnant and `0.45×` under-ordering when stock is nearly depleted.
- **Uncompensated Revenue Erosion from Flat Discounting:** Discounts averaging `10.01%` reduced gross revenue by `$55.26M` (`$550.23M` to `$494.97M`) without statistically detectable volume lift (`Discount ANOVA p = 0.9183`, `Promotion t-test p = 0.9195`), likely reflecting synthetic uniform data generation.

| Finding | Evidence / Metric | Interpretation |
|---|---|---|
| Systematic forecast bias | `Bias = -5.064`, `t = -158.79`, `p < 0.0001`, `+370,168` surplus units | Forecasting model consistently overshoots actual demand by ~5 units/day |
| Negative forecast anomaly | `673` rows (`0.921%`) from `-9.99` to `-0.01` (`Units Sold` 0–9) | Noise around low-demand days pushed raw predictions below zero |
| Overstock WAPE inflation | `Overstock WAPE = 20.12%` vs `Tight Stock WAPE = 3.37%` | Constant ~8.3-unit absolute error magnifies relative percentage error at low volumes |
| Static replenishment | `r(Inventory, Ordered) = 0.0011` (`p = 0.774`), order `~110` units/day | Ordering rules ignore on-hand inventory and sell-through velocity |
| Stock-constrained sales | `r(Inventory, Sold) = 0.5900` (`p < 0.0001`), `Units Sold <= Inventory` 100% | Higher stock availability supports higher realized sales volume |
| Stable multi-year demand | `2022` (`4.99M` units) vs `2023` (`4.97M` units, `-0.42%` YoY) | Overall demand baseline is flat; efficiency gains come from inventory allocation |

## Reporting & Business Recommendations

Aggregate demand tracking is already highly correlated with actual sales (`r = 0.9969`), meaning operational performance gains depend on calibrating systematic forecast bias, replacing static order quantities with stock-aware replenishment, and validating pricing decisions in live environments before scaling discounts. Because the dataset lacks `COGS` and supplier lead times and exhibits synthetic uniformity across pricing/promotional attributes, all policy parameters should be backtested on production data prior to deployment.

1. **Calibrate Forecast Bias & Enforce a Non-Negative Floor (`Priority: HIGH`):** Apply a bias correction (`~5.0` units offset or rolling quantile calibration) alongside a hard `MAX(0, Forecast)` floor before forecasts enter purchasing workflows, eliminating the `+370,168` surplus projection and reducing `Overstock` `WAPE`.
2. **Replace Static Orders with Dynamic Reorder Rules (`Priority: HIGH`):** Retire the flat `~110`-unit ordering pattern in favor of `MAX(0, Target_Stock - Projected_Inventory + Safety_Stock)` weighted by `Sell-Through Rate`, shifting order capacity away from `30.27%` overstock observations toward `20.00%` tight-stock SKUs.
3. **Run Controlled A/B Discounting Experiments (`Priority: MEDIUM`):** Audit promotional and discount elasticity (`0%`–`20%`) on live store transactions before applying blanket discounts, ensuring `$55.26M` in gross-to-net price concessions generates incremental margin rather than uncompensated erosion.
4. **Enforce Master-Data & Full-Calendar Governance (`Priority: STRATEGIC`):** Standardize `Store ID`–`Region` and `Product ID`–`Category` master tables as clean `1:1` hierarchies, capture `COGS` and supplier lead times, and ingest complete calendar years before automated reporting.

## Analysis Presentation

An executive 15-slide presentation deck summarizing the business context, data cleaning, Star Schema architecture, statistical findings, and 30-60-90 day action plan is available in `presentation/`. All 15 rendered slide previews are also embedded in the `Data Visualizations` section above (`Slide 01`–`Slide 15`).

- **Included Presentation Deck (PPTX):** [Retail Inventory and Demand Forecast Analysis.pptx](presentation/Retail%20Inventory%20and%20Demand%20Forecast%20Analysis.pptx) — Complete 15-slide editable PowerPoint deliverable covering Executive Summary, BQ1–BQ5 analysis, Star Schema methodology, statistical validation, business implications, and implementation roadmap.
- **PDF Deliverable Status:** A standalone `.pdf` export is not yet stored in `presentation/`; export to PDF directly from the `.pptx` file when distributing static read-only copies.

## Reproducibility & Execution

All profiling, data cleaning, feature engineering, and statistical hypothesis tests can be reproduced locally from the raw CSV dataset using Python (`pandas`, `numpy`, `scipy`), while the interactive BI dashboard can be opened and refreshed in Microsoft Power BI Desktop.

1. **Clone the repository and navigate to the project root:**
   ```bash
   git clone https://github.com/weztcy/Retail-Inventory-and-Demand-Forecast-Analysis.git
   cd "Retail Inventory and Demand Forecast Analysis"
   ```
2. **Install Python dependencies:**
   ```bash
   pip install pandas numpy scipy
   ```
3. **Run data profiling, cleaning/transformation, and statistical analysis scripts in order:**
   ```bash
   python scripts/01_profile_data.py
   python scripts/02_clean_transform.py
   python scripts/03_eda_and_analysis.py
   ```
4. **Verify generated outputs:** Confirm that `dataset/retail_store_inventory_cleaned.csv` (`73,100 × 42`) and `scripts/analysis_summary.json` are regenerated cleanly without errors.
5. **Open the Power BI Project:** Launch [RetailInventoryForecast.pbip](dashboard/power_bi/RetailInventoryForecast.pbip) in Microsoft Power BI Desktop, update the CSV file path in Power Query M (`Fact_Inventory_Daily`) if moving across machines, and click **Refresh** to reload all 73,100 rows and DAX measures.

## Contributing

Contributions, analytical reviews, and dashboard enhancements are welcome through standard GitHub pull request workflows:

1. Fork the repository.
2. Create a feature branch for your change (`git checkout -b feature/your-enhancement`).
3. Make your changes to scripts, Power BI TMDL/PBIR definitions, or documentation.
4. Validate Python outputs (`scripts/01_profile_data.py` through `scripts/03_eda_and_analysis.py`) and DAX measure consistency.
5. Commit and push your branch to your fork.
6. Open a pull request with a clear explanation of the analytical or technical improvement.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
