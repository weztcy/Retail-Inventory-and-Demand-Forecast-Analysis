# Portfolio Project Data — Retail Inventory and Demand Forecast Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/retail_inventory_and_demand/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "retail-inventory-and-demand-forecast-analysis",
  "code": "PRO-90 // DA-18",
  "title": "Retail Inventory and Demand Forecast Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Retail-Inventory-and-Demand-Forecast-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/retail_inventory_and_demand/banner.webp",
  "summary": "Multi-store retail inventory and demand forecast audit across 73,100 daily records using Python hypothesis testing and a Power BI dashboard.",
  "projectDescription": "End-to-end retail inventory and demand forecast evaluation across 73,100 daily records from 2022 to 2024. Combines Python profiling, non-negative forecast clipping, and statistical testing with a Power BI star-schema dashboard to uncover over-forecast bias and static ordering.",
  "architectureSummary": "Raw CSV -> Python Profiling & Feature Engineering + Power Query M -> Power BI Star Schema & DAX -> Interactive Dashboard & Presentation",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "Power BI",
    "Power Query M",
    "DAX",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid BI & Statistical Analytics",
    "targetPlatform": "Power BI & Python Analytics",
    "primaryDomain": "Retail Inventory & Demand Ops",
    "architecturePipeline": "CSV -> Python & M -> Star Schema",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Power BI Dashboard & Statistical Audit",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Multi-Store Retail Operations",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Multi-store retail operations depend on balancing inventory availability, demand forecast accuracy, and replenishment timing. Overstock traps working capital on slow-moving SKUs, while tight stock risks lost sales. Auditing 73,100 daily records exposes systematic forecast bias, negative forecast anomalies, and non-responsive ordering.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Performance Trend & YoY Stability",
      "description": "Evaluate daily and monthly unit sales, net revenue, inventory levels, and cleaned demand forecasts across complete calendar years 2022 and 2023 while isolating partial 2024 coverage.",
      "targetMetric": "YoY Volume & Net Revenue"
    },
    {
      "title": "Forecast Accuracy & Systematic Bias Audit",
      "description": "Quantify aggregate and stock-regime forecast errors (WAPE, MAE, RMSE), clip invalid negative forecasts, and test whether forecast error exhibits statistically significant directional bias.",
      "targetMetric": "WAPE (%) & Mean Bias"
    },
    {
      "title": "Replenishment Responsiveness Evaluation",
      "description": "Assess sell-through efficiency across overstock, balanced, and tight-stock regimes and test whether Units Ordered responds dynamically to Inventory Level and realized sales.",
      "targetMetric": "Sell-Through Rate & Order Correlation"
    },
    {
      "title": "Cross-Segment Performance Comparison",
      "description": "Compare sales volume, revenue, and forecast error across product categories, operational regions, individual stores (S001–S005), and SKU identifiers (P0001–P0020).",
      "targetMetric": "Segment Volume & ANOVA p-value"
    },
    {
      "title": "Pricing, Promotion & External Driver Testing",
      "description": "Test whether discounts, holiday/promotion flags, effective price, competitor pricing, weather, or seasonality drive measurable shifts in daily unit sales.",
      "targetMetric": "Hypothesis Test p-values & Pearson r"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "Retail Store Inventory Dataset (retail_store_inventory.csv)",
    "dataPeriod": "Jan 1, 2022 – Jan 1, 2024",
    "recordsCount": "73,100 Records",
    "variablesCount": "15 Raw / 42 Cleaned Variables",
    "description": "Balanced daily panel covering 5 retail stores (S001–S005) and 20 products (P0001–P0020) across 731 consecutive calendar days, capturing inventory levels, units sold, units ordered, demand forecasts, list prices, discounts, competitor pricing, weather, seasonality, and promotional indicators."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Completeness & Composite Key Audit",
      "description": "Verified zero missing values across all 1,096,500 cells, zero whitespace anomalies, and zero duplicates on the composite grain (Date, Store ID, Product ID) across 731 consecutive days.",
      "badge": "Quality Audit"
    },
    {
      "step": "02",
      "title": "Non-Negative Forecast Clipping",
      "description": "Identified 673 negative Demand Forecast values (-9.99 to -0.01) on low-volume days (0–9 units sold), flagged them via Is_Negative_Forecast, and clipped Demand_Forecast_Clean at 0.00.",
      "badge": "Domain Cleaning"
    },
    {
      "step": "03",
      "title": "Pricing & Revenue Derivation",
      "description": "Derived Effective_Price, Revenue_Gross, Revenue_Net, Discount_Impact, and competitive price-positioning bands (Price_Position) within a ±5% competitor parity threshold.",
      "badge": "Financial Features"
    },
    {
      "step": "04",
      "title": "Error & Stock-Regime Engineering",
      "description": "Computed Forecast_Error, Forecast_Abs_Error, Forecast_Sq_Error, Sell_Through_Rate, and three operational Stock_Status tiers (Overstock <30%, Balanced 30–80%, Tight Stock >=80%).",
      "badge": "KPI Engineering"
    },
    {
      "step": "05",
      "title": "Star Schema Dimensional Separation",
      "description": "Modeled Fact_Inventory_Daily linked via single-direction 1:* relationships to six independent dimensions (Dim_Date, Dim_Store, Dim_Product, Dim_Category, Dim_Region, Dim_Stock_Status).",
      "badge": "Star Schema"
    }
  ],
  "analyticalMethodology": {
    "summary": "The investigation pairs a Power BI star-schema semantic model with Python inferential statistics. Univariate profiling, correlation matrices, one-sample and Welch t-tests, and one-way ANOVA validate whether forecast bias, replenishment orders, and pricing effects are statistically real.",
    "methods": [
      {
        "name": "Forecast Accuracy & Bias Testing",
        "description": "Evaluated WAPE, MAE, RMSE, and signed mean bias globally and by stock regime, validating systematic over-forecasting via a one-sample t-test against zero error.",
        "badge": "Statistical Testing"
      },
      {
        "name": "Stock-Regime & Replenishment Profiling",
        "description": "Segmented daily records by Sell-Through Rate thresholds (<30%, 30–80%, >=80%) and tested linear responsiveness between Inventory Level, Units Sold, and Units Ordered using Pearson and Spearman correlations.",
        "badge": "Inventory Diagnostics"
      },
      {
        "name": "Segment & Driver ANOVA / t-Tests",
        "description": "Executed one-way ANOVA across categories, regions, stores, discount tiers, seasons, and weather alongside Welch t-tests for promotions and weekends to isolate true demand drivers.",
        "badge": "Hypothesis Testing"
      },
      {
        "name": "Power BI Star Schema & DAX Modeling",
        "description": "Implemented 17 synchronized DAX measures over a decoupled 6-dimension Star Schema in PBIP/TMDL format, verified via live ADOMD queries matching Python outputs to within 0.00008%.",
        "badge": "Semantic Modeling"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "Ten-stage end-to-end analytics pipeline progressing from business framing and raw data profiling through Python cleaning, statistical validation, Power BI dashboard authoring, and executive presentation.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Business Understanding",
        "title": "Define KPIs & Five Business Questions",
        "description": "Established scope across 73,100 records, KPI formulas (WAPE, Bias, Sell-Through, Net Revenue), partial-2024 constraints, and five core analytical questions."
      },
      {
        "stepNumber": "02",
        "phase": "Data Understanding",
        "title": "Inspect Panel Grain & Cardinality",
        "description": "Confirmed balanced 5x20x731 daily panel granularity and discovered non-1:1 cardinality between Store-Region and Product-Category attributes."
      },
      {
        "stepNumber": "03",
        "phase": "Data Profiling",
        "title": "Audit Completeness & Domain Anomalies",
        "description": "Executed 01_profile_data.py to verify 100% completeness/uniqueness, inspect IQR upper-tail outliers, and isolate 673 negative forecast records."
      },
      {
        "stepNumber": "04",
        "phase": "Data Cleaning",
        "title": "Clip Negative Forecasts & Trim Strings",
        "description": "Applied non-negative clipping (Demand_Forecast_Clean >= 0) with audit flags while retaining all 73,100 panel rows and valid high-demand outliers."
      },
      {
        "stepNumber": "05",
        "phase": "Data Transformation",
        "title": "Engineer 27 Features & Star Schema",
        "description": "Generated 42-column cleaned CSV and synchronized Power Query M transformations feeding Fact_Inventory_Daily and six independent dimensions."
      },
      {
        "stepNumber": "06",
        "phase": "Exploratory Analysis",
        "title": "Uncover Trends, Correlations & Regimes",
        "description": "Analyzed 2022–2023 YoY stability (-0.42%), strong forecast-sales tracking (r = 0.9969), and flat replenishment patterns (~110 units/day)."
      },
      {
        "stepNumber": "07",
        "phase": "Statistical Analysis",
        "title": "Execute t-Tests, ANOVA & Correlation Tests",
        "description": "Validated systematic bias (t = -158.79, p < 0.0001), stock-sales coupling (r = 0.5900), and statistical uniformity across discount and promo flags."
      },
      {
        "stepNumber": "08",
        "phase": "Data Visualization",
        "title": "Build Dark-Mode Power BI Dashboard",
        "description": "Designed an 18-visual, 1920x1080 single-page Power BI report with 4 global slicers, 6 KPI cards, comparative charts, and live DAX verification."
      },
      {
        "stepNumber": "09",
        "phase": "Insight Generation",
        "title": "Synthesize Risks & Prioritized Actions",
        "description": "Quantified working-capital risk (30.27% overstock), stockout risk (20.00% tight stock), and $55.26M discount erosion into P1–P4 action plans."
      },
      {
        "stepNumber": "10",
        "phase": "Executive Reporting",
        "title": "Deliver 15-Slide Presentation Deck",
        "description": "Compiled evidence-based findings, statistical tables, and a 30-60-90 day implementation roadmap into an executive PowerPoint deck."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover Slide: Retail Inventory and Demand Forecast Analysis",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary & Core Operational Signals",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Inventory Trade-Off Problem",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Five Analytical Questions",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Balanced Panel Scope",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality Remediation & Feature Engineering",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Star Schema Architecture & Statistical Validation",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Multi-Year Performance KPI Overview",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Forecast Accuracy vs Systematic Over-Forecast Bias",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Replenishment Non-Responsiveness & Stock Coupling",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Segment Leaders & Pricing Hypothesis Test Results",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Financial Risk Implications",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Prioritized Business Recommendations & Action Plan",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & 30-60-90 Day Implementation Roadmap",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix: KPI Formulas, Statistics & Data Limits",
      "imageUrl": "/images/projects/retail_inventory_and_demand/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "93.91%",
      "metricLabel": "Aggregate Forecast Accuracy",
      "title": "Strong Linear Tracking Masked by Systematic Bias",
      "description": "Aggregate WAPE is 6.09% (MAE 8.304, RMSE 9.999, r = 0.9969), yet a one-sample t-test confirms a systematic -5.064 unit over-forecast bias (t = -158.79, p < 0.0001) adding +370,168 surplus forecast units.",
      "impactTag": "Forecast Calibration"
    },
    {
      "metricValue": "20.12%",
      "metricLabel": "Overstock Segment WAPE",
      "title": "Sixfold Relative Error Surge on Slow-Moving Days",
      "description": "Because absolute error stays flat (~8.3 units), WAPE jumps from 3.37% on tight-stock days (245.80 avg units sold) to 20.12% on overstock days (41.11 avg units sold), where all 673 negative forecasts originate.",
      "impactTag": "Error Disparity"
    },
    {
      "metricValue": "0.0011",
      "metricLabel": "Order vs Inventory Correlation",
      "title": "Static Replenishment Ignores Stock Position",
      "description": "Units Ordered averages ~110 units/day across every stock status (p = 0.774), resulting in 2.67x actual sales ordered on overstock days (30.27% of observations) and just 0.45x on tight-stock days (20.00%).",
      "impactTag": "Supply Chain Risk"
    },
    {
      "metricValue": "0.5900",
      "metricLabel": "Inventory vs Sales Correlation",
      "title": "Stock Availability Constrains Realized Sales",
      "description": "Inventory Level correlates positively with Units Sold (p < 0.0001), with 100% of sales bounded by on-hand stock, underscoring the revenue cost of under-ordering on high-velocity SKU-store pairs.",
      "impactTag": "Availability Cap"
    },
    {
      "metricValue": "$55.26M",
      "metricLabel": "Gross-to-Net Discount Gap",
      "title": "Flat Discounting Erodes Gross Revenue Without Lift",
      "description": "Average 10.01% discounts lowered gross revenue from $550.23M to $494.97M net, while ANOVA across discount tiers (p = 0.918) and promotion Welch t-tests (p = 0.919) showed no volume gain in historical data.",
      "impactTag": "Pricing Efficiency"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Calibrate Forecast Bias & Enforce Non-Negative Floor",
        "action": "Apply a rolling -5.0 unit bias calibration and a hard MAX(0, Forecast) rule before replenishment planning to eliminate negative projections and reduce surplus inventory expectations.",
        "priority": "HIGH"
      },
      {
        "title": "Replace Static ~110-Unit Orders with Dynamic Reordering",
        "action": "Adopt stock-aware reorder quantities (MAX(0, Target_Stock - Projected_Inventory + Safety_Stock)) prioritized by Sell-Through Rate to curb 30.27% overstock while protecting 20.00% tight-stock SKUs.",
        "priority": "HIGH"
      },
      {
        "title": "Validate Discount Elasticity via Controlled A/B Tests",
        "action": "Audit 0%–20% discount effectiveness on live store transactions before scaling blanket promotions, safeguarding net revenue against uncompensated margin erosion.",
        "priority": "MEDIUM"
      },
      {
        "title": "Standardize Master Data & Capture Cost/Lead-Time Fields",
        "action": "Enforce strict 1:1 store-region and product-category master tables alongside COGS, holding costs, and supplier lead times on full-calendar pipelines.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "Aggregate demand forecasting tracks sales closely (93.91% accuracy, r = 0.9969), so the largest operational gains lie in correcting the -5.06 unit over-forecast bias and replacing flat ~110-unit replenishment with sell-through-driven ordering, backtested against live store cost and lead-time data."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "retail_store_inventory.csv",
      "format": "CSV"
    },
    {
      "name": "retail_store_inventory_cleaned.csv",
      "format": "CSV"
    },
    {
      "name": "01_profile_data.py",
      "format": "PY"
    },
    {
      "name": "02_clean_transform.py",
      "format": "PY"
    },
    {
      "name": "03_eda_and_analysis.py",
      "format": "PY"
    },
    {
      "name": "analysis_summary.json",
      "format": "JSON"
    },
    {
      "name": "dax_and_m_definitions.md",
      "format": "MD"
    },
    {
      "name": "RetailInventoryForecast.pbip",
      "format": "PBIP"
    },
    {
      "name": "dashboard_power_bi_16x9.png",
      "format": "PNG"
    },
    {
      "name": "Retail Inventory and Demand Forecast Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "01–10 Analytical Workflow Reports (reports/)",
      "format": "MD"
    }
  ]
}
```
