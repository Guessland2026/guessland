"""Zusatzformen (Louisiana, aus us-atlas): node us.cjs; python3 formen2.py"""
import json,re
q=open('formen.py').read(); a=q.index("L={f['prop"); b=q.index('def teile'); exec(q[:a]+q[b:q.index("if __name__")])
from shapely.geometry import shape
g=shape(json.load(open('louisiana.json'))).buffer(0)
F=json.load(open('t/formen.json')); g=max(teile(g),key=lambda p:p.area)
F['louisiana']=puff([proj(g,31,-92).buffer(.06)],2.0,.24,.03,54,form=.5)
v=F['louisiana']['v'];print(len(v)//3,min(v[0::3]),max(v[0::3]),max(v[2::3]))
json.dump(F,open('t/formen.json','w'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
for i,n in enumerate(['louisiana','italien','neuseeland']):
    ax=p.subplot(1,3,i+1); [ax.plot(*zip(*u)) for u in F[n]['u']]; ax.set_aspect('equal')
p.savefig('/tmp/f.png')
