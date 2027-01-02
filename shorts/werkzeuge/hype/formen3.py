"""Zusatzformen Ecuador und Luxemburg: node ec.cjs; python3 formen3.py"""
import json
q=open('formen.py').read(); a=q.index("L={f['prop"); b=q.index('def teile'); exec(q[:a]+q[b:q.index("if __name__")])
from shapely.geometry import shape
E=json.load(open('ec.json'));F=json.load(open('t/formen.json'))
for n,k,la,lo,h in(('ecuador','Ecuador',-1.5,-78.5,1.9),('luxemburg','Luxembourg',49.8,6.1,1.0)):
    g=max(teile(shape(E[k]).buffer(0)),key=lambda p:p.area)
    F[n]=puff([proj(g,la,lo)],h,.24*h/2,.03*h/2,46,form=.5);v=F[n]['v'];print(n,len(v)//3,min(v[0::3]),max(v[0::3]),max(v[2::3]))
json.dump(F,open('t/formen.json','w'))
