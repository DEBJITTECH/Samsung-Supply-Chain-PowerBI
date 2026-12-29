# Samsung supply chain and logistics | Power BI case study

[Download the Power BI demo](https://github.com/DEBJITTECH/Samsung-Supply-Chain-PowerBI/raw/refs/heads/main/Circuit_Demo.pbix) · [Explore the 47 DAX measures](Measures.dax) · [Inspect the synthetic data](demo_data/)

Circuit is a fictional electronics business. This independent portfolio project follows products from procurement to delivery and sales across 2024 and 2025. All figures are simulated. They do not represent Samsung's performance.

## Samsung Bold dashboard previews

These six Power BI captures use the Samsung Bold layout with original illustrations and synthetic 2024–2025 data. They show the public demo, so you can reproduce the figures without the tutorial files. Select a page to open its full-size image.

[Executive](docs/synthetic/executive.png) · [Supplier](docs/synthetic/supplier.png) · [Production](docs/synthetic/production.png) · [Inventory](docs/synthetic/inventory.png) · [Shipment](docs/synthetic/shipment.png) · [Sales](docs/synthetic/sales.png)

![Executive overview showing 45.10M in revenue, 12.61M in profit and 3,189 units in stock](docs/synthetic/executive.png)

<details>
<summary>View Supplier, Production, Inventory, Shipment and Sales</summary>

### Supplier

![Supplier costs, monthly purchase trends and lead times for 1,462 orders](docs/synthetic/supplier.png)

### Production

![Production yield, monthly defect rates and output by facility](docs/synthetic/production.png)

### Inventory

![Inventory levels, reorder points and stock exceptions by product](docs/synthetic/inventory.png)

### Shipment

![Delivery status, carrier performance and costs for 2,924 shipments](docs/synthetic/shipment.png)

### Sales

![Customer margins, monthly revenue and product profit](docs/synthetic/sales.png)

</details>

## Walk through the seven dashboard pages

Open the [Power BI demo](Circuit_Demo.pbix) and clear any selections. The examples use the full 2024–2025 demo period. Start with **Executive** to see the business totals, then use the other tabs to investigate a specific question.

| Page | What to do | What the demo shows |
| --- | --- | --- |
| **Home** | Use the bottom tabs to move between pages. In Desktop edit mode, Ctrl+click a navigation button. | The six analysis pages cover purchasing, production, stock, delivery and sales, with an executive summary. |
| **Executive** | Read **Total Revenue**, **Total Profit** and **Profit Margin %** together. | Revenue of **45,101,709.83** generated **12,611,143.83** in profit. That leaves **27.96** in profit per 100 in net revenue. |
| **Supplier** | Check **Avg Lead Time** and the **Detail** table by product. Return to Executive for **Supplier by Lead Time**. | Across **1,462** purchase orders, lead time averaged **9.60 days**. Arc Glass averaged **11.95 days** and Ion Parts **7.05**. Compare product mix before drawing conclusions about suppliers. |
| **Production** | Compare **Quality Yield %** with **Production Efficiency**. Use the facility chart to see where volume is concentrated. | Of **114,257** units, **2,864** were defective. Efficiency was **97.49%** by unit. Yield was **96.93%** because it gives each production record equal weight. |
| **Inventory** | Find **Echo Dry** in **Understock and Overstock Items**, then compare its stock with the thresholds in the lower chart. | One hub fell below safety stock even though the product total exceeded the combined reorder point. [See the breakdown](#why-echo-dry-needs-attention). |
| **Shipment** | Compare the carrier bars, then check the channel breakdown. | **307 of 2,924** shipments were delayed. [Follow the three illustrated steps](#follow-a-shipment-delay-from-overview-to-detail) to see which carrier had the highest rate. |
| **Sales** | Find the longest bar in **Total Profit** by product. Use the **Customer performance** table to compare revenue with margin. | **Arctic Twin** led product profit at **2,561,529.75**. A customer's margin measures profit per unit of revenue, so its ranking can differ from the revenue ranking. |

## Why Echo Dry needs attention

On **31 December 2025**, the Inventory page shows **283** Echo Dry units across three hubs. The combined reorder point was **240**. The product total alone hides a shortage.

![Echo Dry stock by hub. North has 139 units, South has 31 and East has 113. Each has a safety level of 35 and a reorder point of 80.](docs/04-inventory.svg)

**South Hub was four units below safety stock.** Check incoming orders and the cost of transferring stock from North Hub before placing a new order. The dashboard flags the exception at product level. The illustration breaks it down using the underlying records.

To verify it, filter [inventory](demo_data/fact_inventory.csv) to `date_key = 731` and `product_id = 12`. Match the three facility IDs to [hub names](demo_data/dim_facility.csv). The [Understock measure](Measures.dax) checks each product and facility separately at the latest visible date. Across all products, **15** records were below their reorder point, but only **one** was below safety stock.

## Follow a shipment delay from overview to detail

These three illustrations use the demo’s 2024–2025 records. The percentages below are calculated from the counts so you can compare groups of different sizes.

### 1. Find the overall delay rate

Choose **Shipment** in the bottom tabs. Clear any filters and check **Total Shipments** and **Delayed %** on the left. Hover over the delayed segment in the shipment ring for the count. Of 2,924 shipments, 307 were delayed **(10.50%)**. Include the 14 in transit in the total.

![Shipment tab highlighted with 2,924 total shipments, 2,603 delivered, 307 delayed and 14 in transit](docs/01-shipment.svg)

### 2. Identify the carrier with the highest rate

In **Delivered and Delayed Shipments**, find Trail’s blue bar. Hover over it to see the delayed count. Divide that count by all shipments for the carrier, including those in transit. Trail had the fewest shipments and the highest delay rate, **14.49%**.

![Delay rates by carrier. Trail 14.49%, Meridian 12.52%, Summit 10.25% and Arrow 5.28%](docs/02-carriers.svg)

### 3. Check which channel needs attention

Select Trail’s blue bar and look at **Delivered and Delayed** by channel. Compare the highlighted counts, then click the bar again to clear the selection. The chart below uses all Trail shipments in each channel as the denominator.

![Trail delay rates. Retail 30 of 174, Online 37 of 267 and Direct 35 of 263](docs/03-channels.svg)

**Online** had the most delays (37). **Retail** had the highest delay rate (17.24%). Start with Retail to investigate the chance of delay, or Online to review the largest number of delayed orders. The synthetic data varies delay probabilities by carrier, so this comparison alone cannot explain the cause.

## Run the report

1. Download [Circuit_Demo.pbix](Circuit_Demo.pbix) and open it in Power BI Desktop on Windows. The report includes the synthetic records.
2. Use the bottom page tabs or Ctrl+click the navigation buttons in edit mode. Click a bar to explore related figures and click it again to clear the selection.
3. For the editable source, download the whole repository as a ZIP, extract it and open [Samsung.pbip](Samsung.pbip). Keep both Samsung project directories beside the file.
4. Choose **Refresh now** and apply changes if prompted. Power Query reads embedded CSV content. No credentials, external services or folder parameters are needed.

### How the project fits together

[Samsung.pbip](Samsung.pbip) opens the [report](Samsung.Report/), which defines the seven pages and their visuals. The [semantic model](Samsung.SemanticModel/) holds the data, relationships and calculations. Download the complete project to edit it. The small PBIP file alone only points to the report folder.

The model links five fact tables to date, product, customer, facility and supplier dimensions through 16 relationships. Stock uses the last available snapshot. Monthly volume combines both years unless filtered. Growth uses the latest visible year. Delivered share includes every shipment in the denominator, including in-transit records. It does not measure punctuality.

## Reproduce and validate

From a clean copy with Python 3.10+ and Power BI Desktop closed, run these commands in PowerShell. The build replaces generated data, model definitions and report pages. The artwork step uses Windows System.Drawing. No Python packages are required.

~~~powershell
python layout.py
.\draw.ps1
python verify.py
~~~

Run just the last command to check the included source without rebuilding. The checks cover page links, visual fields, embedded CSVs, relationship keys and totals. Expected net revenue is **45,101,709.83** and profit is **12,611,143.83**. Of 2,924 shipments, 2,603 are delivered, 307 delayed and 14 in transit.

The CSV files are readable copies of the generated records. Change [demo.py](demo.py) and rebuild to change the embedded data. Update the validation totals for intentional data changes. Refresh in Desktop and save a new PBIX separately.

## Credits and license

Inspired by [The Developer's Samsung dashboard tutorial](https://www.youtube.com/watch?v=UqrsTIiOnO4). This independent implementation uses original illustrations and synthetic records. No creator datasets, paid files or Samsung logos are distributed. Samsung is referenced only to identify the case study. No affiliation or endorsement is implied.

[MIT license](LICENSE) for the original implementation · [Security guidance](SECURITY.md)
