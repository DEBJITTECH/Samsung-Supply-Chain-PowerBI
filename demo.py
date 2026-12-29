"""Generate fictional electronics operations. No network, credentials or input files."""
from datetime import date,timedelta
from pathlib import Path
from random import Random
import csv,calendar

def generate():
    dest=Path('demo_data')
    dest.mkdir(exist_ok=True)
    rng=Random(1729)
    pick=rng.randint
    def write(name,columns,rows):
        with (dest/(name+'.csv')).open('w',newline='',encoding='utf8') as stream:
            writer=csv.writer(stream)
            writer.writerow(columns.split())
            writer.writerows(rows)
    start=date(2024,1,1)
    dates=[start+timedelta(days=i) for i in range(731)]
    write('dim_date','date_key date year month month_name',[(i,d,d.year,d.month,calendar.month_name[d.month]) for i,d in enumerate(dates,1)])
    products=['Orbit Mini','Orbit Pro','Orbit Max','Vista 50','Vista 65','Slate Air','Slate Plus','Pulse Watch','Pulse Fit','Arctic Twin','Echo Wash','Echo Dry']
    prices=[399,699,949,499,899,299,599,199,149,1299,799,699]
    groups=['Phone']*3+['TV']*2+['Tablet']*2+['Wearable']*2+['Appliance']*3
    costs=[int(p*rng.uniform(.56,.78)) for p in prices]
    write('dim_product','product_id product_name category unit_cost',[(i+1,n,groups[i],costs[i]) for i,n in enumerate(products)])
    write('dim_facility','facility_id facility_name',enumerate(['River Works','Coast Works','Hill Works','North Hub','South Hub','East Hub'],1))
    write('dim_supplier','supplier_id supplier_name',enumerate(['Ion Parts','Frost Labs','Sable Systems','Pine Circuits','Cobalt Core','Arc Glass'],1))
    write('dim_customer','customer_id customer_name channel_type',[(i,n,['Retail','Online','Direct'][i%3]) for i,n in enumerate(['Amber Mart','Urban Tech','Harbour Shop','Luna Online','Peak Outlet','Nova Stores','One Mall','Metro Point'],1)])
    sales=[];ship=[];prod=[];proc=[];stock=[]
    for day,d in enumerate(dates,1):
        if d.day==calendar.monthrange(d.year,d.month)[1]:
            for product in range(1,13):
                for hub in range(4,7):
                    stock.append((len(stock)+1,day,product,hub,pick(18,145),35,80))
        for j in range(2):
            p=pick(1,12)
            q=pick(25,130)
            bad=pick(0,4)
            prod.append((len(prod)+1,day,p,pick(1,3),q,bad,round(100*bad/q,3)))
            supplier=pick(1,6)
            cost=round(costs[p-1]*rng.uniform(.45,.7),2)
            proc.append((len(proc)+1,day,p,supplier,q,cost,round(q*cost,2),pick(2,10)+supplier,round(rng.uniform(86,100),1)))
        for j in range(4):
            p=pick(1,12)
            customer=pick(1,8)
            qty=pick(5,45)+(4 if d.year==2025 else 0)
            gross=prices[p-1]*qty
            discount=round(gross*pick(0,14)/100,2)
            net=round(gross-discount,2)
            cost=qty*costs[p-1]
            sales.append((len(sales)+1,day,p,customer,qty,gross,discount,net,cost,round(net-cost,2)))
            carrier=pick(0,3)
            delivery=day+pick(1,7)
            status='In Transit' if delivery>731 else ('Delayed' if pick(1,100)<6+carrier*4 else 'Delivered')
            ship.append((len(ship)+1,day,min(delivery,731),p,pick(4,6),customer,qty,['Arrow','Summit','Meridian','Trail'][carrier],status,qty*pick(3,14)))
    write('fact_sales','sales_id date_key product_id customer_id quantity_sold gross_revenue discount_amount net_revenue total_cost profit',sales)
    write('fact_shipment','shipment_id ship_date_key delivery_date_key product_id facility_id customer_id quantity carrier status shipping_cost',ship)
    write('fact_inventory','inventory_id date_key product_id facility_id stock_level safety_stock_level reorder_point',stock)
    write('fact_production','production_id date_key product_id facility_id quantity_produced defective_units defect_rate_pct',prod)
    write('fact_procurement','procurement_id order_date_key product_id supplier_id order_quantity unit_cost total_cost lead_time_days quality_score',proc)
if __name__=='__main__':
    generate()
