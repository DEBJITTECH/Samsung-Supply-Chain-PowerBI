from pathlib import Path
import csv,json,uuid,base64
from demo import generate
generate()
def save(p,d):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2),encoding='utf8')
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
tables=[];rel=[];fields={};metrics={}
for p in sorted(Path('demo_data').glob('*.csv')):
 t=p.stem;rows=list(csv.DictReader(p.open(encoding='utf-8-sig')));cols=[];types=[]
 for k in rows[0]:
  vals=[r[k] for r in rows if r[k]]
  try:
   for s in vals:float(s)
   typ='int64' if all(s.isdigit() for s in vals) else 'double'
  except:typ='dateTime' if k=='date' else 'string'
  c=dict(name=k,dataType=typ,sourceColumn=k,summarizeBy='none')
  if k=='month_name':c['sortByColumn']='month'
  cols.append(c);fields.setdefault(k,t)
  types.append('{"'+k+'", '+dict(int64='Int64.Type',dateTime='type date',string='type text',double='type number')[typ]+'}')
  if t.startswith('fact') and k!='delivery_date_key' and (k.endswith('date_key') or k in ['product_id','customer_id','supplier_id','facility_id']):
   target='date_key' if k.endswith('date_key') else k
   rel.append(dict(name=str(uuid.uuid5(uuid.NAMESPACE_URL,t+'/'+k)),fromTable=t,fromColumn=k,toTable='dim_'+target.split('_')[0],toColumn=target))
 encoded=base64.b64encode(p.read_bytes()).decode('ascii')
 m=['let',' Raw = Csv.Document(Binary.FromText("'+encoded+'", BinaryEncoding.Base64), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),',' Headers = Table.PromoteHeaders(Raw, [PromoteAllScalars=true]),',' Typed = Table.TransformColumnTypes(Headers, {'+','.join(types)+'}, "en-US")']
 if t=='dim_date':m+=['in',' Table.TransformColumns(Typed,{{"month_name", each Text.Start(_,3), type text}})']
 else:m+=['in',' Typed']
 tables.append(dict(name=t,columns=cols,partitions=[dict(name=t,mode='import',source=dict(type='m',expression=m))],measures=[]))
def measure(n,e,fmt='#,0'):
 metrics[n]=t
 next(x for x in tables if x['name']==t)['measures'].append(dict(name=n,expression=e,formatString=fmt))
pct='0.00%';dec='#,0.00'
for a,items in [('sales','Total Revenue:net_revenue,Total Profit:profit,Total Quantity Sold:quantity_sold,Sales Cost:total_cost,Discounts:discount_amount,Gross Revenue:gross_revenue'),('production','Total Units Produced:quantity_produced,Total Defective Units:defective_units'),('procurement','Total Procurement Cost:total_cost,Total Order Quantity:order_quantity'),('shipment','Total Shipping Cost:shipping_cost,Quantity Shipped:quantity'),('inventory','Stock Units:stock_level,Safety Units:safety_stock_level,Reorder Units:reorder_point')]:
 t='fact_'+a
 for pair in items.split(','):
  n,k=pair.split(':');measure(n,'SUM('+t+'['+k+'])',dec if any(x in n for x in ['Profit','Cost','Revenue','Discounts']) else '#,0')
