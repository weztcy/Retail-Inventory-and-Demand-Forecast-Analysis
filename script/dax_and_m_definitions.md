# Power Query M & DAX Definitions — Retail Inventory and Demand Forecast Analysis

Dokumen ini menyimpan logika transformasi Power Query M, struktur Star Schema, dan seluruh definisi ukuran DAX untuk reproduksibilitas model semantik Power BI pada `dashboard/power_bi/Retail_Inventory_and_Demand_Forecast_Analysis.SemanticModel/`.

## 1. Power Query M — `Fact_Inventory_Daily`

```powerquery
let
    Source = Csv.Document(File.Contents("dataset/retail_store_inventory.csv"), [Delimiter=",", Columns=15, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    RenamedPromo = Table.RenameColumns(PromotedHeaders, {{"Holiday/Promotion", "Holiday_Promotion"}}),
    ChangedTypes = Table.TransformColumnTypes(RenamedPromo, {{"Date", type date}, {"Store ID", type text}, {"Product ID", type text}, {"Category", type text}, {"Region", type text}, {"Inventory Level", Int64.Type}, {"Units Sold", Int64.Type}, {"Units Ordered", Int64.Type}, {"Demand Forecast", type number}, {"Price", type number}, {"Discount", Int64.Type}, {"Weather Condition", type text}, {"Holiday_Promotion", Int64.Type}, {"Competitor Pricing", type number}, {"Seasonality", type text}}, "en-US"),
    Trimmed = Table.TransformColumns(ChangedTypes, {{"Store ID", Text.Trim, type text}, {"Product ID", Text.Trim, type text}, {"Category", Text.Trim, type text}, {"Region", Text.Trim, type text}, {"Weather Condition", Text.Trim, type text}, {"Seasonality", Text.Trim, type text}}),
    AddNegFlag = Table.AddColumn(Trimmed, "Is_Negative_Forecast", each if [Demand Forecast] < 0 then 1 else 0, Int64.Type),
    AddCleanFc = Table.AddColumn(AddNegFlag, "Demand_Forecast_Clean", each if [Demand Forecast] < 0 then 0 else Number.Round([Demand Forecast], 2), type number),
    AddEffPrice = Table.AddColumn(AddCleanFc, "Effective_Price", each Number.Round([Price] * (1 - [Discount] / 100), 4), type number),
    AddRevGross = Table.AddColumn(AddEffPrice, "Revenue_Gross", each Number.Round([Units Sold] * [Price], 2), type number),
    AddRevNet = Table.AddColumn(AddRevGross, "Revenue_Net", each Number.Round([Units Sold] * [Effective_Price], 2), type number),
    AddFcErr = Table.AddColumn(AddRevNet, "Forecast_Error", each Number.Round([Units Sold] - [Demand_Forecast_Clean], 4), type number),
    AddFcAbs = Table.AddColumn(AddFcErr, "Forecast_Abs_Error", each Number.Round(Number.Abs([Forecast_Error]), 4), type number),
    AddFcSq = Table.AddColumn(AddFcAbs, "Forecast_Sq_Error", each Number.Round([Forecast_Error] * [Forecast_Error], 4), type number),
    AddSTR = Table.AddColumn(AddFcSq, "Sell_Through_Rate", each if [Inventory Level] > 0 then Number.Round([Units Sold] / [Inventory Level], 4) else 0, type number),
    AddStatus = Table.AddColumn(AddSTR, "Stock_Status", each if [Sell_Through_Rate] >= 0.8 then "Stok Ketat (>=80%)" else if [Sell_Through_Rate] < 0.3 then "Overstock (<30%)" else "Seimbang (30-80%)", type text)
in
    AddStatus
```

## 2. DAX Measures (`_Measures`)

```dax
Total Unit Terjual = SUM(Fact_Inventory_Daily[Units Sold])
Rata-rata Unit Terjual = AVERAGE(Fact_Inventory_Daily[Units Sold])
Total Demand Forecast = SUM(Fact_Inventory_Daily[Demand_Forecast_Clean])
Total Unit Dipesan = SUM(Fact_Inventory_Daily[Units Ordered])
Rata-rata Unit Dipesan = AVERAGE(Fact_Inventory_Daily[Units Ordered])
Rata-rata Stok Harian = AVERAGE(Fact_Inventory_Daily[Inventory Level])
Total Inventory = SUM(Fact_Inventory_Daily[Inventory Level])
Net Revenue = SUM(Fact_Inventory_Daily[Revenue_Net])
Net Revenue Penuh = SUM(Fact_Inventory_Daily[Revenue_Net])
MAE Forecast = AVERAGE(Fact_Inventory_Daily[Forecast_Abs_Error])
RMSE Forecast = SQRT(AVERAGE(Fact_Inventory_Daily[Forecast_Sq_Error]))
Bias Forecast = AVERAGE(Fact_Inventory_Daily[Forecast_Error])
WAPE (%) = DIVIDE(SUM(Fact_Inventory_Daily[Forecast_Abs_Error]), [Total Unit Terjual], 0)
Akurasi Forecast (%) = 1 - [WAPE (%)]
Sell-Through Rate (%) = DIVIDE([Total Unit Terjual], [Total Inventory], 0)
Overstock Share (%) = DIVIDE(CALCULATE(COUNTROWS(Fact_Inventory_Daily), Fact_Inventory_Daily[Stock_Status] = "Overstock (<30%)"), COUNTROWS(Fact_Inventory_Daily), 0)
Stok Ketat Share (%) = DIVIDE(CALCULATE(COUNTROWS(Fact_Inventory_Daily), Fact_Inventory_Daily[Stock_Status] = "Stok Ketat (>=80%)"), COUNTROWS(Fact_Inventory_Daily), 0)
```
