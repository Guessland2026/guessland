"""Laender als weiche, aufgeblasene 3D-Formen: python3 formen.py -> t/formen.json (x,y,z je Punkt + Dreiecke, Umriss)"""
import json,numpy as np
from shapely.geometry import shape,Polygon,MultiPolygon,box,Point
from shapely.ops import unary_union
from shapely import affinity,prepared
from scipy.spatial import Delaunay,cKDTree
def sauber(geo):
    R=[]
    for p in (geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]):
        rs=[]
        for r in p:
            r=np.array(r,float)[:,:2]; d=np.diff(r[:,0]); off=np.concatenate([[0],np.cumsum(-360*np.round(d/360))]); r[:,0]+=off
            if abs(off[-1])>300: r=np.vstack([r,[r[-1,0],-90],[r[0,0],-90]])
            rs.append(r)
        q=Polygon(rs[0]).buffer(0)
        if len(rs)>1: q=q.difference(unary_union([Polygon(i).buffer(0) for i in rs[1:] if len(i)>3]))
        for k in (-360,0,360):
            e=q.intersection(box(-180+k,-89.9,180+k,90))
            if not e.is_empty: R.append(affinity.translate(e,-k,0))
    return unary_union(R)
L={f['properties']['name']:sauber(f['geometry']) for f in json.load(open('laender.json'))['features']}
_l=json.load(open('land.json')); land=unary_union([sauber(f['geometry']) for f in _l.get('features',[_l])])
def teile(g): return [q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and not q.is_empty]
def gross(g,n=1): return sorted(teile(g),key=lambda q:-q.area)[:n]
def proj(g,lat0,lon0,merc=False):
    k=np.cos(np.radians(lat0))
    from shapely.ops import transform
    if merc: f=lambda x,y,z=None:((np.asarray(x)-lon0),np.degrees(np.log(np.tan(np.pi/4+np.radians(np.asarray(y))/2)))-np.degrees(np.log(np.tan(np.pi/4+np.radians(lat0)/2))))
    else: f=lambda x,y,z=None:((np.asarray(x)-lon0)*k,np.asarray(y)-lat0)
    return transform(f,g)
def puff(polys,hoehe=1.0,dick=.16,glatt=.02,n=46,rot=0,verz=None,form=.5,zentr=True):
    g=unary_union(polys); g=affinity.rotate(g,rot,origin='centroid')
    a,b,c,d=g.bounds; s=hoehe/(d-b); g=affinity.affine_transform(g,[s,0,0,s,-(a+c)/2*s,-(b+d)/2*s])
    if verz: 
        from shapely.ops import transform; g=transform(verz,g)
    g=g.buffer(glatt).buffer(-2*glatt).buffer(glatt).simplify(glatt*.12); V=[];T=[];U=[]
    for p in teile(g):
        if p.area<hoehe*hoehe*.0012: continue
        p=Polygon(p.exterior,[i for i in p.interiors if Polygon(i).area>.004*hoehe**2]); h=hoehe/n
        rings=[p.exterior]+list(p.interiors); B=[]
        for r in rings:
            m=max(10,int(r.length/(h*.7))); B+= [r.interpolate(i/m,normalized=True).coords[0][:2] for i in range(m)]
        for off in (h*.28,h*.75):   # feine Ringe am Rand fuer runde Kante
            q=p.buffer(-off)
            for e in teile(q):
                if e.is_empty: continue
                for r in [e.exterior]+list(e.interiors):
                    m=max(6,int(r.length/(h*.8))); B+=[r.interpolate(i/m,normalized=True).coords[0][:2] for i in range(m)]
        x0,y0,x1,y1=p.bounds; pi=prepared.prep(p.buffer(-h*1.25)); I=[]
        for j,y in enumerate(np.arange(y0,y1,h*.87)):
            for x in np.arange(x0+(j%2)*h/2,x1,h):
                if pi.contains(Point(x,y)): I.append((x,y))
        P=np.array(B+I); tri=Delaunay(P).simplices; cen=P[tri].mean(1); pp=prepared.prep(p.buffer(1e-4)); tri=tri[[pp.contains(Point(*q)) for q in cen]]
        dd=np.array([p.boundary.distance(Point(*q)) for q in P]); R=dick*1.15; z=dick*np.sqrt(np.clip(1-(1-np.clip(dd/R,0,1))**2,0,1))**(2*form)
        # glaetten
        for _ in range(6):
            kd=getattr(puff,'_',None); nb=[[] for _ in P]
            for a1,b1,c1 in tri:
                nb[a1]+=[b1,c1];nb[b1]+=[a1,c1];nb[c1]+=[a1,b1]
            zz=z.copy()
            for i in range(len(P)):
                if dd[i]>h*.3 and nb[i]: zz[i]=.5*z[i]+.5*np.mean(z[nb[i]])
            z=zz
        # Drehsinn
        e=P[tri]; cr=(e[:,1,0]-e[:,0,0])*(e[:,2,1]-e[:,0,1])-(e[:,1,1]-e[:,0,1])*(e[:,2,0]-e[:,0,0]); tri[cr<0]=tri[cr<0][:,::-1]
        o=len(V); rand=dd<1e-6; k=len(P); idx=np.zeros(k,int)
        for i in range(k): V.append([P[i][0],P[i][1],z[i]]);
        for i in range(k):
            if rand[i]: idx[i]=o+i
            else: idx[i]=len(V); V.append([P[i][0],P[i][1],-z[i]])
        T+=(tri+o).tolist(); T+=[[int(idx[a]),int(idx[c]),int(idx[b])] for a,b,c in tri]
        U.append([[round(float(x),4),round(float(y),4)] for x,y in p.exterior.coords])
    return {'v':np.round(np.array(V),4).ravel().tolist(),'i':np.array(T).ravel().tolist(),'u':U,'h':hoehe}
