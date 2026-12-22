import sys,random; import cv2; from lib import *; import geo, v2
from v2 import FN,SHOW,Z,MI,BI,fflag,path,fin,ring,LV,LC,Q_,A_,T0,DUR,CY
from shapely.geometry import Polygon,Point
TX='/home/claude/tex/mpl_toolkits/basemap_data/'; TEX=REL=None; G=None
def ring_x(q):
    """Laengen eines Rings; Ringe ueber die Datumsgrenze (Russland, Fidschi) werden abgewickelt und zweimal gezeichnet"""
    if np.ptp(q[:,0])<350 or q[:,1].mean()<-60: return [q[:,0]]
    x=np.where(q[:,0]<0,q[:,0]+360,q[:,0]); return [x,x-360]
def tex():
    global TEX,REL
    if TEX is None:
        f='/home/claude/tex/tx7.npz'
        if not os.path.exists(f):
            s=cv2.imread(TX+'shadedrelief.jpg'); L=cv2.cvtColor(s,6).astype('f4'); lo=cv2.GaussianBlur(L,(0,0),22); R=np.clip(L/np.maximum(lo,20),.45,1.5).astype('f4'); del L,lo
            sea=np.full((5400,10800),255,'u1'); [cv2.fillPoly(sea,[np.round(np.stack([(x+180)*30,(90-q[:,1])*30],1)).astype('i4')],0) for r_ in geo.load('10m').values() for q in r_ if len(q)>3 for x in ring_x(q)]; sea[5060:]=0
            ds=cv2.distanceTransform((sea>128).astype('u1'),cv2.DIST_L2,5); sea=cv2.GaussianBlur((sea/255).astype('f4'),(0,0),1.2)
            b=cv2.resize(cv2.imread(TX+'bmng.jpg'),(10800,5400),interpolation=cv2.INTER_CUBIC); e=cv2.GaussianBlur(cv2.resize(cv2.imread(TX+'etopo1.jpg',0),(10800,5400),interpolation=cv2.INTER_CUBIC),(0,0),1.5); T=np.empty((5400,10800,3),'u1'); A=lambda *x:np.array(x,'f4')
            for y in range(0,5400,300):
                k=slice(y,y+300); r=R[k][...,None]; q=sea[k][...,None]; d=e[k][...,None].astype('f4')/255; land=b[k].astype('f4')*1.25+18; g=land.mean(2,keepdims=True); land=(g+(land-g)*1.25)*r**1.5; land=np.clip(land*.8+s[k].astype('f4')*.22,0,255); g=land.mean(2,keepdims=True); land=(g+(land-g)*1.18)*1.05+A(-6,2,7)
                c1=np.exp(-ds[k]/3.2)[...,None]; c2=np.exp(-ds[k]/16.)[...,None]; wat=(A(92,54,16)*(.45+d)+A(26,22,4)*d)*1.06+A(150,128,24)*c2*.42+A(205,190,90)*c1*.42; T[k]=np.clip(land*(1-q)+wat*q,0,255)
            R=np.where(sea>.5,1,R); np.savez(f,T=T,R=np.clip(R*128,0,255).astype('u1')); del b,e,ds,sea,s
        z=np.load(f); TEX,REL=z['T'],z['R']
    return TEX,REL
def world():
    global G
    if G is None:
        G=geo.load('10m'); p=Point(34.3,45.2); c=[q for q in G['Russia'] if len(q)>3 and np.ptp(q[:,0])<20 and Polygon(q).buffer(0).contains(p)]; G['Russia']=[x for x in G['Russia'] if not any(x is q for q in c)]; G['Ukraine']=G['Ukraine']+c
        G={m:[q for q in r if len(q)>=4] for m,r in G.items()}; v2.G=G
    return G
