"""Karten fuer die Erklaervideos: python3 karten.py [name ...] -> k/<name>.jpg (Relief-Satellit) + k/<name>.json (Laender, Fluesse in Karteneinheiten)
1 Karte = 20 Einheiten breit, Mitte 0/0, x nach Osten, z nach Sueden. Projektion: flaechentreu (LAEA) um c0. Braucht setup.sh, us-atlas und basemap-data-hires."""
import sys,json,math,os,numpy as np; sys.path.insert(0,'/home/claude/prod'); os.chdir('/home/claude/prod')
import cv2,geo,v3; from shapely.geometry import Polygon,LineString,box,Point; from shapely.ops import unary_union
Z='/home/claude/erk/k/'; HI='/home/claude/hires/mpl_toolkits/basemap_data/'
US=None
def usa():
    global US
    if US is None:
        t=json.load(open('/home/claude/usa/node_modules/us-atlas/states-10m.json')); s=t['transform']['scale'];o=t['transform']['translate'];A=[np.cumsum(np.array(a),0)*s+o for a in t['arcs']]
        def ring(r):
            q=[]
            for i in r: a=A[i] if i>=0 else A[~i][::-1]; q.append(a if not q else a[1:])
            return np.concatenate(q)
        US={g['properties']['name']:[ring(p[0]) for p in ([g['arcs']] if g['type']=='Polygon' else g['arcs'])] for g in t['objects']['states']['geometries']}
    return US
def gshhs(kind,x0,x1,y0,y1,minn=2,lev=None,maxa=1e12):
    R=[]; f=open(HI+kind+'_f.dat','rb')
    for l in open(HI+kind+'meta_f.dat'):
        q=l.split(); lv,ar,n,s,N,off,by=int(q[0]),float(q[1]),int(q[2]),float(q[3]),float(q[4]),int(q[5]),int(q[6])
        if N<y0 or s>y1 or n<minn or ar>maxa or (lev and lv not in lev): continue
        f.seek(off); p=np.frombuffer(f.read(by),'<f4').reshape(-1,2).astype('f8'); x=np.where(p[:,0]>180,p[:,0]-360,p[:,0])
        if x.max()<x0 or x.min()>x1: continue
        R.append((lv,ar,np.stack([x,p[:,1]],1)))
    return R
K=dict(
 namibia=dict(c0=(23,-19),w=3600,asp=1.5,L=['Namibia','Angola','Botswana','Zambia','Zimbabwe','South Africa','Mozambique']),
 kanada=dict(c0=(-96,60),w=7200,asp=1.25,L=['Canada'],S=[]),
 kanada2=dict(c0=(-77.5,44.6),w=1900,asp=1.5,L=['Canada'],S=[]),
 aegypten=dict(c0=(30.6,26.6),w=1900,asp=1.6,L=['Egypt']),
 seen=dict(c0=(-83.05,42.9),w=2300,asp=1.5,L=['Canada'],S=['Michigan','Ohio']),
 atlantik=dict(c0=(-40,39),w=9200,asp=1.1,L=['Morocco'],S=['Maine','Florida','North Carolina']),
 westen=dict(c0=(-118.24,37.2),w=2100,asp=1.6,L=[],S=['California','Nevada']),
)
_S=None
def seen(A,c0,w,ow,oh):
    """Grosse Seen im gleichen leuchtenden Blau wie das Meer"""
    global _S
    if _S is None: _S=[q for lv,ar,q in gshhs('gshhs',-180,180,-40,72,lev=(2,)) if ar>1500]+[q*[1,1] for lv,ar,q in gshhs('gshhs',-130,-60,40,66,lev=(3,)) if ar>150 and 0]
    m=np.zeros((oh,ow),'u1'); s=ow/w
    for q in _S:
        if abs((q[:,0].mean()-c0[0]+180)%360-180)>70: continue
        z=geo.laea(q,*c0)*s+[ow/2,oh/2]
        if z[:,0].max()<0 or z[:,0].min()>ow or z[:,1].max()<0 or z[:,1].min()>oh: continue
        cv2.fillPoly(m,[np.round(z).astype('i4')],255)
    if not m.any(): return A
    k=cv2.GaussianBlur(m,(0,0),1.6).astype('f4')[...,None]/255; d=cv2.distanceTransform(m,cv2.DIST_L2,5)[...,None]; f=ow/3600*3600/w
    wat=np.array([118,74,20],'f4')+np.array([120,110,30],'f4')*np.exp(-d/(14*f))*.6
    return np.clip(A*(1-k)+wat*k,0,255).astype('u1')
