import json,math,numpy as np
from shapely.geometry import Polygon,MultiPolygon
from shapely.ops import unary_union
def load(res):
    t=json.load(open(f'node_modules/world-atlas/countries-{res}.json')); s=t['transform']['scale'];o=t['transform']['translate']; A=[]
    for a in t['arcs']:
        p=np.cumsum(np.array(a),0)*s+o; A.append(p)
    out={}
    def ring(r):
        q=[]
        for i in r:
            a=A[i] if i>=0 else A[~i][::-1]; q.append(a if not q else a[1:])
        return np.concatenate(q)
    for g in t['objects']['countries']['geometries']:
        if g['type'] is None or 'arcs' not in g: continue
        P=[g['arcs']] if g['type']=='Polygon' else g['arcs']; out[g['properties']['name']]=[ring(p[0]) for p in P] if g['properties']['name']!='Antarctica' else [ring(r) for p in P for r in p]
    return out
def laea(p,lon0,lat0):
    R=6371.0; l=np.radians(p[:,0]-lon0); f=np.radians(p[:,1]); f0=math.radians(lat0); d=1+math.sin(f0)*np.sin(f)+math.cos(f0)*np.cos(f)*np.cos(l); k=np.sqrt(2/np.maximum(d,1e-6))
    return np.stack([R*k*np.cos(f)*np.sin(l),-R*k*(math.cos(f0)*np.sin(f)-math.sin(f0)*np.cos(f)*np.cos(l))],1)
def center(rings):
    v=[]
    for r in rings:
        la=np.radians(r[:,1]); lo=np.radians(r[:,0]); w=np.linalg.norm(np.diff(r,axis=0),axis=1); w=np.minimum(w,5); xyz=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],1)[:-1]; v.append((xyz*w[:,None]).sum(0))
    b=max(rings,key=len); v=np.sum(v,0) if len(rings)<400 else v[0]; return math.degrees(math.atan2(v[1],v[0])),math.degrees(math.atan2(v[2],math.hypot(v[0],v[1])))
def shape(rings,maxd=1500):
    """flaechentreue Form in km; ferne Ueberseegebiete weg"""
    if np.mean([r[:,1].mean() for r in rings])<-62: # Antarktis: um den Suedpol
        rings=[r[r[:,1]>-88] for r in rings]; ps=[Polygon(laea(r,0,-90)).buffer(0) for r in rings if len(r)>3]; m=max(ps,key=lambda p:p.area); return unary_union([p for p in ps if p.distance(m)<maxd]),(0,-90)
    big=max(rings,key=lambda r:np.ptp(r[:,0])*np.ptp(r[:,1])*math.cos(math.radians(r[:,1].mean())) if np.ptp(r[:,0])<300 else 1e9); c=center([big])
    for _ in range(2):
        ps=[Polygon(laea(r,*c)).buffer(0) for r in rings]; m=max(ps,key=lambda p:p.area); keep=[p for p in ps if p.distance(m)<maxd]
        x,y=unary_union(keep).centroid.coords[0]; R=6371; rho=math.hypot(x,y)
        if rho>1:
            cc=2*math.asin(min(1,rho/2/R)); y=-y; f0=math.radians(c[1]); la=math.asin(math.cos(cc)*math.sin(f0)+y*math.sin(cc)*math.cos(f0)/rho); lo=math.radians(c[0])+math.atan2(x*math.sin(cc),rho*math.cos(f0)*math.cos(cc)-y*math.sin(f0)*math.sin(cc)); c=(math.degrees(lo),math.degrees(la))
    u=unary_union([p for p in [Polygon(laea(r,*c)).buffer(0) for r in rings] if p.distance(Polygon(laea(big,*c)).buffer(0))<maxd]); return u,c
def polys(g): return [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
