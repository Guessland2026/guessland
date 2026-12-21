import sys,random; import v3; from v3 import *
def lerp(a,b,u): return a+(b-a)*u
def sm(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lines(c,L,y,q,size=76,gap=92):
    for i,(s,col) in enumerate(L):
        a=ease((q-i*.12)/.35)
        if a<=0: continue
        c.push_group(); soft(c,s,W/2,y+i*gap+(1-a)*40,size,col,maxw=W-110); c.pop_group_to_source(); c.paint_with_alpha(a)
def src(c,s): text(c,s,W/2,1500,34,(.78,.84,.94),False,.9)
def bottom(c):
    g=C.LinearGradient(0,1080,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.35,.01,.02,.07,.80); g.add_color_stop_rgba(.7,.01,.02,.07,.985); g.add_color_stop_rgba(1,.01,.02,.07,1); c.set_source(g); c.rectangle(0,1080,W,H-1080); c.fill()
def topbar(c): c.set_source(TOP); c.rectangle(0,0,W,560); c.fill()
class Cam:
    """freie Kamera: Rasterstufen um c0"""
    def __init__(s,c0,ctr,ws): s.c0=c0; s.R=[(w*1.1,ctr,*raster(c0,ctr,w*1.1,1500,2850)) for w in ws]
    def at(s,w,ctr):
        for rw,rc,A,B in sorted(s.R,key=lambda r:r[0]):
            if abs(ctr[0]-rc[0])+w/2<=rw/2 and abs(ctr[1]-rc[1])+w*.98<=rw*.95: break
        k=(rw/1500)*(W/w); M=np.float32([[k,0,W/2+(rc[0]-ctr[0])*W/w-k*750],[0,k,CY+(rc[1]-ctr[1])*W/w-k*1425]]); return cv2.warpAffine(A,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
def noise(h,w,s,seed):
    r=np.random.default_rng(seed); o=np.zeros((h,w),'f4')
    for i in range(4): k=s/2**i; o+=cv2.resize(r.random((max(2,int(h/k)),max(2,int(w/k)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)/2**i
    return (o-o.min())/(o.max()-o.min())
def globe(lon,lat,R,cx,cy):
    T,_=v3.tex(); y0,y1,x0,x1=0,H,0,W; X=(np.arange(W)-cx)/R; Y=(cy-np.arange(H))/R; X,Y=np.meshgrid(X.astype('f4'),Y.astype('f4')); r2=X*X+Y*Y; in_=r2<1; Zz=np.sqrt(np.clip(1-r2,0,1)); f0=math.radians(lat); la=np.arcsin(np.clip(Y*math.cos(f0)+Zz*math.sin(f0),-1,1)); lo=math.radians(lon)+np.arctan2(X,Zz*math.cos(f0)-Y*math.sin(f0))
    u=(((np.degrees(lo)+180)%360)*30).astype('f4'); v=((90-np.degrees(la))*30).astype('f4'); A=cv2.remap(T,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype('f4'); li=np.clip(X*-.45+Y*.50+Zz*.74,0,1)[...,None]; A=A*(.12+1.15*li); rim=np.clip(1-Zz,0,1)[...,None]**3; A=A+rim*np.array([235,150,60],'f4')*(.25+.9*li); r=np.sqrt(r2); halo=np.where(in_,0,np.exp(-(r-1)*9))[...,None]*np.array([200,120,40],'f4')*.95
    e=np.clip((1-r)*R/1.5,0,1)[...,None]; return A*e+halo*(1-e)
_CL=None
def clouds(A,t,w,ctr,al=.55):
    """ziehende Wolken mit Schatten, nur bei weiter Sicht"""
    global _CL
    k=np.clip((w-2600)/3500,0,1)*al
    if k<=0: return A
    if _CL is None:
        n=noise(2048,2048,360,21)*.62+noise(2048,2048,90,22)*.38; m=noise(2048,2048,700,23); _CL=(np.clip((n-.50)*3.4,0,1)**1.3*np.clip((m-.38)*3,0,1)*255).astype('u1')
    s=2048/13000*w/W; tx=1024+ctr[0]*2048/13000+t*9; ty=1024+ctr[1]*2048/13000; M=np.float32([[s,0,tx-s*W/2],[0,s,ty-s*CY]]); f=lambda dx,dy: cv2.warpAffine(_CL,M+np.float32([[0,0,dx],[0,0,dy]]),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT).astype('f4')/255
    c=f(0,0)[...,None]*k; sh=cv2.GaussianBlur(f(-7,-9),(0,0),6)[...,None]*k; A=A.astype('f4')*(1-.42*sh); return A*(1-c)+np.array([250,246,240],'f4')*(VIG*.92+.05)*c
STARS=[(random.Random(i).uniform(0,W),random.Random(i+999).uniform(0,H),random.Random(i+77).uniform(.8,2.6)) for i in range(170)]
IN=1.7
def badge(c,a=1):
    c.push_group(); w=tw(c,'WHAT IF',38)+150; rr(c,W/2-w/2,66,w,62,31); c.set_source_rgb(*GOLD); c.fill(); text(c,'WHAT IF',W/2+26,110,38,(.05,.08,.18)); c.save(); c.translate(W/2-w/2+14,74); c.scale(.31,.31)
    if 'gl' not in v2._lg: v2._lg['gl']=pil2surf(Image.open(BR['gl']['logo']).convert('RGBA').resize((150,150),Image.LANCZOS))
    rr(c,0,0,150,150,40); c.clip(); c.set_source_surface(v2._lg['gl'],0,0); c.paint(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
def intro(c,t,L,lon,lat):
    """immer gleicher Anfang der Reihe: Erdkugel, goldenes WHAT IF, Thema"""
    z=ease(t/1.2); d=sm((t-1.3)/.4); R=430+40*z+2600*d**2; A=globe(lon-105*(1-z),lat*z,R,W/2,CY+30); c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint()
    for x,y,r in STARS:
        if (x-W/2)**2+(y-CY-30)**2>(R*1.12)**2: c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(1,1,1,.75); c.fill()
    c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); bottom(c); k=1+.35*(1-ease((t+.12)/.3)); c.push_group(); c.save(); c.translate(W/2,400); c.scale(k,k); c.translate(-W/2,-400); soft(c,'WHAT IF',W/2,430,232,GOLD,maxw=W-90); c.restore(); lines(c,L,1290,t-.22,92,104); c.pop_group_to_source(); c.paint_with_alpha(1-d); badge(c,d)
    if d>0: c.set_source_rgba(1,.95,.8,.5*math.sin(math.pi*d)); c.paint()
def serie(out,D_,frame,ev,T,mk,k,stills,L,lon,lat,skip=.9):
    o=IN-skip
    def fr(c,t):
        if t<IN: intro(c,t,L,lon,lat)
        else: frame(c,t-o); badge(c)
    e=[(0,'logo',1.6),(0,'boom',.8),(1.3,'whoosh',.8)]+[(a+o,b,g) for a,b,g in ev if a>.5]
    fin(out,D_+o,fr,e,T+o,mk,k,stills and [.02,.9]+[x+o for x in stills])
def city(st=None):
    v=View('France',7.6,1.0,300); cam=Cam(v.c0,v.ctr,[1700,3300,9200]); D_=27.6
    TT=[0,3.6,9.4,15.2,20.6,25.0]; P0=8.327e9; R1=math.sqrt(P0/44936/math.pi); R2=math.sqrt(P0/20755/math.pi); c1=(0.,-40.)
    # Stadt-Lichter
    n=900; r=np.random.default_rng(5); a=np.zeros((n,n),'f4'); yy,xx=np.mgrid[0:n,0:n]-n/2; d=np.sqrt(xx**2+yy**2)/(n/2); an=np.arctan2(yy,xx)
    for k in range(12): a=np.maximum(a,np.exp(-(np.abs(((an-k*np.pi/6+np.pi)%(2*np.pi))-np.pi)*d*n/2/1.4)**2)*.45)
    for q in (.30,.62): a=np.maximum(a,np.exp(-((d-q)*n/2/1.4)**2)*.5)
    dots_=(r.random((n,n))>.93)*r.random((n,n))**2*(.35+1.3*noise(n,n,120,4)); dots_=cv2.GaussianBlur(dots_.astype('f4'),(0,0),.8)*16; a=np.clip(np.maximum(a,dots_*(1.25-.75*d)),0,1); gl=cv2.GaussianBlur(a,(0,0),7)*1.5
    al=np.clip((1-d)*60,0,1); img=np.zeros((n,n,4),'f4'); base=np.array([44,24,14],'f4'); img[...,:3]=base+ (a[...,None]*np.array([150,220,255])+gl[...,None]*np.array([10,60,120])); img[...,3]=255; img=np.clip(img,0,255)*al[...,None]; CI=C.ImageSurface(C.FORMAT_ARGB32,n,n,data=bytearray(img.astype('u1').tobytes()),stride=n*4)
    rnd=random.Random(3); FL=[(rnd.uniform(-900,900),rnd.uniform(-1100,1100),rnd.uniform(0,1.4),rnd.uniform(3,7)) for _ in range(260)]
    ev=[(0,'boom',.5),(0,'whoosh',.6)]+[(t,'whoosh',.6) for t in TT[1:5]]+[(t+1.3,'ding',.7) for t in TT[1:4]]+[(TT[4]+.5,'boom',.6)]
    def cw(t):
        K=[(0,7600),(3.4,2300),(9.4,2150),(10.4,2250),(15.2,2150),(16.2,2100),(20.6,2150),(22.4,8300),(27.6,8800)]
        for (a,x),(b,y) in zip(K,K[1:]):
            if t<=b: return math.exp(lerp(math.log(x),math.log(y),sm((t-a)/(b-a))))
        return K[-1][1]
    def shape_(name,ctr,f,c,code,rel,q):
        Q=[z for z in (pts(z,ctr,f,CY) for m,ps in v.L if m==name for z in ps) if z is not None and len(z)>2]
        if Q and q>0: raised(c,Q,code,None,.5*back(q/.4),0,(.5,.5,.5),1,(q-.3)/.8)
    def frame(c,t):
        w=cw(t); f=W/w; u2=sm((t-9.4)/1); u3=sm((t-15.2)/1); u4=sm((t-20.6)/1.6); ctr=(lerp(lerp(c1[0],-230,u2),lerp(c1[0],330,u3)*(1-u4),u3),lerp(lerp(c1[1],-390,u2),-160*(1-u4),u3)); A=cam.at(w,ctr); A=clouds(A.astype('f4')*VIG,t,w,ctr); c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint()
        for m,ps in v.L:
            Q=[z for z in (pts(z,ctr,f,CY) for z in ps) if z is not None and len(z)>2]
            if Q: allp(c,Q); c.set_source_rgba(1,1,1,.55*(1-u4)); c.set_line_width(2.2); c.stroke()
        i=sum(t>=x for x in TT)-1; q=t-TT[i]
        if i==2: shape_('United Kingdom',ctr,f,c,'gb',None,q-.5)
        if i==3: shape_('Germany',ctr,f,c,'de',None,q-.5)
        g=back((t-3.7)/1.6) if t<TT[3] else 1; R=(R1*max(0,g) if t<TT[3] else lerp(R1,R2,ease((t-TT[3])/1.4)))*f
        x=W/2+(c1[0]-ctr[0])*f; y=CY+(c1[1]-ctr[1])*f
        if t<3.6:
            for (dx,dy,s,z) in FL:
                e=sm((t-s)/2.0)
                if 0<e<1: c.new_path(); c.arc(x+dx*(1-e),y+dy*(1-e),z,0,7); c.set_source_rgba(1,.85,.4,.9*min(1,e*6)); c.fill()
        if R>3:
            gr=C.RadialGradient(x,y,R*.8,x,y,R*1.45); gr.add_color_stop_rgba(0,1,.72,.2,.75); gr.add_color_stop_rgba(1,1,.6,.1,0); c.set_source(gr); c.arc(x,y,R*1.45,0,7); c.fill(); c.save(); c.translate(x,y); c.scale(R/450,R/450); c.set_source_surface(CI,-450,-450); c.paint(); c.restore(); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
        topbar(c); bottom(c)
        lines(c,[('What if 8.3 billion people',WHITE),('lived in ONE city?',GOLD)],238,t+.5,84,96)
        if i==1: lines(c,[(f'{round(math.pi*R1**2*min(1,ease((q)/1.6))/1e3)*1000:,} km²',GOLD),('packed as tightly as Manila',WHITE)],1330,q,84,88); src(c,'Manila: about 45,000 people per km²')
        if i==2: lines(c,[('The whole world would fit',WHITE),('in less than the UK!',GOLD)],1330,q,80,90); src(c,'UK: about 244,000 km²')
        if i==3: lines(c,[('With the space of Paris:',WHITE),(f'{round(math.pi*lerp(R1,R2,ease(q/1.4))**2/1e3)*1000:,} km²',GOLD)],1330,q,80,90); src(c,'A bit bigger than Germany')
        if i==4: lines(c,[('99% of the land on Earth',WHITE),('would be EMPTY',GREEN)],1330,q,84,92)
        if i==5: lines(c,[('Would you move there?',GOLD),('Yes or no? Comment!',WHITE)],1330,q+.2,84,90); v2.brand(c,1590)
    serie('/home/claude/prod/v3/w2.mp4',D_,frame,ev,TT[4]+.5,'4','w2',st and [2.4,12,23.5],[('all 8.3 billion people',WHITE),('lived in ONE city?',WHITE)],5,45)
def pollute(st=None):
    D_=28.4; TT=[0,3.4,9.6,16.0,22.4,25.6]
    w0=Cam((10,15),(0,0),[13500]); ar=Cam((0,90),(0,0),[6200]); pa=Cam((-150,25),(0,0),[9500]); n1=noise(H,W,420,1); n2=noise(H,W,260,7); n3=noise(H,W,60,11)
    rnd=random.Random(9); PL=[(rnd.gauss(0,330),rnd.gauss(0,360),rnd.uniform(0,3.4),rnd.uniform(5,12),rnd.uniform(0,6.28),rnd.choice([(.95,.95,1),(.35,.75,1),(1,.35,.3),(1,.8,.2),(.4,.95,.6)])) for _ in range(520)]
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); seaA=None
    ev=[(0,'boom',.6),(0,'whoosh',.6)]+[(t,'whoosh',.7) for t in TT[1:5]]+[(t+1.5,'boom',.45) for t in TT[1:4]]+[(TT[4]+.1,'ding',.9)]
    YR=[(0,2026),(3.4,2030),(5.6,2050),(9.6,2050),(11.4,2060),(16,2060),(18.2,2100),(30,2100)]
    def yr(t):
        for (a,x),(b,y) in zip(YR,YR[1:]):
            if t<=b: return int(round(lerp(x,y,sm((t-a)/(b-a)))))
        return 2100
    def frame(c,t):
        i=sum(t>=x for x in TT)-1; q=t-TT[i]
        if i in (0,3,4,5):
            A=clouds(w0.at(13000-90*(t if i==0 else t-16),(0,0)).astype('f4')*VIG,t,13000,(0,0),.5)
            if i==0:
                s=np.clip((n1-(1-.95*sm(t/3.4)))*3.2,0,.86)[...,None]; A=A*(1-s)+np.array([30,48,62],'f4')*s
            else:
                h=sm(q/2.4) if i==3 else 1-sm(q/1.6)*.92 if i==4 else .08; L=A.mean(2,keepdims=True); hot=np.concatenate([L*.18,L*.55,np.clip(L*2.0+35,0,255)],2); s=(h*(.72+.28*n2))[...,None]; A=A*(1-s)+hot*s
                if i>=4: A[...,1]*=1+.22*(1-h)
        elif i==1:
            A=ar.at(5900-120*q,(0,0)).astype('f4')*VIG; r=np.sqrt((xx-W/2)**2+(yy-CY)**2)*(5900-120*q)/W; lim=lerp(2050,170,sm((q-.5)/3.6)); fld=(lim-r)/430+(n1-.5)*3.2+(n3-.5)*1.7; ice=np.clip(fld*5,0,1); sea=(A[...,0]>A[...,2]*1.12).astype('f4'); sea=cv2.GaussianBlur(sea,(0,0),2); ice=(ice*sea)[...,None]; tex_=(205+48*n3[...,None])*np.array([1,.985,.95],'f4'); sh=np.clip(cv2.GaussianBlur(ice[...,0],(0,0),14),0,1)[...,None]; A=A*(1-.35*sh*(1-ice)); A=A*(1-ice)+tex_*ice*np.clip(VIG+.15,0,1.05)
        else: A=clouds(pa.at(9300-150*q,(0,0)).astype('f4')*VIG,t,9300,(300,0),.35)
        c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint()
        if i==2:
            for (x,y,s,z,an,col) in PL:
                a=ease((q-s)/.5)
                if a>0: c.save(); c.translate(W/2+x+14*math.sin(q*1.3+an),CY+y*1.0+10*math.cos(q+an)); c.rotate(an+q*.5); rr(c,-z,-z*.55,z*2,z*1.1,z*.4); c.set_source_rgba(0,0,0,.35*a); c.fill(); c.translate(-2,-4); rr(c,-z,-z*.55,z*2,z*1.1,z*.4); c.set_source_rgba(*col,a); c.fill(); c.restore()
        topbar(c); bottom(c)
        lines(c,[('What if we keep',WHITE),('polluting like this?',(1,.45,.36))] if i<4 else [('But it is not',WHITE),('decided yet!',GREEN)],238,t+.5 if i<4 else (q+.05 if i==4 else 9),84,96)
        if i<4: Y=yr(t); rr(c,W/2-150,388,300,108,34); c.set_source_rgba(.02,.05,.13,.82); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); text(c,str(Y),W/2,470,82,GOLD)
        if i==1: lines(c,[('The Arctic could lose',WHITE),('all its summer sea ice',(.6,.88,1))],1320,q-.3,80,90); src(c,'At least one September before 2050 · IPCC')
        if i==2: lines(c,[(f'{int(lerp(353,1014,sm((q-.4)/3))):,} million tonnes',GOLD),('of plastic waste every year',WHITE)],1320,q-.2,82,90); src(c,'2019 vs 2060: almost 3x · OECD')
        if i==3: lines(c,[(f'+{2.8*sm((q-.3)/2.6):.1f}°C',(1,.45,.36)),('up to 2.8°C hotter by 2100',WHITE)],1330,q-.1,104,92); src(c,"vs pre-industrial, with today's policies · UNEP 2025")
        if i==4: lines(c,[('If every country keeps its',WHITE),('climate promises: 2.3 to 2.5°C',GREEN)],1320,q-.2,72,88); src(c,'UNEP Emissions Gap Report 2025')
        if i==5: lines(c,[('What should change FIRST?',GOLD),('Tell us in the comments',WHITE)],1320,q+.1,80,90); v2.brand(c,1590)
    serie('/home/claude/prod/v3/w1.mp4',D_,frame,ev,TT[4]+.1,'4','w1b',st and [2.6,5.2,24.3],[('we keep polluting',WHITE),('like this?',WHITE)],15,15)

def zeit(D): 
    T=[0]
    for d in D: T.append(T[-1]+d)
    return T
def stadtbild():
    n=900; r=np.random.default_rng(5); a=np.zeros((n,n),'f4'); yy,xx=np.mgrid[0:n,0:n]-n/2; d=np.sqrt(xx**2+yy**2)/(n/2); an=np.arctan2(yy,xx)
    for k in range(12): a=np.maximum(a,np.exp(-(np.abs(((an-k*np.pi/6+np.pi)%(2*np.pi))-np.pi)*d*n/2/1.4)**2)*.45)
    for q in (.30,.62): a=np.maximum(a,np.exp(-((d-q)*n/2/1.4)**2)*.5)
    p=(r.random((n,n))>.93)*r.random((n,n))**2*(.35+1.3*noise(n,n,120,4)); p=cv2.GaussianBlur(p.astype('f4'),(0,0),.8)*16; a=np.clip(np.maximum(a,p*(1.25-.75*d)),0,1); gl=cv2.GaussianBlur(a,(0,0),7)*1.5; al=np.clip((1-d)*60,0,1); I=np.zeros((n,n,4),'f4'); I[...,:3]=np.array([44,24,14],'f4')+a[...,None]*np.array([150,220,255])+gl[...,None]*np.array([10,60,120]); I[...,3]=255; I=np.clip(I,0,255)*al[...,None]; return C.ImageSurface(C.FORMAT_ARGB32,n,n,data=bytearray(I.astype('u1').tobytes()),stride=n*4)
def city2(st=None):
    v=View('France',7.6,1.0,300); cam=Cam(v.c0,v.ctr,[1300,2400,4300,9200]); wd=world(); D=[3.6,5.8,5.6,5.4,6.2,5.4,5.6,5.0,6.8,4.2]; TT=zeit(D); P=8.327e9; Rk=lambda dn: math.sqrt(P/dn/math.pi); R1,R2,R3=Rk(44936),Rk(20755),Rk(11314); RL=math.sqrt(P/4/1e6/math.pi); RF=math.sqrt(48e6/math.pi); RJ=R1/math.sqrt(8327/42); c1=(0.,-40.)
    lq=geo.laea(max(wd['Luxembourg'],key=len),*v.c0); lc=((lq[:,0].min()+lq[:,0].max())/2,(lq[:,1].min()+lq[:,1].max())/2); cl=(lc[0]+30,lc[1]); cam2=Cam(v.c0,cl,[290,560,1200]); CI=stadtbild(); rnd=random.Random(3); FL=[(rnd.uniform(-900,900),rnd.uniform(-1100,1100),rnd.uniform(0,1.4),rnd.uniform(3,7)) for _ in range(260)]
    ST=[(7600,2300,(0,-40)),(2300,2150,(0,-40)),(1150,1080,(0,-40)),(2250,2150,(-230,-390)),(270,235,cl),(2100,2150,(330,-160)),(2350,2250,(0,-40)),(8000,8600,(0,-40)),(8700,8900,(0,-40)),(8900,7600,(0,-40))]
    ev=[(t,'whoosh',.6) for t in TT[1:-1]]+[(t+.9,'ding',.6) for t in TT[1:9]]+[(TT[8]+.5,'boom',.6)]
    def camera(t):
        i=max(j for j in range(10) if t>=TT[j]); q=t-TT[i]; a,b,c0=ST[i]; w=math.exp(lerp(math.log(a),math.log(b),sm(q/D[i]) if i==0 else q/D[i]))
        if i: e=sm(q/1.0); pa,pb,pc=ST[i-1]; w=math.exp(lerp(math.log(pb),math.log(w),e)); c0=(lerp(pc[0],c0[0],e),lerp(pc[1],c0[1],e))
        return i,q,w,c0
    def ziel(n,ctr,f,c,code,q):
        Q=[z for z in (pts(z,ctr,f,CY) for m,ps in v.L if m==n for z in ps) if z is not None and len(z)>2]
        if Q and q>0: raised(c,Q,code,None,.5*back(q/.4),0,(.5,.5,.5),1,(q-.3)/.8)
    def scheibe(c,x,y,R,a=1):
        c.push_group(); gr=C.RadialGradient(x,y,R*.8,x,y,R*1.45); gr.add_color_stop_rgba(0,1,.72,.2,.75); gr.add_color_stop_rgba(1,1,.6,.1,0); c.set_source(gr); c.arc(x,y,R*1.45,0,7); c.fill(); c.save(); c.translate(x,y); c.scale(R/450,R/450); c.set_source_surface(CI,-450,-450); c.paint(); c.restore(); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); c.pop_group_to_source(); c.paint_with_alpha(a)
    def frame(c,t):
        t=min(t,TT[-1]-.001); i,q,w,ctr=camera(t); f=W/w; K=cam2 if w<1000 and i in(4,5) else cam; A=clouds(K.at(w,ctr).astype('f4')*VIG,t,w,ctr); c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint(); weit=np.clip((w-4000)/3500,0,1)
        for m,ps in v.L:
            Q=[z for z in (pts(z,ctr,f,CY) for z in ps) if z is not None and len(z)>2]
            if Q: allp(c,Q); c.set_source_rgba(1,1,1,.55*(1-weit)); c.set_line_width(2.2); c.stroke()
        x=W/2+(c1[0]-ctr[0])*f; y=CY+(c1[1]-ctr[1])*f
        if i==0:
            for (dx,dy,s,z) in FL:
                e=sm((t-s)/2.0)
                if 0<e<1: c.new_path(); c.arc(x+dx*(1-e),y+dy*(1-e),z,0,7); c.set_source_rgba(1,.85,.4,.9*min(1,e*6)); c.fill()
        if i==8:
            e=ease((q-.5)/2.2); R=RF*f*e
            if R>4: c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgba(.35,.85,.30,.34); c.fill_preserve(); c.set_source_rgba(.6,1,.45,.95); c.set_line_width(7); c.stroke()
        if i==3: ziel('United Kingdom',ctr,f,c,'gb',q-.5)
        if i==5: ziel('Germany',ctr,f,c,'de',q-.7)
        R=R1*max(0,back((q-.1)/1.5)) if i==1 else R1 if i in(2,3) else lerp(R1,R2,ease(q/1.4)) if i==5 else lerp(R2,R3,ease(q/1.4)) if i==6 else R3 if i>6 else 0
        if i==4: R=R1*(1-sm(q/.5))
        if R*f>3: scheibe(c,x,y,R*f,1 if i!=4 else 1-sm(q/.5))
        if i==2 and q>.7:
            e=back((q-.7)/.5); xx=x+R1*f*.42; yy=y+R1*f*.30; c.new_path(); c.arc(xx,yy,max(1,RJ*f*e),0,7); c.set_source_rgba(.25,.85,1,.92); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(5); c.stroke(); soft(c,'Jakarta today',xx-60,yy-RJ*f-24,56,(.6,.92,1),False)
        if i==4:
            ziel('Luxembourg',ctr,f,c,'lu',q-.7); e=back((q-1.6)/.6)
            if e>0: scheibe(c,W/2+(lc[0]+62-ctr[0])*f,CY+(lc[1]-ctr[1])*f,max(3,RL*f*e))
        if i==6:
            Q=[z for z in (pts(z,ctr,f,CY) for m,ps in v.L if m=='France' for z in ps) if z is not None and len(z)>2]
            allp(c,Q); c.set_source_rgba(1,1,1,.95*ease((q-1.2)/.5)); c.set_line_width(7); c.stroke()
        topbar(c); bottom(c); lines(c,[('What if 8.3 billion people',WHITE),('lived in ONE city?',GOLD)],238,t+.5,84,96)
        if i==1: lines(c,[(f'{round(math.pi*R1**2*min(1,ease(q/1.6))/1e3)*1000:,} km²',GOLD),('packed as tightly as Manila',WHITE)],1330,q,84,88); src(c,'Manila: about 45,000 people per km²')
        if i==2: lines(c,[('198 times more people',GOLD),('than the biggest city today',WHITE)],1330,q,80,90); src(c,'Jakarta: about 42 million · UN 2025')
        if i==3: lines(c,[('The whole world would fit',WHITE),('in less than the UK!',GOLD)],1330,q,80,90); src(c,'UK: about 244,000 km²')
        if i==4: lines(c,[('Standing side by side? We',WHITE),('all fit in LUXEMBOURG',GOLD)],1330,q,80,90); src(c,'4 people per m² = about 2,100 km²')
        if i==5: lines(c,[('With the space of Paris:',WHITE),(f'{round(math.pi*lerp(R1,R2,ease(q/1.4))**2/1e3)*1000:,} km²',GOLD)],1330,q,80,90); src(c,'A bit bigger than Germany')
        if i==6: lines(c,[('With the space of New York:',WHITE),(f'{round(math.pi*lerp(R2,R3,ease(q/1.4))**2/1e3)*1000:,} km²',GOLD)],1330,q,80,90); src(c,'About 1.3 times the size of France')
        if i==7: lines(c,[('99% of the land on Earth',WHITE),('would be EMPTY',GREEN)],1330,q,84,92)
        if i==8: lines(c,[('But the food still needs',WHITE),(f'{int(48*ease((q-.5)/2.2))} million km² of farms!',GREEN)],1330,q-.1,80,90); src(c,'About 5 times the USA · Our World in Data, FAO')
        if i==9: lines(c,[('Would you move there?',GOLD),('Yes or no? Comment!',WHITE)],1330,q+.2,84,90); v2.brand(c,1590)
    O=.8; pl=lambda i,d=.15: TT[i]+O+d; v2.LUECKENMUSIK=True; v2.STIMME=('stimme/w2.mp3',[(.10,3.6,.35),(4.40,7.95,pl(1)),(8.60,10.95,pl(3,.5)),(11.66,14.85,pl(5)),(15.68,18.6,pl(7,.3)),(19.3,20.32,pl(9))])
    serie('/home/claude/prod/v3/w2.mp4',TT[-1],frame,ev,TT[8]+.5,'4','w2',st and [2.4,7.5,12.8,17.8,24.4,30,35.6,41,46.5,51.5],[('all 8.3 billion people',WHITE),('lived in ONE city?',WHITE)],5,45)
def pollute2(st=None):
    D=[3.4,5.4,6.2,6.2,6.4,6.4,6.2,5.8,6.6,4.2]; TT=zeit(D); w0=Cam((10,15),(0,0),[13500]); re=Cam((147,-17),(0,0),[3700]); ar=Cam((0,90),(0,0),[6200]); pa=Cam((-150,25),(0,0),[9500]); nl=Cam((4.5,52.5),(0,0),[1500]); an=Cam((0,-90),(0,0),[9800]); n1=noise(H,W,420,1); n2=noise(H,W,260,7); n3=noise(H,W,60,11); rnd=random.Random(9)
    PL=[(rnd.gauss(0,330),rnd.gauss(0,360),rnd.uniform(0,3.4),rnd.uniform(5,12),rnd.uniform(0,6.28),rnd.choice([(.95,.95,1),(.35,.75,1),(1,.35,.3),(1,.8,.2),(.4,.95,.6)])) for _ in range(520)]; yy,xx=np.mgrid[0:H,0:W].astype('f4')
    BA=re.at(3400,(0,0)); sea0=((BA[...,0].astype('i4')-BA[...,2])>25).astype('u1'); dl=cv2.distanceTransform(sea0,cv2.DIST_L2,5); KO=[]; 
    while len(KO)<620:
        x,y=rnd.uniform(0,W),rnd.uniform(430,1230)
        if 14<dl[int(y),int(x)]<95: KO.append((x,y,rnd.uniform(4,10),rnd.uniform(0,1),rnd.choice([(1,.42,.45),(1,.62,.25),(.95,.4,.8),(1,.85,.35),(.45,.9,.7)])))
    ST=[(116.4,39.9),(77.2,28.6),(31.2,30.0),(3.4,6.5),(-46.6,-23.5),(28.0,-26.2),(51.4,35.7),(44.4,33.3),(67,24.9),(90.4,23.8),(2.3,48.8),(-99.1,19.4),(37.6,55.7),(106.8,-6.2),(-74,40.7),(19,50.2),(-0.1,51.5),(29,41),(36.8,-1.3)]; SP=geo.laea(np.array(ST,'f8'),10,15)
    ev=[(t,'whoosh',.7) for t in TT[1:-1]]+[(t+1.5,'boom',.45) for t in TT[1:7]]+[(TT[7]+.1,'ding',.9),(TT[8]+1,'ding',.8)]
    CH=[None,'TODAY','AT +1.5°C','2050','2060','2100','2100',None,'PROOF',None]
    def frame(c,t):
        t=min(t,TT[-1]-.001); i=max(j for j in range(10) if t>=TT[j]); q=t-TT[i]
        if i in (0,1,5,7,9):
            A=clouds(w0.at(13000-60*q,(0,0)).astype('f4')*VIG,t,13000,(0,0),.5); k=.95*sm(t/3.4) if i==0 else .95 if i==1 else 0
            if k: s=np.clip((n1-(1-k))*3.2,0,.86 if i==0 else .62)[...,None]; A=A*(1-s)+np.array([30,48,62],'f4')*s
            if i in(5,7): h=sm(q/2.4) if i==5 else 1-sm(q/1.6); L=A.mean(2,keepdims=True); hot=np.concatenate([L*.18,L*.55,np.clip(L*2.0+35,0,255)],2); s=(h*(.72+.28*n2))[...,None]; A=A*(1-s)+hot*s
        elif i==2: A=re.at(3400,(0,0)).astype('f4')*VIG
        elif i==3:
            w=5900-100*q; A=ar.at(w,(0,0)).astype('f4')*VIG; r=np.sqrt((xx-W/2)**2+(yy-CY)**2)*w/W; lim=lerp(2050,170,sm((q-.5)/3.6)); fld=(lim-r)/430+(n1-.5)*3.2+(n3-.5)*1.7; ice=np.clip(fld*5,0,1); sea=(A[...,0]>A[...,2]*1.12).astype('f4'); sea=cv2.GaussianBlur(sea,(0,0),2); ice=(ice*sea)[...,None]; sh=np.clip(cv2.GaussianBlur(ice[...,0],(0,0),14),0,1)[...,None]; A=A*(1-.35*sh*(1-ice)); A=A*(1-ice)+(205+48*n3[...,None])*np.array([1,.985,.95],'f4')*ice*np.clip(VIG+.15,0,1.05)
        elif i==4: A=clouds(pa.at(9300-130*q,(0,0)).astype('f4')*VIG,t,9300,(300,0),.35)
        elif i==6: A=nl.at(1400-25*q,(0,0)).astype('f4')*VIG*.55
        else:
            A=an.at(9500-100*q,(0,0)).astype('f4')*VIG; r=np.sqrt((xx-W/2)**2+(yy-CY)**2)*9500/W; lim=lerp(3300,250,sm((q-.7)/3.8)); k=np.clip((lim-r)/700+(n2-.5)*1.1,0,1)[...,None]*.72; A=A*(1-k)+np.array([190,45,120],'f4')*k; ri=np.exp(-((lim-r)/260)**2)[...,None]*.35; A=A+np.array([255,190,90],'f4')*ri
        c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint()
        if i==1:
            for j,(X,Y) in enumerate(SP):
                x=W/2+X*W/12900; y=CY+Y*W/12900; a=ease((q-.2-j*.07)/.4)
                if a>0:
                    p=.5+.5*math.sin(q*4+j); g=C.RadialGradient(x,y,2,x,y,46+14*p); g.add_color_stop_rgba(0,1,.30,.18,.95*a); g.add_color_stop_rgba(.3,1,.28,.15,.45*a); g.add_color_stop_rgba(1,.8,.1,.05,0); c.set_source(g); c.new_path(); c.arc(x,y,60,0,7); c.fill()
        if i==2:
            for (x,y,z,k,col) in KO:
                b=sm((q-.8-k*2.2)/.7) if k<.88 else 0; cc=[lerp(a_,.93,b)*(1-.18*b) for a_ in col]; c.new_path(); c.arc(x,y+3,z,0,7); c.set_source_rgba(0,0,.05,.4); c.fill(); c.new_path(); c.arc(x,y,z,0,7); c.set_source_rgb(*cc); c.fill()
        if i==4:
            for (x,y,s,z,a0,col) in PL:
                a=ease((q-s)/.5)
                if a>0: c.save(); c.translate(W/2+x+14*math.sin(q*1.3+a0),CY+y+10*math.cos(q+a0)); c.rotate(a0+q*.5); rr(c,-z,-z*.55,z*2,z*1.1,z*.4); c.set_source_rgba(0,0,0,.35*a); c.fill(); c.translate(-2,-4); rr(c,-z,-z*.55,z*2,z*1.1,z*.4); c.set_source_rgba(*col,a); c.fill(); c.restore()
        if i==6:
            x0,y0,w_,h_=250,560,580,640; e=ease(q/.4); c.push_group(); rr(c,x0,y0,w_,h_,44); c.set_source_rgba(.03,.07,.16,.82); c.fill_preserve(); c.save(); c.clip(); lv=lambda cm: y0+h_-40-cm*5.4; cm=76*sm((q-.5)/3.2); Y=lv(cm)
            for k,(al,ph,am) in enumerate(((.55,0,9),(.85,1.7,7))):
                c.new_path(); c.move_to(x0,y0+h_)
                for X in range(x0,x0+w_+8,8): c.line_to(X,Y+k*8+am*math.sin(X/52+q*2.6+ph))
                c.line_to(x0+w_,y0+h_); c.close_path(); g=C.LinearGradient(0,Y,0,y0+h_); g.add_color_stop_rgba(0,.25,.75,1,al); g.add_color_stop_rgba(1,.02,.22,.5,al); c.set_source(g); c.fill()
            if cm>44: c.rectangle(x0,lv(76),w_,lv(44)-lv(76)); c.set_source_rgba(1,.8,.3,.16); c.fill()
            c.restore()
            for k in range(0,101,20): Yk=lv(k); c.move_to(x0+18,Yk); c.line_to(x0+62,Yk); c.set_source_rgba(1,1,1,.8); c.set_line_width(4); c.stroke(); text(c,f'{k}',x0+76,Yk+13,36,WHITE,False,align=-1)
            text(c,f'{int(cm)} cm',x0+w_/2+70,Y-34,82,GOLD); rr(c,x0,y0,w_,h_,44); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); c.pop_group_to_source(); c.paint_with_alpha(e)
        topbar(c); bottom(c); gut=i>=7
        lines(c,[('But it is not',WHITE),('decided yet!',GREEN)] if gut else [('What if we keep',WHITE),('polluting like this?',(1,.45,.36))],238,(q+.05 if i==7 else 9) if gut else t+.5,84,96)
        if CH[i]: w=tw(c,CH[i],74)+90; k=back(q/.35); c.save(); c.translate(W/2,446); c.scale(max(.01,k),max(.01,k)); rr(c,-w/2,-54,w,108,34); c.set_source_rgba(.02,.05,.13,.86); c.fill_preserve(); c.set_source_rgb(*(GREEN if gut else GOLD)); c.set_line_width(4); c.stroke(); text(c,CH[i],0,26,74,GREEN if gut else GOLD); c.restore()
        if i==1: lines(c,[('Dirty air already kills',WHITE),(f'{min(7,int(7.99*sm(q/2.4)))} million people a year',(1,.45,.36))],1320,q-.1,80,90); src(c,'WHO')
        if i==2: lines(c,[('70 to 90% of coral reefs',(1,.62,.5)),('would be lost',WHITE)],1320,q-.2,80,90); src(c,'At +2°C: more than 99% · IPCC')
        if i==3: lines(c,[('The Arctic could lose',WHITE),('all its summer sea ice',(.6,.88,1))],1320,q-.3,80,90); src(c,'At least one September before 2050 · IPCC')
        if i==4: lines(c,[(f'{int(lerp(353,1014,sm((q-.4)/3))):,} million tonnes',GOLD),('of plastic waste every year',WHITE)],1320,q-.2,82,90); src(c,'2019 vs 2060: almost 3x · OECD')
        if i==5: lines(c,[(f'+{2.8*sm((q-.3)/2.6):.1f}°C',(1,.45,.36)),('up to 2.8°C hotter by 2100',WHITE)],1330,q-.1,104,92); src(c,"vs pre-industrial, with today's policies · UNEP 2025")
        if i==6: lines(c,[('The sea rises',WHITE),('44 to 76 cm',(.5,.85,1))],1330,q-.2,84,92); src(c,'Middle scenario, by 2100 · IPCC')
        if i==7: lines(c,[('If every country keeps its',WHITE),('climate promises: 2.3 to 2.5°C',GREEN)],1320,q-.2,72,88); src(c,'UNEP Emissions Gap Report 2025')
        if i==8: lines(c,[('We did it before:',WHITE),('the ozone layer is healing',GREEN)],1320,q-.2,80,90); src(c,'Back to 1980 levels by about 2040 in most regions · UNEP')
        if i==9: lines(c,[('What should change FIRST?',GOLD),('Tell us in the comments',WHITE)],1320,q+.1,80,90); v2.brand(c,1590)
    O=.8; pl=lambda i,d=.2: TT[i]+O+d; v2.LUECKENMUSIK=True; v2.STIMME=('stimme/w1.mp3',[(.1,2.1,.35),(3.2,7.45,pl(3)),(8.18,11.9,pl(4,.4)),(12.58,16.2,pl(5,.4)),(17.1,18.9,pl(7)),(19.7,21.04,pl(9))])
    serie('/home/claude/prod/v3/w1.mp4',TT[-1],frame,ev,TT[7]+.1,'4','w1b',st and [2.6,6.5,12.5,18.2,24.5,31,37,42.5,48,54],[('we keep polluting',WHITE),('like this?',WHITE)],15,15)
if __name__=='__main__':
    st='-s' in sys.argv
    if 'w1' in sys.argv: pollute2(st)
    if 'w2' in sys.argv: city2(st)