def machen(n):
    k=K[n]; c0=k['c0'];w=k['w'];ow=k.get('px',3600);oh=int(ow*k['asp']); A,_=v3.raster(c0,(0,0),w,ow,oh); A=seen(A,c0,w,ow,oh); cv2.imwrite(Z+n+'.jpg',A,[1,92]); e=20/w; W=v3.world(); D={}
    rah=box(-10.5,-10.5*k['asp'],10.5,10.5*k['asp'])
    def rein(rs,tol=.012):
        o=[]
        for r in rs:
            if len(r)<4: continue
            z=geo.laea(np.asarray(r),*c0)*e
            if np.abs(np.diff(z,axis=0)).max()>12: continue
            g=Polygon(z).buffer(0).intersection(rah).simplify(tol)
            for p in geo.polys(g):
                if p.area>.0025: o.append([[round(float(a),3),round(float(b),3)] for a,b in p.exterior.coords])
        return sorted(o,key=lambda q:-Polygon(q).area)
    for m in k['L']: D[m]=rein(W[m])
    for m in k.get('S',[]): D[m]=rein(usa()[m])
    if n=='namibia':
        D['Arm']=rein([np.array(p.exterior.coords) for p in geo.polys(Polygon(max(W['Namibia'],key=len)).buffer(0).intersection(box(20.98,-18.6,26,-17))) if p.area>.5],.003)
    json.dump(dict(c0=c0,w=w,asp=k['asp'],L=D),open(Z+n+'.json','w')); print(n,{a:(len(b),sum(map(len,b))) for a,b in D.items()})