def raster(c0,ctr,w,ow,oh):
    """Satellitenbild in Laea um c0, Ausschnitt Breite w km um ctr"""
    T,R=tex(); s=w/ow; X,Y=np.meshgrid(ctr[0]+(np.arange(ow)-ow/2)*s,ctr[1]+(np.arange(oh)-oh/2)*s); rho=np.sqrt(X*X+Y*Y)+1e-6; cc=2*np.arcsin(np.clip(rho/2/6371,0,1)); f0=math.radians(c0[1]); y=-Y
    la=np.arcsin(np.clip(np.cos(cc)*math.sin(f0)+y*np.sin(cc)*math.cos(f0)/rho,-1,1)); lo=math.radians(c0[0])+np.arctan2(X*np.sin(cc),rho*math.cos(f0)*np.cos(cc)-y*math.sin(f0)*np.sin(cc))
    u=((np.degrees(lo)+180)%360)*30-.5; v=(90-np.degrees(la))*30-.5; u=u.astype('f4'); v=v.astype('f4')
    return cv2.remap(T,u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP),cv2.remap(R,u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
def surf(a):
    if a.ndim==2: a=np.repeat(a[...,None],3,2)
    b=np.dstack([a,np.full(a.shape[:2],255,'u1')]); b=np.ascontiguousarray(b); s=C.ImageSurface(C.FORMAT_ARGB32,b.shape[1],b.shape[0],data=memoryview(b.reshape(-1)).cast('B') if False else bytearray(b.tobytes()),stride=b.shape[1]*4); return s
_MN=None
def micro(B,w,ctr):
    global _MN
    k=np.clip((1100-w)/800,0,1)
    if k<=0: return B
    if _MN is None:
        r=np.random.default_rng(8); n=np.zeros((1024,1024),'f4')
        for sc,a in ((32,1),(16,.7),(8,.5),(4,.35)): q=r.random((1024//sc,1024//sc)).astype('f4'); q=np.pad(q,2,mode='wrap'); n+=cv2.resize(q,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)[2*sc:2*sc+1024,2*sc:2*sc+1024]*a
        gx=cv2.Sobel(n,5,1,0)+cv2.Sobel(n,5,0,1); _MN=np.clip(gx/gx.std(),-2.5,2.5)
    km=w/W; X=((np.arange(W)-W/2)*km+ctr[0])*3.2; Y=((np.arange(H)-CY)*km+ctr[1])*3.2; m=_MN[np.ix_(np.mod(Y,1024).astype(int),np.mod(X,1024).astype(int))] if km*3.2>=1 else cv2.remap(_MN,np.tile(np.mod(X,1023).astype('f4'),(H,1)),np.tile(np.mod(Y,1023).astype('f4')[:,None],(1,W)),cv2.INTER_LINEAR)
    return np.clip(B.astype('f4')*(1-.10*k*m),0,255).astype('u1')
class View:
    def __init__(s,n,wmax,wmin,maxd=700,ow=1500,cy=CY,hh=H):
        w=world(); g,c0=geo.shape(w[n],maxd); a,b,c_,d=g.bounds; s.n=n; s.ctr=((a+c_)/2,(b+d)/2); s.need=max((c_-a)/.78,(d-b)/.66); s.c0=c0; s.big=max(geo.polys(g),key=lambda p:p.area); s.rep=s.big.representative_point().coords[0]; s.g=g; s.cy=cy; s.P=[]; W1=s.need*wmax*1.06
        ex=W1; s.L=[]
        for m,r in w.items():
            if m=='Antarctica': continue
            ps=[]
            for q in r:
                if len(q)<4: continue
                la,lo=math.radians(q[:,1].mean()),math.radians(q[:,0].mean()-c0[0]); f0=math.radians(c0[1])
                if math.sin(f0)*math.sin(la)+math.cos(f0)*math.cos(la)*math.cos(lo)<-.1: continue
                z=geo.laea(q,*c0)
                if z[:,0].max()<s.ctr[0]-ex or z[:,0].min()>s.ctr[0]+ex or z[:,1].max()<s.ctr[1]-ex*1.3 or z[:,1].min()>s.ctr[1]+ex*1.3: continue
                if np.abs(np.diff(z,axis=0)).max()>4000: continue
                ps.append(z)
            if ps: s.L.append((m,ps))
        s.L.sort(key=lambda x:x[0]==n)
        w_=W1; asp=1.9
        while True:
            s.P.append((w_,)); 
            if w_/2.2<s.need*wmin: break
            w_/=2.2
        s.asp=asp; s.ow=ow; s.R={}
    def ras(s,j,ctr):
        # grobe Stufe zentriert auf Land, feine Stufen auf Startpunkt
        if j not in s.R:
            w=s.P[j][0]*1.12; c=(ctr[0],ctr[1]+ (H/2-s.cy)/W*s.P[j][0]*0); s.R[j]=(w,c,*raster(s.c0,c,w,s.ow,int(s.ow*s.asp)))
        return s.R[j]
    def bg(s,w,ctr,p):
        """liefert Satellit + Relief als Surface fuer Kamera"""
        for j in range(len(s.P)-1,-1,-1):
            rw,rc,A,B=s.ras(j,p if j else s.ctr)
            ok=abs(ctr[0]-rc[0])+w/2<=rw/2 and ctr[1]-s.cy/W*w>=rc[1]-rw*s.asp/2 and ctr[1]+(H-s.cy)/W*w<=rc[1]+rw*s.asp/2
            if ok or j==0: break
        k=(rw/s.ow)*(W/w); tx=W/2+(rc[0]-ctr[0])*W/w-k*s.ow/2; ty=s.cy+(rc[1]-ctr[1])*W/w-k*A.shape[0]/2; M=np.float32([[k,0,tx],[0,k,ty]])
        f=cv2.INTER_LINEAR; return cv2.warpAffine(A,M,(W,H),flags=f,borderMode=cv2.BORDER_REPLICATE),cv2.warpAffine(B,M,(W,H),flags=f,borderMode=cv2.BORDER_REPLICATE)
_g=np.exp(-(((np.arange(W)-W/2)/(W*.75))**2))[None]*np.exp(-(((np.arange(H)-CY)/(H*.52))**2))[:,None]; VIG=(.30+.72*_g)[...,None].astype('f4')
def pts(z,ctr,f,cy):
    X=W/2+(z[:,0]-ctr[0])*f; Y=cy+(z[:,1]-ctr[1])*f
    if X.max()<-60 or X.min()>W+60 or Y.max()<-60 or Y.min()>H+60: return None
    e=max(np.ptp(X),np.ptp(Y)); k=max(1,int(len(X)/max(60,e*1.1))); return np.stack([X[::k],Y[::k]],1)
def shadow(Q,dx,dy,bl,al,c,glow=None):
    q=4; m=np.zeros((H//q,W//q),'u1'); cv2.fillPoly(m,[np.round((np.clip(z,-3000,5000)+[dx,dy])/q).astype('i4') for z in Q],255); m=cv2.GaussianBlur(m,(0,0),bl/q); a=np.zeros((*m.shape,4),'u1'); a[...,3]=(m*al).astype('u1')
    if glow is not None:
        for i in range(3): a[...,i]=(a[...,3]*glow[2-i]).astype('u1')
    s=C.ImageSurface(C.FORMAT_ARGB32,m.shape[1],m.shape[0],data=bytearray(a.tobytes()),stride=m.shape[1]*4); c.save(); c.scale(q,q); c.set_source_surface(s,0,0); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint(); c.restore()
def cover(c,code,bb,a=1): v2.fillflag(c,code,bb,a)
def mult(c,s,al=1,op=C.OPERATOR_MULTIPLY,x=0,y=0,k=1):
    c.save(); c.set_operator(op); c.translate(x,y); c.scale(k,k); c.set_source_surface(s,0,0); c.paint_with_alpha(al); c.restore()
def relsurf(B,g=1.0,base=1.0):
    a=np.clip(((B.astype('f4')/128)**g)*base*215,0,255).astype('u1'); return surf(a)
def allp(c,Q):
    c.new_path()
    for z in Q: path(c,z)
def raised(c,Q,code,rel,lift,t,col=None,aflag=1,sweep=None):
    """erhabenes Land: Schatten, Kante, Flagge/Gold, Relief, Lichtkante"""
    h=int(24*lift); main=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); bb=(main[:,0].min(),main[:,1].min(),main[:,0].max(),main[:,1].max())
    shadow(Q,10+16*lift,18+34*lift,16+22*lift,.85,c)
    for j in range(h,0,-2):
        c.save(); c.translate(0,j-h*.5); allp(c,Q); u=j/max(1,h); c.set_source_rgb(.62-.34*u,.42-.25*u,.10-.05*u); c.fill(); c.restore()
    c.save(); c.translate(0,-h*.5); allp(c,Q); c.set_line_join(C.LINE_JOIN_ROUND)
    if col: c.set_source_rgb(*col); c.fill_preserve()
    c.save(); c.clip()
    if code and aflag>0: cover(c,code,bb,aflag)
    if rel is not None: mult(c,rel,.80)
    g=C.LinearGradient(bb[0],bb[1],bb[2],bb[3]); g.add_color_stop_rgba(0,1,1,1,.26); g.add_color_stop_rgba(.45,1,1,1,0); g.add_color_stop_rgba(1,0,0,.05,.30); c.set_source(g); c.paint()
    if sweep is not None and 0<sweep<1:
        L=(bb[2]-bb[0])+(bb[3]-bb[1]); p=bb[0]-L*.3+L*1.5*sweep; g=C.LinearGradient(p,bb[1],p+L*.22,bb[1]+L*.12); g.add_color_stop_rgba(0,1,1,1,0); g.add_color_stop_rgba(.5,1,1,1,.55); g.add_color_stop_rgba(1,1,1,1,0); c.set_source(g); c.paint()
    c.restore(); allp(c,Q); c.set_source_rgba(1,.97,.86,.95); c.set_line_width(4.5); c.stroke(); c.restore(); return bb
def sparks(c,x,y,u,seed,n=46):
    if not 0<u<1.1: return
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(0,2*math.pi); v=r.uniform(260,980); s=r.uniform(4,11); e=1-math.exp(-3*u); X=x+math.cos(a)*v*e*.62; Y=y+math.sin(a)*v*e*.62+260*u*u; al=max(0,1-u/1.1)
        c.new_path(); c.arc(X,Y,s*(1-.5*u),0,7); c.set_source_rgba(*r.choice([GOLD,(1,.93,.7),(1,1,1)]),al); c.fill()
def soft(c,s,x,y,size,col=WHITE,serif=True,maxw=None):
    if maxw:
        while tw(c,s,size,serif)>maxw: size-=2
    for d,a in ((14,.10),(9,.16),(5,.25)): font(c,serif,size); w=c.text_extents(s)[4]; c.move_to(x-w/2,y+5); c.text_path(s); c.set_source_rgba(0,.01,.05,a); c.set_line_width(d*2); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    text(c,s,x,y,size,col,serif)
def head(c,title,sub,subcol,end):
    soft(c,title,W/2,240,96 if not end else 88,WHITE,maxw=W-90); w=tw(c,sub,44,False)+64; rr(c,W/2-w/2,272,w,70,35); c.set_source_rgba(.02,.05,.13,.72); c.fill_preserve(); c.set_source_rgba(*subcol,.9); c.set_line_width(3); c.stroke(); text(c,sub,W/2,323,44,subcol,False)
def dots(c,codes,done,i):
    for j in range(3):
        x=W/2+(j-1)*122; y=415; c.new_path()
        c.arc(x,y,42,0,7); c.set_source_rgba(.02,.05,.13,.75); c.fill_preserve(); c.set_source_rgb(*(GOLD if j<=i else (.6,.67,.8))); c.set_line_width(4); c.stroke()
        if j<done and codes[j]: sprite(c,flag(codes[j],82),x,y)
        elif j<done: c.new_path(); c.arc(x,y,40,0,7); c.set_source_rgb(*GREEN); c.fill(); text(c,'✓',x,y+15,42,WHITE,False)
        else: text(c,str(j+1),x,y+15,42,WHITE if j==i else (.75,.8,.9),False)
def name(c,s,code,x,y,q,size=92):
    c.save(); c.translate(x,y); k=max(.01,back(q)); c.scale(k,k); w=tw(c,s,size); 
    while w>760: size-=4; w=tw(c,s,size)
    f=size*1.35; tot=w+f+size*1.1; h=size*1.75
    for d,a in ((26,.10),(16,.16),(8,.22)): rr(c,-tot/2-d/2,-h/2-d/2+12,tot+d,h+d,h*.35); c.set_source_rgba(0,0,.04,a); c.fill()
    rr(c,-tot/2,-h/2,tot,h,h*.32); g=C.LinearGradient(0,-h/2,0,h/2); g.add_color_stop_rgb(0,1,1,1); g.add_color_stop_rgb(1,.87,.90,.96); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); sprite(c,flag(code,int(size*1.15)),-tot/2+size*.45+size*.575,0); text(c,s,-tot/2+size*.55+f,size*.35,size,(.04,.08,.18),align=-1); c.restore()
def grade(A,k=1): return (A.astype('f4')*VIG*k).clip(0,255).astype('u1')
TOP=C.LinearGradient(0,0,0,560); TOP.add_color_stop_rgba(0,.01,.02,.07,.90); TOP.add_color_stop_rgba(.6,.01,.02,.07,.55); TOP.add_color_stop_rgba(1,.01,.02,.07,0)
def mapquiz(k,names,mode,hook,o,stills=None):
    sc=[View(n,2.25 if mode=='miss' else 1.32,1.7 if mode=='miss' else .17) for n in names]; codes=[FN[n] for n in names]; rnd=random.Random(k); st=[]
    for s in sc: co=np.array(s.big.exterior.coords); st.append(co[rnd.randrange(len(co))])
    ev=[(0,'boom',.5)]
    for i in range(3):
        a=T0[i]+Q_[i]; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8),(a,'boom',.6)]
    def cam(i,u):
        s=sc[i]
        if mode=='miss': return s.need*(2.12-.22*min(1,u/Q_[i])-(.42*back((u-Q_[i])/.5) if u>Q_[i] else 0)),s.ctr
        e=min(1,u/(Q_[i]-.15)); e=e*e*(3-2*e); w0=s.need*.17; w1=s.need*1.30; w=w0*(w1/w0)**e; q=(w-w0)/(w1-w0); p=st[i]
        if u>Q_[i]: w=w1*(1-.10*back((u-Q_[i])/.5))
        return w,(p[0]+(s.ctr[0]-p[0])*q,p[1]+(s.ctr[1]-p[1])*q)
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_[i]; s=sc[i]; w,ctr=cam(i,u); f=W/w; A,B=s.bg(w,ctr,st[i]); c.set_source_surface(surf(grade(A,1 if rev<=0 else 1-.35*ease(rev/.4))),0,0); c.paint(); rel=relsurf(micro(B,w,ctr),1.5); QQ=[]
        for m,ps in s.L:
            Q=[q for q in (pts(z,ctr,f,CY) for z in ps) if q is not None and len(q)>2]
            if not Q: continue
            if m==s.n: QQ=Q; continue
            code=FN.get(m)
            if mode=='miss' and code:
                main=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); bb=(main[:,0].min(),main[:,1].min(),main[:,0].max(),main[:,1].max()); c.save(); allp(c,Q); c.clip(); cover(c,code,bb,.86); mult(c,rel,.85); c.set_source_rgba(.02,.04,.12,.16 if rev<=0 else .42); c.paint(); c.restore()
            allp(c,Q); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(0,0,.05,.35); c.set_line_width(6); c.stroke_preserve(); c.set_source_rgba(1,1,1,.72); c.set_line_width(2.2); c.stroke()
        if QQ:
            if rev>0: raised(c,QQ,codes[i],rel,back(rev/.4),t,GOLD,ease(rev/.18),(rev-.25)/.75)
            elif mode=='zoom':
                pu=.5+.5*math.sin(u*6); shadow(QQ,0,0,30,.55+.2*pu,c,GOLD); raised(c,QQ,None,rel,.35,t,(1,.80,.26))
            else:
                shadow(QQ,0,0,26,.75+.25*math.sin(u*6),c,GOLD); allp(c,QQ); c.set_source_rgb(.015,.02,.06); c.fill(); c.save(); allp(c,QQ); c.clip(); allp(c,QQ); c.set_source_rgba(0,0,0,.9); c.set_line_width(34); c.stroke(); g=C.RadialGradient(W/2,CY,10,W/2,CY,420); g.add_color_stop_rgba(0,.16,.22,.42,.8); g.add_color_stop_rgba(1,.02,.03,.08,0); c.set_source(g); c.paint(); c.restore(); allp(c,QQ); c.set_source_rgb(*GOLD); c.set_line_width(7); c.stroke()
                x=W/2+(s.rep[0]-ctr[0])*f; y=CY+(s.rep[1]-ctr[1])*f; soft(c,'?',x,y+58,170*(1+.10*math.sin(u*6)),GOLD)
        if rev>0: sparks(c,W/2,CY,rev,i)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); end=i==2 and rev>1.25
        head(c,'How many did you get?' if end else hook,'0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',GOLD if end else LC[i],end); dots(c,codes,i+(rev>0),i)
        if rev<=0: ring(c,W/2,1390,1-u/Q_[i],max(1,min(4,int(math.ceil(Q_[i]-u-.0001)))),r=96)
        else: name(c,SHOW.get(names[i],names[i]),codes[i],W/2,1395,rev/.35)
        if end: v2.brand(c,1600)
        if 0<rev<.16: c.set_source_rgba(1,.97,.85,.55*(1-rev/.16)); c.paint()
    fin(f'{o}/{k}.mp4',DUR,frame,ev,T0[2]+Q_[2],'6' if mode=='zoom' else '8',k,stills)
