import json
from pathlib import Path
import shutil
r=Path('Samsung.Report/definition')
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,o):p.write_text(json.dumps(o,indent=2),encoding='utf8')
def expr(v):return {'expr':{'Literal':{'Value':v}}}
def st(s):return expr("'"+s+"'")
def num(x):return expr(str(x)+'D')
def color(c):return {'solid':{'color':st('#'+c)}}
def props(**kw):return [dict(properties=kw)]
off=expr('false');on=expr('true')
report=read(r/'report.json')
items=[dict(name='Scene%d.png'%i,path='Scene%d.png'%i,type='Image') for i in range(7)]
report['resourcePackages']=report['resourcePackages'][:1]+[dict(name='RegisteredResources',type='RegisteredResources',items=items)]
save(r/'report.json',report)