def detroit():
    """Nahaufnahme: Wasser aus GSHHS (volle Aufloesung), Land als gemaltes Spielzeugrelief"""
    c0=(-83.05,42.33);w=44.;ow=3600;oh=5400;s=ow/w
    wa=[q for lv,ar,q in gshhs('gshhs',-84,-82,41.5,43,lev=(2,))]; isl=[q for lv,ar,q in gshhs('gshhs',-84,-82,41.5,43,lev=(3,))]
    P=lambda q:np.round(geo.laea(q,*c0)*s+[ow/2,oh/2]).astype('i4'); m=np.zeros((oh,ow),'u1')
    for q in wa: cv2.fillPoly(m,[P(q)],255)
    for q in isl: cv2.fillPoly(m,[P(q)],0)
    m=cv2.GaussianBlur(m,(0,0),9); sea=np.clip((m.astype('f4')-118)/20,0,1)[...,None]; h=(sea[...,0]>.5).astype('u1'); dl=cv2.distanceTransform(1-h,cv2.DIST_L2,5); dw=cv2.distanceTransform(h,cv2.DIST_L2,5)
    r=np.random.default_rng(4); nz=sum(cv2.resize(r.random((oh//q+1,ow//q+1)).astype('f4'),(ow,oh),interpolation=cv2.INTER_CUBIC)*a for q,a in((400,.5),(120,.3),(30,.2)))
    land=np.array([88,150,112],'f4')+(nz[...,None]-.5)*np.array([40,60,50],'f4'); land+=np.array([70,80,90],'f4')*np.exp(-dl/14)[...,None]
    wat=np.array([150,96,26],'f4')*(.95+.25*(nz[...,None]-.5))+np.array([90,100,40],'f4')*np.exp(-dw/22)[...,None]
    # Strassenraster
    yy,xx=np.mgrid[0:oh,0:ow].astype('f4'); a=math.radians(28); u=xx*math.cos(a)+yy*math.sin(a);v=-xx*math.sin(a)+yy*math.cos(a); st=np.minimum(np.abs((u%130)-65),np.abs((v%90)-45)); sm=np.clip(1-st/3.2,0,1)[...,None]*np.clip((dl[...,None]-20)/20,0,1)*.45; land=land*(1-sm)+np.array([205,215,220],'f4')*sm
    cv2.imwrite(Z+'detroit.jpg',np.clip(land*(1-sea)+wat*sea,0,255).astype('u1'),[1,92])
    cs,_=cv2.findContours((cv2.resize(h,(ow//2,oh//2))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); R=[]
    json.dump(dict(c0=c0,w=w,asp=1.5,L={}),open(Z+'detroit.json','w'))
    # Flussmitte: je Spalte Mitte des Wassers unter Detroit
    print('detroit', sea.mean())
def grenzen():
    """Grenze USA/Kanada bei Detroit: grob (Karte seen) und als Flussmitte (Karte detroit)"""
    from skimage.graph import route_through_array
    W=v3.world(); k=json.load(open(Z+'seen.json')); e=20/k['w']; us=unary_union([Polygon(q).buffer(0) for q in W['United States of America'] if len(q)>300]); ca=unary_union([Polygon(q).buffer(0) for q in W['Canada'] if len(q)>300])
    from shapely.ops import linemerge
    g=ca.boundary.intersection(us.buffer(.002)).intersection(box(-95.2,41,-66,50)); g=linemerge([q for q in g.geoms if q.geom_type=='LineString']) if hasattr(g,'geoms') else g; L=sorted((g.geoms if hasattr(g,'geoms') else [g]),key=lambda q:-q.length)[:12]; k['grenze']=[np.round(geo.laea(np.array(q.coords),*k['c0'])*e,3).tolist() for q in L]; print([round(q.length,2) for q in L]); json.dump(k,open(Z+'seen.json','w'))
    im=cv2.imread(Z+'detroit.jpg'); im=cv2.resize(im,(900,1350),interpolation=cv2.INTER_AREA).astype('f4'); m=((im[...,0]-im[...,1])>12).astype('u1'); d=cv2.distanceTransform(m,cv2.DIST_L2,5); cost=np.where(m>0,1+60/(1+d)**1.5,4000)
    c0=(-83.05,42.33); px=lambda lo,la:tuple(np.clip((geo.laea(np.array([[lo,la]]),*c0)[0]*900/44+[450,675])[::-1],0,[1349,899]).astype(int)); pt=[px(-82.80,42.42),px(-82.985,42.337),px(-83.13,42.215),px(-83.125,42.12),px(-83.12,42.05)]; R=[]
    for a,b in zip(pt,pt[1:]): R+=route_through_array(cost,a,b,fully_connected=True,geometric=True)[0]
    p=np.array(R,float)[:,::-1]; k1=np.ones(25)/25; q=np.stack([np.convolve(np.pad(p[:,i],12,'edge'),k1,'valid') for i in(0,1)],1)[::12]; j=json.load(open(Z+'detroit.json')); j['grenze']=np.round((q-[450,675])*20/900,3).tolist(); json.dump(j,open(Z+'detroit.json','w')); print('fluss',len(q))
def nil():
    k=json.load(open(Z+'aegypten.json')); e=20/k['w']; R=[q for _,_,q in gshhs('rivers',29,34,21.5,31.7,minn=30)]; 
    out=[(len(q),q) for q in R]; L=[[[round(float(a),3),round(float(b),3)] for a,b in geo.laea(q,*k['c0'])*e][::4] for n,q in sorted(out,key=lambda t:-t[0])[:40]]
    print([(len(q),q[:,0].min().round(1),q[:,0].max().round(1),q[:,1].min().round(1),q[:,1].max().round(1)) for q in R][:40]); k['nil']=L; json.dump(k,open(Z+'aegypten.json','w'))
if __name__=='__main__':
    for n in sys.argv[1:] or list(K)+['detroit','nil','grenzen']: {'detroit':detroit,'nil':nil,'grenzen':grenzen}.get(n,lambda:machen(n))()
