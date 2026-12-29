from model import *
from report import *
from model import save
def schema(k,v='1.0.0'):return {'$schema':f'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/{k}/{v}/schema.json'}
labels='Home Executive Supplier Production Inventory Shipment Sales'.split()
ids=[f'{i+1:020x}' for i in range(7)]
save(r/'pages/pages.json',dict(**schema('pagesMetadata'),pageOrder=ids,activePageName=ids[0]))
red='B61D22';blue='235FDE';ink='14161C';gray='66686C'
theme=dict(name='Samsung',dataColors=['#'+s for s in [red,blue,'F29C9D','77BFCE','E74A4B','A0A4AC']],foreground='#16171B',background='#FFFFFF',tableAccent='#235FDE')
theme['textClasses']={k:dict(fontFace=face) for k,face in [('title','Segoe UI Black'),('callout','Arial Black'),('header','Segoe UI Semibold'),('label','Segoe UI Semibold')]}
save(r.parent/'StaticResources/RegisteredResources/Samsung.json',theme)
items.append(dict(name='Samsung.json',path='Samsung.json',type='CustomTheme'))
report['themeCollection']['customTheme']=dict(name='Samsung.json',type='RegisteredResources',reportVersionAtImport=report['themeCollection']['baseTheme']['reportVersionAtImport'])
save(r/'report.json',report)
def rect(x,y,w,h,c='FFFFFF',radius=8):cmd.append(['rect',x,y,w,h,radius,c])
def txt(x,y,s,size=14,c=ink,f='Franklin Gothic Heavy'):cmd.append(['text',x,y,size,f,s,c])
def img(x,y,w,h,a):cmd.append(['img',x,y,w,h,a])
def phone(x,y,z,c='C8BBA4'):cmd.append(['phone',x,y,z,c])
def proj(k):
 t=metrics.get(k) or fields[k]
 key='Measure' if k in metrics else 'Column'
 result=dict(field={key:dict(Expression=dict(SourceRef=dict(Entity=t)),Property=k)},queryRef=t+'.'+k,nativeQueryRef=k)
 if key=='Column':result.update(active=True,displayName=k.replace('_',' ').title())
 return result
def vis(x,y,w,h,typ,q,ob,target=None,sort=None):
 global j
 j+=1;vid=f'{(i+1)*1000+j:020x}'
 co=dict(background=props(show=off,transparency=num(100)),title=props(show=off),border=props(show=off))
 v=dict(visualType=typ,objects=ob,visualContainerObjects=co)
 if target is not None:
  co.update(visualLink=props(show=on,type=st('PageNavigation'),navigationSection=st(ids[target])),visualHeader=props(show=off))
 if q:
  v['query']=dict(queryState={k:dict(projections=list(map(proj,a))) for k,a in q.items()})
  if sort:v['query']['sortDefinition']=dict(sort=[dict(field=proj(sort)['field'],direction='Ascending' if sort=='month_name' else 'Descending')])
 save(d/'visuals'/vid/'visual.json',dict(**schema('visualContainer','2.1.0'),name=vid,position=dict(x=x,y=y,width=w,height=h,z=j*1000,tabOrder=j),visual=v))
def link(x,y,w,h,target):
 vis(x,y,w,h,'actionButton',{},dict(fill=props(show=off,transparency=num(100)),outline=props(show=off),icon=props(show=off),text=props(show=off)),target)
def card(x,y,w,h,n,size=13):
 vis(x,y,w,h,'card',dict(Values=[n]),dict(labels=props(color=color(ink),fontSize=num(size),fontFamily=st('Arial Black'),bold=on),categoryLabels=props(show=off)))
def kpi(x,y,w,h,n,k):
 rect(x,y,w,h);right=i==1
 xx=x+9 if right else x+w-38
 rect(xx,y+12,30,30,'F4F5F6',7)
 txt(xx+4,y+11,['↗','▥','%','$','◈','◷','▤'][k],20,'969A9F','Segoe UI Symbol')
 card(x+(39 if right else 4),y-3,w-44,38,n,12)
 txt(x+10,y+h-25,n,12,gray,'Bahnschrift SemiBold')
def strip(x,y,w,h):
 rect(x,y,w,h)
 for k,c in enumerate(['848C97','BBB5D7','B1A996','619FED']):phone(x+15+k*(w-20)/4,y+4,.081,c)
 vis(x+6,y+32,w-12,h-34,'slicer',dict(Values=['product_name']),dict(data=props(mode=st('Dropdown')),header=props(show=off),items=props(textSize=num(9))))