if __name__=='__main__':
    it=gross(proj(L['Italy'],42,12.5),3); it=sorted(it,key=lambda q:-q.area); main=it[0]; rest=it[1:]; siz=min(rest,key=lambda q:q.centroid.y+ -q.centroid.x); sar=[q for q in rest if q is not siz][0]
    F={}
    _g=affinity.rotate(main.buffer(.16),-27,origin='centroid');a_,b_,c_,d_=_g.bounds;_s=2/(d_-b_);_g=affinity.affine_transform(_g,[_s,0,0,_s,-(a_+c_)/2*_s,-(b_+d_)/2*_s])
    ys=np.linspace(-.97,.97,80);xc=[];bw=[]
    for y in ys:
        q=_g.intersection(box(-3,y-.004,3,y+.004)).bounds; xc.append((q[0]+q[2])/2);bw.append(q[2]-q[0])
    k=np.ones(9)/9;xs=np.convolve(np.pad(xc,4,'edge'),k,'valid');bs=np.convolve(np.pad(bw,4,'edge'),k,'valid')
    def kopf(x,y,z=None):
        x=np.asarray(x);y=np.asarray(y);S=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((y-a)/(b-a),0,1))
        c=np.interp(y,ys,xs);w=np.interp(y,ys,bs); ziel=np.maximum(w*1.12,1.02*S(-.25,.25)+w*(1-S(-.25,.25))*1.12); f=ziel/w
        return c*(1-.75*S(-.2,.4))+.12*S(-.2,.4)+(x-c)*np.clip(f,1,2.3)*(1+.06*S(.5,.9)), y+.42*S(.1,.6)
    F['italien']=puff([main.buffer(.16)],2.0,.24,.035,60,rot=-27,verz=kopf,form=.5)
    F['sizilien']=puff([siz],1.0,.22,.05,40); F['sardinien']=puff([sar],1.0,.15,.04,30)
    def welt(nn,namen,lat,lon,h,**k): F[nn]=puff([proj(q,lat,lon) for q in namen],h,**k)
    afr=teile(land.intersection(Polygon([(-20,35.95),(-5.3,35.95),(-2,36.5),(11.5,38),(12,34),(32.4,31.7),(32.6,29.8),(34,27.5),(38,21),(43.2,12.5),(44,11.8),(52,12.4),(53,-27),(30,-36),(15,-36),(-20,0)]))); afr=gross(afr and unary_union(afr),2)
    welt('afrika',afr,0,18,1.6,dick=.12,glatt=.012,n=46)
    welt('suedamerika',gross([g for g in teile(land) if g.contains(Point(-60,-10))][0].intersection(box(-90,-60,-30,12.5)),1),-15,-60,1.6,dick=.12,glatt=.012,n=44)
    welt('nordamerika',gross([g for g in teile(land) if g.contains(Point(-100,45))][0].intersection(box(-170,8,-50,75)),1),48,-95,1.3,dick=.11,glatt=.012,n=40)
    gl=gross(L['Greenland'],1); F['groenland']=puff([proj(gl[0],70,-40)],1.4,.14,.02,44)
    F['groenland_merc']=puff([proj(gl[0],70,-40,True)],1.6,.14,.02,44)
    ru=[g for g in teile(L['Russia']) if g.centroid.x>0]; welt('russland',gross(unary_union(ru),1),62,95,1.0,dick=.10,glatt=.012,n=34)
    welt('australien',gross(L['Australia'],1),-25,134,1.2,dick=.13,glatt=.012,n=40)
    nz=[g for g in gross(L['New Zealand'],2)]; welt('neuseeland',nz,-41,173,1.2,dick=.09,glatt=.012,n=44)
    # Mittelmeer-Tafel: Nachbarlaender flacher, gemeinsame Koordinaten (1 Grad = 0.3)
    F['mittelmeer']=[]; rahmen=box(3,35.2,24,48.5)
    for n in ['France','Switzerland','Austria','Slovenia','Croatia','Bosnia and Herz.','Montenegro','Albania','Greece','Germany','Hungary','Serbia','Macedonia','Tunisia','Algeria','Kosovo','Bulgaria','Romania','Slovakia','Czechia','Italy']:
        if n not in L: print('fehlt',n); continue
        g=proj(L[n].intersection(rahmen),42,12.5)
        for q in teile(g):
            if q.area<.08: continue
            F['mittelmeer'].append({'n':n,'p':[[round(x*.3,3),round(y*.3,3)] for x,y in q.simplify(.05).exterior.coords],'a':q.area,'c':[q.centroid.x*.3,q.centroid.y*.3]})
    json.dump(F,open('t/formen.json','w'))
    for k,v in F.items(): print(k,len(v['v'])//3 if isinstance(v,dict) else len(v))
    # Weltkarte als Bild (Kugel): Land weiss
    from PIL import Image,ImageDraw,ImageFilter
    im=Image.new('L',(4096,2048),0);d=ImageDraw.Draw(im)
    for p in teile(land):
        f=lambda r:[((x+180)/360*4096,(90-y)/180*2048) for x,y in r.coords]
        d.polygon(f(p.exterior),fill=255)
        for r in p.interiors: d.polygon(f(r),fill=0)
    im=im.filter(ImageFilter.GaussianBlur(5)).point(lambda v:0 if v<118 else 255 if v>138 else int((v-118)*12.75)); im.resize((2048,1024),Image.LANCZOS).save('t/land.png')