t='fact_sales'
measure('Profit Margin %','DIVIDE([Total Profit],[Total Revenue])','0.0%')
measure('Cost Ratio %','DIVIDE([Sales Cost],[Total Revenue])',pct)
measure('Discount Rate %','DIVIDE([Discounts],[Gross Revenue])',pct)
measure('Revenue Growth YoY','VAR y = MAX(dim_date[year]) VAR a = CALCULATE([Total Revenue],dim_date[year]=y) VAR b = CALCULATE([Total Revenue],dim_date[year]=y-1) RETURN DIVIDE(a-b,b)',pct)
t='fact_production'
measure('Average Defect Rate %','AVERAGE(fact_production[defect_rate_pct])/100',pct)
measure('Quality Yield %','1-[Average Defect Rate %]',pct)
measure('Production Efficiency','1-DIVIDE([Total Defective Units],[Total Units Produced])',pct)
for a,n,v in [('production','Production','Total Units Produced'),('procurement','Procurement Cost','Total Procurement Cost')]:
 t='fact_'+a
 measure(n+' Growth MoM','VAR m = MAX(dim_date[month]) VAR y = MAX(dim_date[year]) VAR a = CALCULATE(['+v+'],FILTER(ALL(dim_date),dim_date[month]=m && dim_date[year]=y)) VAR b = CALCULATE(['+v+'],FILTER(ALL(dim_date),dim_date[month]=IF(m=1,12,m-1) && dim_date[year]=y-IF(m=1,1,0))) RETURN DIVIDE(a-b,b)',pct)
measure('Average Unit Cost','AVERAGE(fact_procurement[unit_cost])',dec)
measure('Avg Lead Time','AVERAGE(fact_procurement[lead_time_days])',dec)
measure('Quality Score','AVERAGE(fact_procurement[quality_score])',dec)
measure('Purchase Orders','COUNTROWS(fact_procurement)')
measure('Suppliers','DISTINCTCOUNT(fact_procurement[supplier_id])')
t='fact_shipment'
measure('Total Shipments','COUNTROWS(fact_shipment)')
for a in ['Delivered','Delayed','In Transit']:measure(a+' Shipments','CALCULATE([Total Shipments],fact_shipment[status]="'+a+'")')
measure('Delivered Quantity','CALCULATE([Quantity Shipped],fact_shipment[status]="Delivered")')
measure('Delivered %','DIVIDE([Delivered Shipments],[Total Shipments])',pct)
measure('Delayed %','DIVIDE([Delayed Shipments],[Total Shipments])',pct)
measure('Transit Days','AVERAGEX(FILTER(fact_shipment,fact_shipment[status]="Delivered"),fact_shipment[delivery_date_key]-fact_shipment[ship_date_key])',dec)
t='fact_inventory'
for n,e in [('Current Stock Level','[Stock Units]'),('Total Safety Stock','[Safety Units]'),('Total Reorder Point','[Reorder Units]'),('Inventory Value','SUMX(fact_inventory,fact_inventory[stock_level]*RELATED(dim_product[unit_cost]))'),('Understock','COUNTROWS(FILTER(fact_inventory,fact_inventory[stock_level]<fact_inventory[safety_stock_level]))+0'),('Overstock','COUNTROWS(FILTER(fact_inventory,fact_inventory[stock_level]>fact_inventory[reorder_point]+fact_inventory[safety_stock_level]))+0')]:
 measure(n,'VAR d = MAX(fact_inventory[date_key]) RETURN IF(NOT ISBLANK(d),CALCULATE('+e+',fact_inventory[date_key]=d))',dec if n=='Inventory Value' else '#,0')
measure('Inventory Turnover','DIVIDE([Sales Cost],AVERAGEX(VALUES(fact_inventory[date_key]),[Inventory Value]))',dec)
measure('Days of Inventory','DIVIDE(COUNTROWS(dim_date),[Inventory Turnover])',dec)
measure('Stock Coverage Days','DIVIDE([Current Stock Level]*COUNTROWS(dim_date),[Total Quantity Sold])',dec)
measure('Below Reorder','VAR d = MAX(fact_inventory[date_key]) RETURN COUNTROWS(FILTER(fact_inventory,fact_inventory[date_key]=d && fact_inventory[stock_level]<fact_inventory[reorder_point]))+0')
base=Path('Samsung.SemanticModel')
save(base/'definition.pbism',{'version':'1.0','settings':{}})
save(base/'model.bim',dict(compatibilityLevel=1600,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',tables=tables,relationships=rel)))