def panel(x,y,w,h,title,typ,cat,*vals,sub='',shade=red):
 rect(x,y,w,h)
 if title:txt(x+9,y+5,title,14 if len(title)<32 else 13)
 if sub:txt(x+9,y+26,sub,12,gray,'Bahnschrift SemiBold')
 pad=45 if sub else 27 if title else 6
 axis=dict(showAxisTitle=off,labelColor=color(gray),fontSize=num(8),fontFamily=st("Segoe UI Semibold"))
 legend=props(show=on if len(vals)>1 else off,position=st('Top'),showTitle=off,fontSize=num(8),fontFamily=st("Segoe UI Semibold"))
 ob=dict(categoryAxis=props(**axis),valueAxis=props(**axis),legend=legend,labels=props(show=on if len(vals)==1 else off,fontSize=num(8),fontFamily=st("Segoe UI Semibold")))
 q=dict(Y=list(vals));sort=None
 if cat:q['Category']=[cat]
 if typ=='donutChart':
  ob=dict(legend=props(show=on,position=st('LeftCenter' if cat else 'Bottom'),showTitle=off,fontSize=num(8),fontFamily=st("Segoe UI Semibold")),labels=props(show=on,fontSize=num(8),fontFamily=st("Segoe UI Semibold")))
 elif typ=='tableEx':
  typ='pivotTable';q=dict(Rows=[cat],Values=list(vals));ob=dict(grid=props(textSize=num(9)),columnHeaders=props(bold=on,fontFamily=st("Segoe UI Semibold")))
 elif typ=='pivotTable':
  q=dict(Rows=[cat],Columns=['month_name'],Values=list(vals));ob=dict(grid=props(textSize=num(9)),columnHeaders=props(bold=on,fontFamily=st("Segoe UI Semibold")))
 elif typ=='scatterChart':
  q=dict(Category=[cat],X=[vals[0]],Y=[vals[1]],Size=[vals[2]]);ob.update(categoryLabels=props(show=on,fontSize=num(8),fontFamily=st("Segoe UI Semibold")))
 else:
  sort=cat if cat=='month_name' else vals[0]
  if len(vals)==1:ob['dataPoint']=props(defaultColor=color(shade))
  if typ in ['lineChart','areaChart']:ob.update(lineStyles=props(showMarker=on,strokeWidth=num(3)))
  if typ=='lineClusteredColumnComboChart' or typ=='lineStackedColumnComboChart':
   q['Y2']=[q['Y'].pop()]
 vis(x+6,y+pad-4,w-12,h-pad-5,typ,q,ob,sort=sort)
