# Circuit | Supply chain and logistics in Power BI

[Download the Power BI demo](https://github.com/DEBJITTECH/Samsung-Supply-Chain-PowerBI/raw/refs/heads/main/Circuit_Demo.pbix) · [Explore the 47 DAX measures](Measures.dax) · [Inspect the synthetic data](demo_data/)

Circuit is a fictional electronics business. This independent portfolio project follows products from procurement to delivery and sales across 2024 and 2025. All figures are simulated. They do not represent Samsung's performance.

![Circuit supply chain dashboard cover](Samsung.Report/StaticResources/RegisteredResources/Scene0.png)

## Start with a business question

Which carrier deserves a closer look? Open **Shipment** and compare the delayed counts with each carrier's total shipment volume.

| Carrier | Delayed | Shipments | Delayed share |
| --- | ---: | ---: | ---: |
| Trail | 102 | 704 | 14.49% |
| Meridian | 89 | 711 | 12.52% |
| Summit | 75 | 732 | 10.25% |
| Arrow | 41 | 777 | 5.28% |

Trail has the highest share of delays despite handling the fewest shipments. Compare customer channels before drawing conclusions about performance. The generator deliberately varies delay probabilities by carrier.

## Run the report

1. Download [Circuit_Demo.pbix](Circuit_Demo.pbix) and open it in Power BI Desktop on Windows. The report includes the synthetic records.
2. Use the bottom page tabs or Ctrl+click the navigation buttons in edit mode. Click a bar to explore related figures and click it again to clear the selection.
3. For the editable source, download the whole repository as a ZIP, extract it and open [Samsung.pbip](Samsung.pbip). Keep both Samsung project directories beside the file.
4. Choose **Refresh now** and apply changes if prompted. Power Query reads embedded CSV content. No credentials, external services or folder parameters are needed.

## Report guide

| Page | What to explore |
| --- | --- |
| Home | Navigate to an analysis page |
| Executive | Compare revenue, profit, delivery status and inventory days |
| Supplier | Check purchasing trends, lead times and quality |
| Production | Compare plant output, yield and defect rates |
| Inventory | Identify stock below safety levels or above reorder point plus safety stock |
| Shipment | Compare carriers, shipping costs and delivery status |
| Sales | Review customer margin, product profit and revenue growth |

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
