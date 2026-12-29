"""Offline checks for the public PBIP. Run with Python 3.10+."""
from pathlib import Path
import csv,json,base64,re
from decimal import Decimal
from collections import Counter
def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))
model=read('Samsung.SemanticModel/model.bim')['model']
tables={t['name']:t for t in model['tables']}
assert len(tables)==10 and len(model['relationships'])==16
assert sum(len(t['measures']) for t in tables.values())==47
rows={}
for name,t in tables.items():
    m=' '.join(t['partitions'][0]['source']['expression'])
    assert 'File.Contents' not in m and 'Web.Contents' not in m
    data=base64.b64decode(re.search(r'Binary.FromText\("([^"]+)"',m)[1],validate=True)
    assert data==Path('demo_data',name+'.csv').read_bytes(),name
    rows[name]=list(csv.DictReader(data.decode().splitlines()))
for r in model['relationships']:
    dim=rows[r['toTable']]
    ids={row[r['toColumn']] for row in dim}
    assert len(ids)==len(dim)
    assert all(row[r['fromColumn']] in ids for row in rows[r['fromTable']])
pages=Path('Samsung.Report/definition/pages')
order=read(pages/'pages.json')['pageOrder']
assert len(order)==7
visuals=list(pages.rglob('visual.json'))
assert len(visuals)==138
for p in visuals:
    v=read(p)['visual']
    for slot in v.get('query',{}).get('queryState',{}).values():
        for item in slot['projections']:
            kind,field=next(iter(item['field'].items()))
            table=tables[field['Expression']['SourceRef']['Entity']]
            assert field['Property'] in {col['name'] for col in table[kind.lower()+'s']},p
    for link in v['visualContainerObjects'].get('visualLink',[]):
        assert link['properties']['navigationSection']['expr']['Literal']['Value'].strip("'") in order
for i in range(7):
    assert Path(f'Samsung.Report/StaticResources/RegisteredResources/Scene{i}.png').is_file()
for key,expected in [('net_revenue','45101709.83'),('profit','12611143.83')]:
    assert sum(Decimal(row[key]) for row in rows['fact_sales'])==Decimal(expected)
assert Counter(row['status'] for row in rows['fact_shipment'])=={'Delivered':2603,'Delayed':307,'In Transit':14}
print('Verified all tables, relationships, page links, visual bindings and control totals.')