bar='barChart';col='clusteredColumnChart';ring='donutChart';line='lineChart';tab='tableEx';month='month_name';product='product_name';cat='category';cust='customer_name';channel='channel_type';facility='facility_name'
rev='Total Revenue';profit='Total Profit';qty='Total Quantity Sold';sold='Delivered Quantity';stock='Current Stock Level';safe='Total Safety Stock';cost='Total Shipping Cost';deliv='Delivered Shipments';delay='Delayed Shipments';trans='In Transit Shipments';dis='Discount Rate %';growth='Revenue Growth YoY';made='Total Units Produced';defect='Total Defective Units';rate='Average Defect Rate %';proc='Total Procurement Cost';order='Total Order Quantity';lead='Avg Lead Time';value='Inventory Value'
scenes=[]
for i,name in enumerate(labels):
 d=r/'pages'/ids[i];cmd=[];j=0
 scenes.append(dict(commands=cmd))
 fn=items[i]['name'];bg=dict(name=st(fn),url={'expr':{'ResourcePackageItem':dict(PackageName='RegisteredResources',PackageType=1,ItemName=fn)}},scaling=st('Fit'))
 save(d/'page.json',dict(**schema('page'),name=ids[i],displayName=name,width=1200,height=675,displayOption='FitToPage',objects=dict(background=props(image={'image':bg},transparency=num(0)))))
 title='Supply Chain & Logistics Dashboard'
 if i:
  txt(22,21,'CIRCUIT',25,ink,'Franklin Gothic Heavy');rect(174,21,1,45,'959FA7',.5)
  txt(187,16,(name+(' Overview' if i<4 else ' Performance')).upper(),19,ink,'Franklin Gothic Heavy')
  txt(187,42,title,13,gray,'Bahnschrift SemiBold')
  if i<4:
   for x,w,c in [(25,16,red),(43,16,blue),(61,78,'E64B4F')]:rect(x,59,w,6,c,3)
 else:
  txt(98,220,'CIRCUIT',82,ink,'Franklin Gothic Heavy');txt(105,359,'SYNTHETIC DATA   /   2024–2025',14,blue);txt(104,319,title.upper(),29,gray,'Franklin Gothic Demi Cond');phone(712,149,1)
 for k,s in enumerate(labels):
  x=(603 if i else 104)+84*k;y=25 if i else 381
  if k==i:rect(x,y,76,30,red,15)
  cmd.append(['nav',x,y,13,'Franklin Gothic Demi Cond',s.upper(),'FFFFFF' if k==i else gray])
  link(x,y,76,30,k)
 if i in [1,2,5,6]:
  for k,n in enumerate({1:[rev,profit,'Profit Margin %','Cost Ratio %','Delivered %','Days of Inventory',dis],2:[proc,order,'Average Unit Cost',lead,'Quality Score','Purchase Orders','Suppliers']}.get(i,['Total Shipments','Delivered %','Delayed %',trans,cost,'Transit Days','Quantity Shipped'])):
   kpi(13,84+k*84,{1:176,2:183}.get(i,159),74,n,k)
 if i==1:
  for k,(title,n,a,target) in enumerate(zip(['Supplier','Manufacturer','Shipment','Sales & Delivery'],[order,stock,'Quantity Shipped',sold],[4,0,2,1],[2,3,5,6])):
   x=199+k*249;rect(x,85,240,187);txt(x+12,91,title,19);txt(x+12,117,['Units ordered','Stock on hand','Units shipped','Units delivered'][k],13,gray,'Bahnschrift SemiBold');txt(x+205,94,'↗',21,gray,'Segoe UI Symbol')
   img(x+20,137,200,125,a);link(x,85,240,187,target)
   rect(x,281,240,90);txt(x+10,291,n,14);card(x+4,310,132,52,n,17)
   vis(x+143,287,88,79,ring,dict(Category=[cat],Y=[n]),dict(legend=props(show=off),labels=props(show=off)))
  panel(199,380,240,280,'Supplier by Lead Time',bar,'supplier_name',lead)
  panel(448,380,240,280,'Stock by Product',bar,product,stock,safe)
  panel(697,380,240,136,'Delivered Shipments',ring,None,deliv,delay)
  panel(697,524,240,136,'Shipment Cost',ring,'status',cost)
  panel(946,380,240,280,'Revenue by Customer',bar,cust,rev,profit)
 if i in [2,6]:
  x,y,w=(654,81,271) if i==2 else (183,84,300)
  rect(x,y,w,321);phone(x+int((w-200)/2),y+17,.52,'898F99');strip(x,y+235,w,86)
 if i==2:
  panel(207,81,438,185,'Procurement Cost Growth MoM','areaChart',month,'Procurement Cost Growth MoM',sub='by month')
  panel(207,274,438,186,'Discount Rate %','scatterChart',cat,dis,rev,qty,sub='by category')
  panel(207,469,438,191,proc,col,month,proc,shade=blue,sub='by month')
  for k,n in enumerate([rev,profit]):panel(933,81+164*k,255,156,n,ring,cat,n)
  panel(654,410,534,250,'Detail',tab,product,proc,lead,order)
 if i in [3,4]:
  l=305 if i==3 else 348;strip(12,97,l-22,85);step=(1195-l)/5
  for k,n in enumerate([made,defect,rate,'Quality Yield %','Production Efficiency'] if i==3 else ['Inventory Turnover','Days of Inventory','Stock Coverage Days','Below Reorder',value]):kpi(l+step*k,97,step-10,85,n,k)
 if i==3:
  panel(11,192,284,219,defect,ring,cat,defect,sub='by category')
  panel(11,420,284,240,made,ring,cat,made,sub='by category')
  panel(305,192,435,219,rate,line,month,rate,sub='by month')
  panel(750,192,435,219,'Production Growth MoM',line,month,'Production Growth MoM',sub='by month',shade=blue)
  panel(305,420,265,240,made,bar,facility,made,sub='by facility')
  panel(580,420,605,240,'Production by facility and month','pivotTable',facility,made)
 if i==4:
  for k,n in enumerate([value,stock]):panel(13,191+k*239,324,231,n,bar,product,n,sub='by product')
  panel(347,191,840,231,'Understock and Overstock Items',col,product,'Understock','Overstock',sub='by product')
  panel(347,430,840,231,'Current Stock Level, Total Safety Stock and Total Reorder Point','lineClusteredColumnComboChart',product,stock,safe,'Total Reorder Point',sub='by product')
 if i==5:
  panel(182,84,480,201,'Delivered and Delayed Shipments',col,'carrier',deliv,delay,sub='by carrier')
  for k,n in enumerate([trans,cost]):panel(182,293+k*189,480,180,n,line,month,n,sub='by month',shade=blue if k else red)
  for k,n in enumerate([delay,trans]):
   x=671+262*k;panel(x,84,254,201,'Shipment',ring,None,deliv,n,sub='Delivered and '+n.split(' Ship')[0])
   panel(x,293,254,181,'Delivered and Delayed',bar,channel if k else cust,deliv,delay,sub='by channel' if k else 'by customer')
   panel(x,482,254,180,'Shipment Cost',bar,'carrier' if k else channel,cost,sub='by carrier' if k else 'by channel')
 if i==6:
  panel(492,84,307,321,'Customer performance',tab,cust,rev,'Profit Margin %')
  panel(183,415,616,246,'Total Revenue, Total Profit and Revenue Growth YoY','lineStackedColumnComboChart',month,rev,profit,growth,sub='by month')
  panel(809,84,378,188,growth,bar,cust,growth,sub='by customer')
  panel(809,281,378,181,profit,bar,product,profit,shade=blue,sub='by product')
  panel(809,471,378,190,'Discount Rate %, Revenue and Quantity Sold','scatterChart',cat,dis,rev,qty,sub='by category')
save('scenes.json',scenes)