def bigger(k,pairs,o,stills=None):
    S=[];
    MD=lambda n:300 if n in('Norway','Spain','Ecuador','France','New Zealand','Portugal') else 1500
    for a,b in pairs:
        r=[]
        for n in (a,b): v=View(n,1.6,1.3,MD(n),ow=1300); r.append((n,v,v.g.area))
        ra=max(r[0][2],r[1][2])/min(r[0][2],r[1][2]); assert ra>1.07,(a,b,ra); S.append((r,ra))
    ev=[(0,'boom',.5)]; YC=[690,1180]; MID=932; HX=W/2-150
    for i in range(3):
        a=T0[i]+Q_[i]; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'boom',.6),(a+.35,'ding',.8)]
    BG={}
    def half(i,h_,hh):
        if (i,h_) not in BG:
            n,v,_=S[i][0][h_]; A,B=raster(v.c0,v.ctr,v.need*2.6,W,H); A=cv2.GaussianBlur(A,(0,0),3); BG[(i,h_)]=A
        return BG[(i,h_)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_[i]; r,ra=S[i]; win=int(r[1][2]>r[0][2]); e=back(rev/.55) if rev>0 else 0
        for h_ in (0,1):
            A=half(i,h_,0); z=1.04+.05*u/6; M=np.float32([[z*1.3,0,HX-z*1.3*W/2],[0,z*1.3,YC[h_]-z*1.3*H/2]]); a=cv2.warpAffine(A,M,(W,H),borderMode=cv2.BORDER_REPLICATE); y0,y1=(0,MID) if h_==0 else (MID,H); p=a[y0:y1].astype('f4')*.85
            tint=np.array([(150,80,20),(110,30,110)][h_],'f4'); on=rev>.25
            if on: tint=np.array((60,150,30) if win==h_ else (40,30,30),'f4'); p*=1.0 if win==h_ else .5
            p=p*.74+tint*.24; fl=cv2.flip(p,1) if False else p; c.save(); c.rectangle(0,y0,W,y1-y0); c.clip(); c.set_source_surface(surf(np.ascontiguousarray(p.clip(0,255).astype('u1'))),0,y0); c.paint(); c.restore()
        g=C.LinearGradient(0,1330,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.6,.01,.02,.07,.85); g.add_color_stop_rgba(1,.01,.02,.07,.95); c.set_source(g); c.rectangle(0,1330,W,H-1330); c.fill()
        g=C.LinearGradient(0,0,W,0); g.add_color_stop_rgba(0,1,.8,.3,0); g.add_color_stop_rgba(.5,1,.8,.3,1); g.add_color_stop_rgba(1,1,.8,.3,0); c.set_source(g); c.rectangle(0,MID-3,W,6); c.fill()
        ext=[max((x[1].g.bounds[2]-x[1].g.bounds[0])/650,(x[1].g.bounds[3]-x[1].g.bounds[1])/425) for x in r]; tr=max(ext)
        for h_ in (0,1):
            n,v,ar=r[h_]; f0=1/ext[h_]; f=(f0+(1/tr-f0)*e)*min(1,.86+.14*back(u/.35))*(1+.012*math.sin(u*4+h_)); a_,b_,c2,d_=v.g.bounds; mx,my=(a_+c2)/2,(b_+d_)/2; Q=[]
            for p in geo.polys(v.g):
                z=np.array(p.exterior.coords)
                if max(np.ptp(z[:,0]),np.ptp(z[:,1]))*f<3: continue
                kk=max(1,int(len(z)/900)); z=z[::kk]
                if len(z)>3: Q.append(np.stack([HX+(z[:,0]-mx)*f,YC[h_]+(z[:,1]-my)*f],1))
            key=(i,h_,'r')
            if key not in BG: BG[key]=raster(v.c0,(mx,my),v.need*1.5,900,900)[1]
            B=BG[key]; k_=(v.need*1.5/900)*f; M=np.float32([[k_,0,HX-k_*450],[0,k_,YC[h_]-k_*450]]); rel=relsurf(cv2.warpAffine(B,M,(W,H),borderValue=128),1.5)
            if rev>.25 and win==h_: shadow(Q,0,0,34,.9,c,GOLD)
            raised(c,Q,FN[n],rel,.55+(.45*back((rev-.2)/.4) if rev>.2 and win==h_ else 0),t,(.5,.5,.5),1,(rev-.4)/.7 if win==h_ else None)
            s_=f'{ar/1e6:.2f}M km²' if ar>=1e6 else f'{round(ar/1e3/5)*5:.0f}k km²'; x=W-215; y=YC[h_]; soft(c,SHOW.get(n,n),x,y-6,66,WHITE,maxw=370)
            if rev>.25: soft(c,s_,x,y+64,46,GOLD if win==h_ else (.85,.88,.94),False)
        if rev>.25: sparks(c,HX,YC[win],rev-.25,i,36)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); end=i==2 and rev>1.45
        head(c,'How many did you get?' if end else 'Which is BIGGER?','0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',GOLD if end else LC[i],end); dots(c,[None]*3,i+(rev>0),i)
        if rev<=0: ring(c,W-215,MID,1-u/Q_[i],max(1,min(4,int(math.ceil(Q_[i]-u-.0001)))),r=88)
        else: pill(c,f'{ra:.1f}x bigger' if ra>=1.25 else f'{round((ra-1)*100)}% bigger',W-250,MID,60,bg=GOLD,sc=back((rev-.25)/.3))
        if end: v2.brand(c,1600)
    fin(f'{o}/{k}.mp4',DUR,frame,ev,T0[2]+Q_[2],'1',k,stills)
if __name__=='__main__':
    st=('-s' in sys.argv) or None; o='/home/claude/prod/v3'; os.makedirs(o,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']:
        ss=st and ([.05,2.2,5.2,9.6,16.9,DUR-.6])
        if k[0]=='z': mapquiz(k,Z[k],'zoom','Name it before it zooms out!',o,ss)
        elif k[0]=='m': mapquiz(k,MI[k],'miss','Which country is MISSING?',o,ss)
        else: bigger(k,BI[k],o,ss)
