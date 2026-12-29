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
ICE=(.62,.9,1); _HO=None
def hoehen():
    """Anstieg in m, ab dem eine Stelle vom Meer erreicht wird (bild/hoehe.png, siehe hoehe.py) und flacher Schelf (ETOPO1-Farben)"""
    global _HO
    if _HO is None:
        e=cv2.imread('bild/hoehe.png',0); b=cv2.imread(v3.TX+'etopo1.jpg'); _HO=(cv2.GaussianBlur(e,(0,0),.8),cv2.GaussianBlur(b[...,2],(0,0),1.2))
    return _HO
class Flut(Cam):
    """Kamera, bei der das Meer steigen (lev>0) oder fallen (lev<0) kann"""
    def __init__(s,c0,ctr,w,shelf=False):
        super().__init__(c0,ctr,[w]); rw=w*1.1; n,m=1500,2850; k=rw/n; X,Y=np.meshgrid(ctr[0]+(np.arange(n)-n/2)*k,ctr[1]+(np.arange(m)-m/2)*k); rho=np.sqrt(X*X+Y*Y)+1e-6; cc=2*np.arcsin(np.clip(rho/2/6371,0,1)); f0=math.radians(c0[1]); y=-Y
        la=np.degrees(np.arcsin(np.clip(np.cos(cc)*math.sin(f0)+y*np.sin(cc)*math.cos(f0)/rho,-1,1))); lo=c0[0]+np.degrees(np.arctan2(X*np.sin(cc),rho*math.cos(f0)*np.cos(cc)-y*math.sin(f0)*np.sin(cc))); E,S=hoehen(); rm=lambda B,q: cv2.remap(B,(((lo+180)%360)*q-.5).astype('f4'),((90-la)*q-.5).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
        h=rm(E,12).astype('f4')/2; A,R=s.R[0][2:]; h=h+(R.astype('f4')/128-1)*9+(noise(m,n,26,31)-.5)*7*np.clip(h/12,0,1); sea=((A[...,0].astype('i4')-A[...,2])>22).astype('u1'); s.sea=cv2.GaussianBlur(sea.astype('f4'),(0,0),1); s.h=h; s.sh=(rm(S,15).astype('f4') if shelf else None); s.lat=la.astype('f4'); s.gl=1; s.w0=rw; s.ctr0=ctr
    def M(s,w,ctr): k=(s.w0/1500)*(W/w); return np.float32([[k,0,W/2+(s.ctr0[0]-ctr[0])*W/w-k*750],[0,k,CY+(s.ctr0[1]-ctr[1])*W/w-k*1425]])
    def wp(s,B,w,ctr): return cv2.warpAffine(B,s.M(w,ctr),(W,H),borderMode=cv2.BORDER_REPLICATE)
    def bild(s,w,ctr,lev,t=0):
        A=s.at(w,ctr).astype('f4'); se=s.wp(s.sea,w,ctr)[...,None]
        if lev>0:
            d=lev-s.wp(s.h,w,ctr); m=np.clip(d/2.2+.5,0,1)[...,None]*(1-se); dd=np.maximum(d,0)[...,None]; wat=np.array([150,92,28],'f4')*1.0+np.array([75,95,40],'f4')*np.exp(-dd/9)+A*.10; g=np.exp(-(d/3.2)**2)[...,None]*(1-se)*min(1,lev/8)*s.gl; A=A*(1-m)+wat*m; A=A+np.array([190,170,70],'f4')*g*.75
        elif lev<0:
            sh=s.wp(s.sh,w,ctr); lim=lerp(236,158,sm(-lev/125)); m=np.clip((sh-lim)/7,0,1)[...,None]*se*np.clip(-lev/12,0,1); r=(sh/200)[...,None]; tun=np.array([74,122,118],'f4')*(.75+.5*noise_(w,ctr))[...,None]*r**.3; g=np.exp(-((sh-lim)/6)**2)[...,None]*se*.35; A=A*(1-m)+tun*m+np.array([190,170,70],'f4')*g*(1-m)
        return A
_NN=None
def noise_(w,ctr):
    global _NN
    if _NN is None: _NN=noise(2048,2048,240,41)*.6+noise(2048,2048,40,42)*.4
    k=2048/8000*w/W; M=np.float32([[k,0,1024+ctr[0]*.256-k*W/2],[0,k,1024+ctr[1]*.256-k*CY]]); return cv2.warpAffine(_NN,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
def pegel(c,v,vmax,a=1,x0=905,y0=470,h=700,einh='m',vz='+'):
    """Wasserstandsanzeige rechts"""
    w_=112; c.push_group(); rr(c,x0,y0,w_,h,40); c.set_source_rgba(.02,.05,.13,.80); c.fill_preserve(); c.save(); c.clip(); Y=y0+h-26-(h-110)*abs(v)/vmax if vz=='+' else y0+84+(h-110)*abs(v)/vmax
    for k,al in ((0,.5),(1,.9)):
        c.new_path(); c.move_to(x0,y0+h)
        for X in range(x0,x0+w_+8,8): c.line_to(X,Y+k*7+6*math.sin(X/22+_T[0]*3+k*1.6))
        c.line_to(x0+w_,y0+h); c.close_path(); g=C.LinearGradient(0,Y,0,y0+h); g.add_color_stop_rgba(0,.35,.85,1,al); g.add_color_stop_rgba(1,.02,.25,.55,al); c.set_source(g); c.fill()
    for j in range(1,10): yy=y0+84+(h-110)*j/10; c.move_to(x0+8,yy); c.line_to(x0+(40 if j==5 else 26),yy); c.set_source_rgba(1,1,1,.7); c.set_line_width(4); c.stroke()
    c.restore(); rr(c,x0,y0,w_,h,40); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); s=f'{vz}{abs(int(round(v)))} {einh}'; w2=tw(c,s,64)+44; X=min(x0+w_/2,W-28-w2/2); y=max(y0+44,min(Y,y0+h-30)); rr(c,X-w2/2,y-48,w2,92,30); c.set_source_rgba(.02,.05,.13,.95); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); text(c,s,X,y+21,64,GOLD); c.pop_group_to_source(); c.paint_with_alpha(a)
_T=[0]
def stadt(c,x,y,s,q,qs,seite=1,size=48):
    """Stadt-Nadel, die ab qs versinkt"""
    if q<=0: return
    a=ease(q/.35); u=sm((q-qs)/.7); 
    if u>0:
        for k in range(3):
            r=((q-qs)*.55+k/3)%1; c.new_path(); c.save(); c.translate(x,y); c.scale(1,.5); c.arc(0,0,10+70*r,0,7); c.restore(); c.set_source_rgba(.75,.95,1,(1-r)*.9*u); c.set_line_width(5); c.stroke()
    c.push_group(); hh=64*a+(1-a)*160; yy=y+u*46; c.save(); c.rectangle(0,0,W,y+6+(200 if u==0 else 0)); c.clip(); c.move_to(x,yy); c.line_to(x,yy-hh); c.set_source_rgb(1,1,1); c.set_line_width(7); c.stroke(); c.new_path(); c.arc(x,yy-hh,20,0,7); c.set_source_rgb(*((1,.35,.28) if u>0 else GOLD)); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(5); c.stroke(); c.restore()
    al=-1; tx=x+34 if seite>0 else x-34-tw(c,s,size,False); 
    for d,b in ((12,.14),(7,.3)): font(c,False,size); c.move_to(tx,y-46); c.text_path(s); c.set_source_rgba(0,.01,.05,b); c.set_line_width(d*2); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    text(c,s,tx,y-46,size,(.6,.92,1) if u>.5 else WHITE,False,align=-1); c.pop_group_to_source(); c.paint_with_alpha(a)
def ice(st=None):
    D=[5.6,5.4,6.0,6.0,5.4,5.4,5.8,5.4,6.2,4.2]; TT=zeit(D); wd=world(); rnd=random.Random(4)
    C0=[(-38,36),(-83,29),(6,51),(105,29),(-57,-6),(135,-27),(0,-90),None,(-172,62),(-38,36)]; w0=Flut(C0[0],(0,0),12600); K=[w0]+[Flut(C0[i],(0,0),w_) for i,w_ in ((1,2700),(2,2300),(3,5200),(4,5600),(5,5600))]+[Flut(C0[6],(700,0),7900),None,Flut(C0[8],(480,0),5600,True),w0]
    WS=[(12300,11700),(2450,2150),(2150,1950),(4900,4500),(5300,4700),(5200,4900),(7500,7000),None,(5200,4700),(12200,11700)]
    XY=lambda i,lo,la,w,ctr=(0,0): (lambda z:(W/2+(z[0]-ctr[0])*W/w,CY+(z[1]-ctr[1])*W/w))(geo.laea(np.array([[lo,la]],'f8'),*C0[i])[0])
    def laender(i,names,all_=False):
        L=[]
        for m,r in wd.items():
            if m=='Antarctica' or (names and m not in names): continue
            for q in r:
                if len(q)<(4 if names else 40): continue
                la,lo=math.radians(q[:,1].mean()),math.radians(q[:,0].mean()-C0[i][0]); f0=math.radians(C0[i][1])
                if math.sin(f0)*math.sin(la)+math.cos(f0)*math.cos(la)*math.cos(lo)<.2: continue
                z=geo.laea(q,*C0[i])
                if np.abs(np.diff(z,axis=0)).max()<900: L.append((m,z))
        return L
    GR={i:laender(i,None) for i in (1,2,3,4,5)}
    # Lichter in den Ebenen Chinas, die ueberflutet wuerden
    E,_=hoehen(); LI=[]; k3=K[3]
    from shapely.geometry import Polygon,Point
    cn=Polygon(max(wd['China'],key=len)).buffer(0)
    while len(LI)<620:
        lo,la=rnd.uniform(110,123),rnd.uniform(21,41.5); e=E[int((90-la)*12),int((lo+180)*12)]/2
        if e<66 and (rnd.random()<.25 or la>28) and cn.contains(Point(lo,la)): z=geo.laea(np.array([[lo,la]]),*C0[3])[0]; LI.append((z[0],z[1],e,rnd.uniform(1.6,4.2),rnd.uniform(0,6.3)))
    K[5].gl=.35; SCH=[(rnd.uniform(0,6.28),rnd.uniform(1650,2500),rnd.uniform(9,30),rnd.uniform(0,2.6),rnd.uniform(0,6.28),rnd.randrange(5,8)) for _ in range(90)]; nz=noise(H,W,300,51); nf=noise(H,W,36,52); yy,xx=np.mgrid[0:H,0:W].astype('f4'); ge=noise(H,W,330,61)*1.0+np.abs(noise(H,W,150,62)-.5)*1.1+np.abs(noise(H,W,60,63)-.5)*.55+noise(H,W,16,64)*.10; gx,gy=np.gradient(cv2.GaussianBlur(ge,(0,0),1.4)); li=np.clip(.62-(gx+gy)*26,.18,1.35)[...,None]; he=np.clip((ge-ge.min())/(ge.max()-ge.min()),0,1)[...,None]; FE=(np.array([62,92,112],'f4')*(1-he)+np.array([120,150,172],'f4')*he)*li
    SCHIFF=[(-46,1.2),(-49.8,-.4),(-51.6,-1.6),(-54.6,-2.3),(-57,-2.7),(-59.6,-3.3)]; WEG=[(-178,66.2),(-174,65.6),(-170.5,65.4),(-167,65.2),(-163,65),(-158,65)]
    ev=[(t,'whoosh',.7) for t in TT[1:-1]]+[(TT[i]+a,'boom',.45) for i,a in ((1,2.2),(2,2.4),(3,2.4),(4,1.6),(5,1.8),(6,1.2))]+[(TT[7]+2.9,'ding',.8),(TT[8]+3.2,'ding',.9)]
    def grenzen(c,i,w,ctr,a):
        f=W/w
        for m,z in GR[i]:
            P=pts(z,ctr,f,CY)
            if P is not None and len(P)>2: allp(c,[P]); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,1,1,a); c.set_line_width(2.4); c.stroke()
    def erhaben(c,i,n,code,w,ctr,q,weg):
        """Land steigt auf und versinkt ab weg"""
        P=[p for p in (pts(z,ctr,W/w,CY) for m,z in GR2[i] if m==n) if p is not None and len(p)>2 and max(np.ptp(p[:,0]),np.ptp(p[:,1]))>6]
        if not P or q<=0: return
        u=sm((q-weg)/1.5); c.push_group(); raised(c,P,code,None,.5*back(q/.4)*(1-u),0,(.5,.5,.5),1,(q-.3)/.8); c.pop_group_to_source(); c.paint_with_alpha(1-u)
        if u>0: allp(c,P); c.set_source_rgba(.75,.95,1,.75*u); c.set_line_width(5); c.set_dash([16,12]); c.stroke(); c.set_dash([])
    GR2={2:laender(2,('Netherlands','Denmark')),3:laender(3,('Bangladesh',)),5:laender(5,('Australia',))}
    def frame(c,t):
        t=min(t,TT[-1]-.001); i=max(j for j in range(10) if t>=TT[j]); q=t-TT[i]; _T[0]=t; p=q/D[i]
        if i!=7: w=math.exp(lerp(math.log(WS[i][0]),math.log(WS[i][1]),sm(p*.5)*2)); ctr=(700 if i==6 else 480 if i==8 else 0,0)
        lev=70*sm((q-.9)/3.4) if i==0 else 70*sm((q-1.3)/2.3) if i in(1,2,3,4,5) else 0
        if i in(0,9):
            if i==9: lev=35+35*math.sin(q*1.7-1.57)
            A=w0.bild(w,ctr,lev); la=w0.wp(w0.lat,w,ctr); wh=np.clip((A.min(2)-120)/60,0,1)*((la>59)|(la<-60)); k=sm((q-1.5)/3) if i==0 else lev/70; A=A*(1-(wh*k*.62)[...,None])+np.array([70,92,112],'f4')*(wh*k*.5)[...,None]; A=A+np.array([90,60,20],'f4')*(wh*(1-k)*(.5+.5*math.sin(t*5)))[...,None]; A=clouds(A*VIG,t,w,ctr,.4)
        elif i==6:
            A=K[6].at(w,ctr).astype('f4'); r=np.sqrt((xx-W/2+700*W/w)**2+(yy-CY)**2)*w/W; lim=lerp(3100,-900,sm((q-.7)/4.2)); fld=(lim-r)/520+(nz-.5)*2.6+(nf-.5)*.8; wh=1-K[6].wp(K[6].sea,w,ctr); eis=np.clip(fld*4,0,1); L=A.mean(2,keepdims=True)/255; fels=FE; rand=np.exp(-(fld*2.2)**2)*wh; g=(wh*(1-eis))[...,None]; Eis=np.clip(A*.35+np.array([225,205,178],'f4')*(.52+.22*nf[...,None]),0,250); A=A*(1-wh[...,None])+Eis*wh[...,None]; A=A*(1-g)+fels*g+np.array([210,170,60],'f4')*rand[...,None]*.75; A=A*np.clip(VIG,0,1)
        elif i==7:
            e=sm(q/.5); A=globe(-40+q*95,12,lerp(500,405,e),W/2,CY-40); k=sm((q-.6)/3.6)
        elif i==8: lev=-125*sm((q-.6)/2.2); A=K[8].bild(w,ctr,lev)*VIG
        else: A=K[i].bild(w,ctr,lev)*VIG
        c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint()
        if i in GR: grenzen(c,i,w,ctr,.42 if i!=1 else .5)
        if i==1:
            for n,lo,la,qs,s_ in (('New Orleans',-90.07,29.95,1.5,1),('Charleston',-79.93,32.78,1.8,1),('Orlando',-81.38,28.54,2.4,-1),('Miami',-80.2,25.76,2.0,-1),('Houston',-95.37,29.76,1.9,-1)):
                x,y=XY(1,lo,la,w)
                if 40<x<W-40: stadt(c,x,y,n,q-.4,qs,s_,44)
        if i==2:
            erhaben(c,2,'Netherlands','nl',w,ctr,q-.4,1.9); erhaben(c,2,'Denmark','dk',w,ctr,q-.7,2.0)
            for n,lo,la,qs,s_ in (('London',-.12,51.5,2.4,-1),('Venice',12.33,45.43,2.2,-1)): x,y=XY(2,lo,la,w); stadt(c,x,y,n,q-.9,qs,s_,50)
        if i==3:
            for x,y,e,z,ph in LI:
                X,Y=W/2+x*W/w,CY+y*W/w; an=ease((q-.2-ph*.1)/.4)*(1-sm((lev-e+3)/7)); fl=.75+.25*math.sin(q*6+ph)
                if an>0: g=C.RadialGradient(X,Y,0,X,Y,z*3.2); g.add_color_stop_rgba(0,1,.93,.6,an*fl); g.add_color_stop_rgba(.3,1,.75,.25,.55*an*fl); g.add_color_stop_rgba(1,1,.6,.1,0); c.set_source(g); c.new_path(); c.arc(X,Y,z*3.2,0,7); c.fill()
            erhaben(c,3,'Bangladesh','bd',w,ctr,q-.4,2.0)
            for n,lo,la,qs,s_ in (('Shanghai',121.47,31.23,1.7,-1),('Beijing',116.4,39.9,2.6,-1)): x,y=XY(3,lo,la,w); stadt(c,x,y,n,q-.7,qs,s_,46)
        if i==4:
            u=sm((q-2.2)/2.9)*(len(SCHIFF)-1.001); j=int(u); PS=[XY(4,a,b,w) for a,b in SCHIFF]; X=lerp(PS[j][0],PS[j+1][0],u-j); Y=lerp(PS[j][1],PS[j+1][1],u-j); a=ease((q-1.9)/.4)
            for n,lo,la,qs,s_ in (('Belém',-48.5,-1.45,1.6,-1),('Manaus',-60.02,-3.1,2.3,-1)): x,y=XY(4,lo,la,w); stadt(c,x,y,n,q-.4,qs,s_,48)
            if a>0:
                c.push_group(); c.move_to(*PS[0]); [c.line_to(*P) for P in PS[1:j+1]]; c.line_to(X,Y); c.set_source_rgba(1,1,1,.8); c.set_line_width(5); c.set_dash([4,16]); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); c.set_dash([]); c.save(); c.translate(X,Y-8+4*math.sin(q*5)); c.rotate(.06*math.sin(q*4)); c.scale(1.5,1.5)
                c.move_to(-30,0); c.line_to(30,0); c.line_to(20,16); c.line_to(-22,16); c.close_path(); c.set_source_rgb(.45,.24,.10); c.fill_preserve(); c.set_source_rgb(1,.9,.7); c.set_line_width(2.5); c.stroke(); c.move_to(0,0); c.line_to(0,-58); c.set_source_rgb(.9,.8,.6); c.set_line_width(4); c.stroke(); c.move_to(-4,-54); c.line_to(-4,-8); c.line_to(-32,-8); c.close_path(); c.set_source_rgb(1,1,1); c.fill(); c.move_to(4,-50); c.curve_to(26,-40,28,-20,24,-8); c.line_to(4,-8); c.close_path(); c.set_source_rgb(*GOLD); c.fill(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
        if i==5:
            erhaben(c,5,'Australia','au',w,ctr,q-.2,.9)
            x,y=XY(5,142.4,-34.6,w); r=ease((q-3)/.6)
            if r>0: c.new_path(); c.arc(x,y,92*r+5*math.sin(q*5),0,7); c.set_source_rgba(*GOLD,.95); c.set_line_width(8); c.stroke(); soft(c,'New sea',x-60,y+170,54,GOLD,False)
            for j in range(5):
                a=back((q-.9-j*.12)/.35); X=250+j*145; Y=520; u=sm((q-2.6-j*.12)/.5) if j<4 else 0; col=[lerp(b,d,u) for b,d in zip((1,1,1),(.25,.72,1))] if j<4 else GOLD
                if q>.9+j*.12: c.save(); c.translate(X,Y); c.scale(max(.01,a),max(.01,a)); [(c.new_path(),c.arc(0,-46,21,0,7),rr(c,-29,-20,58,74,24),c.set_source_rgba(0,0,.05,.5),c.set_line_width(12),c.stroke()) for _ in (0,)]; c.new_path(); c.arc(0,-46,21,0,7); c.set_source_rgb(*col); c.fill(); rr(c,-29,-20,58,74,24); c.fill(); c.restore()
        if i==6:
            for an,R,z,s,ro,n in SCH:
                u=(q-1.0-s)/2.6
                if 0<u<1:
                    r=(R+900*u)*W/w; X,Y=W/2-700*W/w+r*math.cos(an),CY+r*math.sin(an); c.save(); c.translate(X,Y); c.rotate(ro+u); al=min(1,u*6)*(1-u)
                    for dx,co in ((5,(.05,.18,.32)),(0,(.93,.98,1))): c.new_path(); [c.line_to(dx+z*(.75+.35*math.sin(b*2.3+ro))*math.cos(b*6.283/n),dx+z*(.75+.35*math.sin(b*2.3+ro))*math.sin(b*6.283/n)) for b in range(n)]; c.close_path(); c.set_source_rgba(*co,al); c.fill()
                    c.restore()
        if i==7:
            x,y=W/2,CY-40; R=lerp(500,405,sm(q/.5))+34; c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgba(.02,.05,.13,.75); c.set_line_width(30); c.stroke(); c.new_path(); c.arc(x,y,R,-math.pi/2,-math.pi/2+2*math.pi*max(.002,k)); c.set_source_rgb(*GOLD); c.set_line_width(22); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); s_=f'{int(5000*k):,} years'; w2=800; rr(c,x-w2/2,y-105,w2,190,60); c.set_source_rgba(.02,.05,.13,.82); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); soft(c,s_,x,y+34,122,GOLD)
        if i==8:
            PS=[XY(8,a,b,w,(480,0)) for a,b in WEG]; u=sm((q-2.6)/2.8); n=13; a0=ease((q-.5)/.4)
            for lo,la,s_ in ((-190,67.5,'ASIA'),(-152,66.2,'ALASKA')): x,y=XY(8,lo,la,w,(480,0)); c.push_group(); soft(c,s_,max(170,min(W-330 if s_=='ALASKA' else W,x)),y-60,66,WHITE,False); c.pop_group_to_source(); c.paint_with_alpha(a0)
            for b in range(int(n*u)+1):
                if u<=0: break
                v_=min(b/n,u)*(len(PS)-1.001); j=int(v_); X=lerp(PS[j][0],PS[j+1][0],v_-j); Y=lerp(PS[j][1],PS[j+1][1],v_-j); dy=9 if b%2 else -9; c.save(); c.translate(X,Y+dy); c.scale(1.7,1); c.new_path(); c.arc(0,0,7,0,7); c.restore(); c.set_source_rgba(.02,.03,.08,.6); c.set_line_width(5); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()
        if i in(0,1,2,3,4): pass
        topbar(c); bottom(c); lines(c,[('What if all the ice',WHITE),('on Earth melted?',ICE)] if i<7 or i==9 else [('But here is',WHITE),('the twist!',GOLD)],238,(q if i==7 else 9) if i>=7 else t+.5,84,96)
        if i==0: pegel(c,lev,75,ease((q-1.1)/.4)); lines(c,[('The sea would rise',WHITE),(f'about {int(round(lev))} metres',GOLD)],1330,q-1.2,84,92); src(c,'About 230 feet · USGS')
        if i==1: lines(c,[('Florida? GONE.',(1,.5,.4)),('And the whole US Atlantic coast',WHITE)],1320,q-.2,88,90); src(c,'National Geographic')
        if i==2: lines(c,[('The Netherlands: under water',WHITE),('Most of Denmark too',(1,.5,.4))],1320,q-.2,78,90); src(c,'London and Venice as well · National Geographic')
        if i==3: lines(c,[(f'{int(600*ease((q-.1)/3.2))} million people in China',GOLD),('and ALL of Bangladesh flooded',WHITE)],1320,q-.2,78,90); src(c,'Land they live on today · National Geographic')
        if i==4: lines(c,[('The Amazon would become',WHITE),('a giant bay of the ocean',ICE)],1320,q-.2,80,90); src(c,'“Atlantic inlet” · National Geographic')
        if i==5: lines(c,[('Australia gets a NEW sea, but loses',WHITE),('the coast where 4 in 5 live',(1,.5,.4))],1320,q-.2,78,90); src(c,'Much of the coastal strip · National Geographic')
        if i==6: pegel(c,58*ease((q-.2)/4.4),75,ease((q-.5)/.4)); lines(c,[('Antarctica alone',WHITE),(f'holds {int(round(58*ease((q-.2)/4.4)))} m of sea level',ICE)],1320,q-.2,82,90); src(c,'Rock shown simplified · NSIDC')
        if i==7: lines(c,[('It would take more than',WHITE),('5,000 years to melt it all',GREEN)],1330,q-.3,80,90); src(c,'Estimate by some scientists · National Geographic')
        if i==8: pegel(c,lev,140,ease((q-.3)/.4),vz='-'); lines(c,[('The sea was once 125 m lower:',WHITE),('you could WALK to America',GREEN)],1320,q-.2,76,90); src(c,'From Asia, about 20,000 years ago · USGS, NPS')
        if i==9: lines(c,[('Would YOUR home be under water?',GOLD),('Yes or no? Comment!',WHITE)],1330,q+.2,76,90); v2.brand(c,1590)
    v2.AKZENT2=TT[9]+.8+.3 # Guthaben fuer Stimme fehlte: nur Musik und Text
    serie('/home/claude/prod/v3/w3.mp4',TT[-1],frame,ev,TT[7]+.1,'4','w3',st and [x if isinstance(x,(int,float)) else TT[x[0]]+x[1] for x in [2.6,5.2,(1,1.6),(1,4.6),(2,1.9),(2,5),(3,1.9),(3,4.8),(4,2.2),(4,4.9),(5,1.0),(5,4.6),(6,2.2),(6,5),(7,3),(8,1.0),(8,5.4),(9,2)]],[('all the ice on Earth',WHITE),('melted?',ICE)],-35,55)
AFR=dict(zip(['Algeria','Angola','Benin','Botswana','Burkina Faso','Burundi','Cabo Verde','Cameroon','Central African Rep.','Chad','Comoros','Congo','Dem. Rep. Congo',"Côte d'Ivoire",'Djibouti','Egypt','Eq. Guinea','Eritrea','eSwatini','Ethiopia','Gabon','Gambia','Ghana','Guinea','Guinea-Bissau','Kenya','Lesotho','Liberia','Libya','Madagascar','Malawi','Mali','Mauritania','Mauritius','Morocco','Mozambique','Namibia','Niger','Nigeria','Rwanda','São Tomé and Principe','Senegal','Seychelles','Sierra Leone','Somalia','South Africa','S. Sudan','Sudan','Tanzania','Togo','Tunisia','Uganda','Zambia','Zimbabwe'],'dz ao bj bw bf bi cv cm cf td km cg cd ci dj eg gq er sz et ga gm gh gn gw ke ls lr ly mg mw ml mr mu ma mz na ne ng rw st sn sc sl so za ss sd tz tg tn ug zm zw'.split()))
def person(c,x,y,k,col,a=1):
    """kleines Menschen-Symbol, Hoehe etwa 100*k"""
    c.save(); c.translate(x,y); c.scale(k,k)
    for dx,cc,al in ((6,(0,0,.05),.45),(0,col,1)): c.new_path(); c.arc(dx,-46+dx,21,0,7); c.set_source_rgba(*cc,al*a); c.fill(); rr(c,-29+dx,-20+dx,58,74,24); c.fill()
    c.restore()
def africa(st=None):
    from shapely.geometry import box
    from shapely.ops import unary_union
    from shapely.prepared import prep
    D=[5.4,6.2,5.6,5.6,5.8,5.6,5.6,6.2,6.2,4.4]; TT=zeit(D); wd=world(); C0=(17,2.5); rnd=random.Random(12); PJ=lambda lo,la: geo.laea(np.array([[lo,la]],'f8'),*C0)[0]
    kong=tuple(PJ(23.6,-2.6)+[0,60]); saha=tuple(PJ(14,23)+[0,-150]); MI_=(150,400)
    cam=Cam(C0,MI_,[11800]); cam.R+=Cam(C0,kong,[4500,7600]).R+Cam(C0,saha,[6300,8600]).R
    ST=[(10700,10300,MI_),(10300,9900,MI_),(10200,9900,MI_),(9900,9700,MI_),(9900,10200,MI_),(4300,3950,kong),(6100,5700,saha),(10600,10300,MI_),(10300,9900,MI_),(10300,9700,MI_)]
    # Laender in km um C0, flaechentreu
    LA={}
    for m,co in AFR.items():
        r=[geo.laea(q,*C0) for q in (wd[m]+(wd['Somaliland'] if m=='Somalia' else [])) if q[:,1].min()>-36]
        if m=='Somalia': r=[np.array(p.exterior.coords) for p in geo.polys(unary_union([Polygon(z).buffer(6) for z in r]).buffer(-5))]
        LA[m]=sorted(r,key=lambda z:-np.ptp(z[:,0])*np.ptp(z[:,1]))
    assert len(LA)==54
    FL_={m:sum(Polygon(z).buffer(0).area for z in r) for m,r in LA.items()}; REIHE=sorted(LA,key=lambda m:-FL_[m]); NS=sorted(LA,key=lambda m:LA[m][0][:,1].mean()); STA={m:.95+.036*NS.index(m) for m in LA}
    U=unary_union([Polygon(z).buffer(6) for r in LA.values() for z in r]+[Polygon(geo.laea(q,*C0)).buffer(6) for q in wd['W. Sahara']]).buffer(-5); UP=[p for p in geo.polys(U) if p.area>600]; UZ=[np.array(p.exterior.coords) for p in UP]; FEST=max(UP,key=lambda p:p.area); pf=prep(FEST); pu_=prep(U); pi_=prep(U.buffer(-45)); AG=U.area
    print('Afrika Mio km2',round(AG/1e6,2))
    # Baender mit exaktem Flaechenanteil (USA, China, Indien an 30,4 Mio km2)
    x0,y0,x1,y1=U.bounds; ys=np.linspace(y0,y1,400); cu=np.array([U.intersection(box(x0,y0,x1,y)).area for y in ys])/AG; sch=[float(np.interp(v,cu,ys)) for v in (9.5/30.4,19.1/30.4,22.4/30.4)]
    BD=[]
    for (a,b),co,n in zip(((y0,sch[0]),(sch[0],sch[1]),(sch[1],sch[2]),(sch[2],y1)),('us','cn','in',None),('USA','CHINA','INDIA',None)): BD.append(([np.array(p.exterior.coords) for p in geo.polys(U.intersection(box(x0-9,a,x1+9,b))) if p.area>600],co,n,a,b))
    # Lichter: grosse Staedte und Streuung
    ORT=[(31.2,30,22),(3.4,6.5,17),(15.3,-4.3,17),(28,-26.2,10),(13.2,-8.8,10),(39.2,-6.8,8),(32.5,15.6,6),(-4,5.3,6),(36.8,-1.3,6),(38.7,9,6),(3,36.7,3),(-7.6,33.6,4),(8.5,12,4),(7.5,9,4),(3.9,7.4,4),(-17.4,14.7,3.5),(-.2,5.6,3),(-1.6,6.7,3.5),(-8,12.6,3),(-1.5,12.4,3),(32.6,.3,4),(18.4,-33.9,5),(31,-29.9,3.5),(28.3,-15.4,3),(31,-17.8,2.5),(47.5,-18.9,4),(45.3,2,2.8),(10.2,36.8,2.5),(13.2,32.9,2),(20,32.1,1.5),(9.7,4,4),(11.5,3.9,4.5),(15,12.1,2),(29.9,31.2,5.5),(27.5,-11.7,3),(30,-2,2),(23.6,-6.1,3),(32.6,-26,2.5),(2.1,13.5,1.6),(-13.7,9.5,2.2),(-10.8,6.3,1.8),(17.1,-22.6,1),(25.9,-24.7,1),(-15.9,18.1,1.4),(2.4,6.4,2),(39.7,-4,1.5),(33.8,-13.9,1.4),(35,-15.8,1),(-5,34,1.5),(34.6,31.1,1),(32.9,24.1,1.2),(31.7,26.6,2),(30.8,29.3,2.5),(31.4,30.8,4)]
    LI=[]
    for lo,la,g in ORT:
        p=PJ(lo,la); LI.append((*p,3.2+g*.42,rnd.uniform(0,1),1)); 
        for _ in range(int(g*3)): 
            q=(p[0]+rnd.gauss(0,150),p[1]+rnd.gauss(0,150))
            if pf.contains(Point(q)): LI.append((*q,rnd.uniform(1.2,2.6),rnd.uniform(.1,1),.8))
    DI=[(3,14,-4,14),(3,11,5,12),(28,34,-4,2),(35,41,5,12),(34,40,-3,0),(-16,-3,6,14),(31,31.6,24,31),(-8,9,33.5,36.5),(27,32,-30,-23),(30,36,-17,-11),(12,26,-12,2),(8,16,3,12),(45,49,-24,-15),(29,35,9,15)]
    DI=[(3,14,4.5,13)]*5+DI[2:]+[(36.5,40,6,12)]*3+[(29,32,-4,1)]*2
    for k in range(900):
        a,b,d,e=rnd.choice(DI); q=PJ(rnd.uniform(a,b),rnd.uniform(d,e))
        if pu_.contains(Point(q)): LI.append((*q,rnd.uniform(.8,2.2),rnd.uniform(.05,1),.7))
    # Menschen-Raster
    GI=[]; g=300
    for j,Y in enumerate(np.arange(y0+90,y1,g*1.12)):
        for X in np.arange(x0+60+(j%2)*g/2,x1,g):
            if pi_.contains(Point(X,Y)): GI.append((X,Y,rnd.random()))
    od=list(range(len(GI))); rnd.shuffle(od); JU=set(od[:len(GI)//2])
    GR=[('Marhaba!',29,27,1),('Azul!',2,31,-1),('Nanga def?',-13.5,17,-1),('Sannu!',9,14.5,1),('Selam!',38.5,10.5,1),('Akwaaba!',-3,4.5,-1),('Mbote!',17,.5,-1),('Jambo!',35.5,-4,1),('Muraho!',28.5,3.5,1),('Mhoro!',30,-17,1),('Salama!',46.5,-19.5,1),('Dumela!',21.5,-22,-1),('Sawubona!',27,-29.5,-1)]
    FB=[(1,.42,.35),(.35,.85,.5),(.35,.75,1),(1,.78,.25),(.85,.5,1),(1,.55,.75)]; PU=[]
    while len(PU)<2000:
        X,Y=rnd.uniform(x0,x1),rnd.uniform(y0,y1)
        if pf.contains(Point(X,Y)): PU.append((X,Y,rnd.uniform(.2,3.2),rnd.choice(FB)))
    KR=[(rnd.uniform(-math.pi,0) if k%3 else rnd.uniform(0,math.pi),rnd.uniform(230,900),rnd.uniform(16,40),rnd.uniform(0,3.2),rnd.uniform(-1,1),rnd.uniform(.35,1)) for k in range(80)]
    # Solarfelder in der Sahara
    PA=[]; gs=118
    for X in np.arange(saha[0]-2900,saha[0]+2900,gs):
        for Y in np.arange(saha[1]-1200,saha[1]+1500,gs):
            if pf.contains(box(X-20,Y-20,X+gs,Y+gs)): PA.append((X,Y))
    SAH=prep(Polygon([PJ(*z) for z in ((-12,18.5),(-15.5,21.5),(-12.5,27),(-7,29.3),(-1,31.8),(8,31.9),(13,30.5),(20,29.8),(25,30.3),(31,28.8),(32.8,25.5),(35,20.5),(31,17.6),(24,18),(17,17.3),(9,17.4),(1,16.6),(-6,17.8))])); PA=[p for p in PA if SAH.contains(Point(p[0]+gs/2,p[1]+gs/2))]; pc=PJ(13,25)
    HS=[(-7.6,33.6),(3,36.7),(10.2,36.8),(13.2,32.9),(31.2,30),(-17.4,14.7),(-4,5.3),(-.2,5.6),(3.4,6.5),(7.5,9),(11.5,3.9),(15,12.1),(32.5,15.6),(38.7,9),(45.3,2),(36.8,-1.3),(32.6,.3),(30,-2),(39.2,-6.8),(15.3,-4.3),(13.2,-8.8),(28.3,-15.4),(31,-17.8),(32.6,-26),(47.5,-18.9),(28,-26.2),(18.4,-33.9),(17.1,-22.6),(25.9,-24.7),(-8,12.6),(-1.5,12.4),(2.1,13.5),(-15.9,18.1),(-13.7,9.5),(18.6,4.4),(9.4,.4),(33.8,-13.9)]; HP=[PJ(*h) for h in HS]
    KA=[]; ein={HS.index((31.2,30))}
    while len(ein)<len(HS): # kuerzeste Verbindungen zuerst: Baum ab Kairo, dann Querverbindungen
        d,a,b=min((math.dist(HP[a],HP[b]),a,b) for a in ein for b in range(len(HS)) if b not in ein); KA.append((a,b)); ein.add(b)
    nb=len(KA); KA+=[(a,b) for a in range(len(HS)) for b in range(a) if 900<math.dist(HP[a],HP[b])<2300 and (a,b) not in KA and (b,a) not in KA and rnd.random()<.30]
    TOP5=[('South Africa','za',489,(28.5,-29.5)),('Egypt','eg',443,(32.6,25.6)),('Nigeria','ng',387,(12.2,8.3)),('Algeria','dz',332,(6.5,25.5)),('Morocco','ma',196,(-10.8,30))]
    ev=[(1.0,'whoosh',.5),(3.3,'boom',.6)]+[(t,'whoosh',.7) for t in TT[1:-1]]+[(TT[1]+.7+.75*k,'pop',.6) for k in range(3)]+[(TT[2]+.4,'ding',.4),(TT[3]+2.4,'ding',.6)]+[(TT[4]+.3+.17*k,'pop',.35) for k in range(13)]+[(TT[5]+1.0,'boom',.5),(TT[6]+1.1,'ding',.6)]+[(TT[7]+.6+.45*k,'pop',.55) for k in range(5)]+[(TT[8]+.1,'ding',.9),(TT[9]+2.9,'ding',.45)]
    def camera(t):
        i=max(j for j in range(10) if t>=TT[j]); q=t-TT[i]; a,b,z=ST[i]; w=lerp(a,b,q/D[i])
        if i: e=sm(q/.95); pa,pb,pc_=ST[i-1]; w=math.exp(lerp(math.log(pb),math.log(w),e)); z=(lerp(pc_[0],z[0],e),lerp(pc_[1],z[1],e))
        return i,q,w,z
    def at2(w,ctr):
        for rw,rc,A,B in sorted(cam.R,key=lambda r:r[0]):
            if abs(ctr[0]-rc[0])+w/2<=rw/2 and abs(ctr[1]-rc[1])+w*.98<=rw*.95: break
        k=(rw/1500)*(W/w); M=np.float32([[k,0,W/2+(rc[0]-ctr[0])*W/w-k*750],[0,k,CY+(rc[1]-ctr[1])*W/w-k*1425]]); return [cv2.warpAffine(z,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for z in (A,B)]
    def P_(Z,ctr,f): return [p for p in (pts(z,ctr,f,CY) for z in Z) if p is not None and len(p)>2]
    def flagge(c,co,bb,al=0):
        """Flagge fuellt den Rahmen; al: -1 oben links angelegt, 0 mittig"""
        s=v2.fflag(co); w_,h_=s.get_width(),s.get_height(); a,b,d,e=bb; k=max((d-a)/w_,(e-b)/h_); c.save(); c.translate(a if al else (a+d)/2-w_*k/2,b if al else (b+e)/2-h_*k/2); c.scale(k,k); c.set_source_surface(s,0,0); c.get_source().set_extend(C.EXTEND_PAD); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
    def flagge_h(c,co,a,b,e):
        """Flagge in Bandhoehe b..e ab x=a, Farben laufen seitlich weiter"""
        s=v2.fflag(co); k=(e-b)/s.get_height(); c.save(); c.translate(a,b); c.scale(k,k); c.set_source_surface(s,0,0); c.get_source().set_extend(C.EXTEND_PAD); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
    def schild(c,s,x,y,size,a,col=WHITE):
        if a<=0: return
        w_=tw(c,s,size,False)+44; c.push_group(); c.translate(x,y+20*(1-a)); rr(c,-w_/2,-size*.78,w_,size*1.5,size*.45); c.set_source_rgba(.02,.05,.13,.86); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); text(c,s,0,size*.33,size,col,False); c.pop_group_to_source(); c.paint_with_alpha(a)
    def bbx(Q): m=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); return m[:,0].min(),m[:,1].min(),m[:,0].max(),m[:,1].max()
    def gold(c,ctr,f,rel,lift,a=1,sweep=None):
        Q=P_(UZ,ctr,f); c.push_group(); raised(c,Q,None,rel,lift,0,(1,.76,.27),0,sweep); c.pop_group_to_source(); c.paint_with_alpha(a)
    def umriss(c,ctr,f,a,lw=4):
        allp(c,P_(UZ,ctr,f)); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,.83,.4,.35*a); c.set_line_width(lw*3.2); c.stroke_preserve(); c.set_source_rgba(1,.9,.6,.95*a); c.set_line_width(lw); c.stroke()
    def grenz(c,ctr,f,a):
        for r in LA.values():
            Q=P_(r,ctr,f)
            if Q: allp(c,Q); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,1,1,a); c.set_line_width(2); c.stroke()
    def frame(c,t):
        t=min(t,TT[-1]-.001); i,q,w,ctr=camera(t); f=W/w; A,B=at2(w,ctr); A=A.astype('f4')*VIG; XY=lambda p:(W/2+(p[0]-ctr[0])*f,CY+(p[1]-ctr[1])*f)
        nacht=sm(q/.7) if i==2 else 1-sm(q/.6) if i==3 else .55*sm(q/.7) if i==7 else .55*(1-sm(q/.6))+.62*sm(q/.6) if i==8 else 0
        if nacht: L=A.mean(2,keepdims=True); A=A*(1-nacht)+(L*np.array([.62,.36,.24],'f4')+A*.10)*nacht
        A=clouds(A,t,w,ctr,.34*(1-nacht)*(i in(0,1,9))); c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint(); rel=relsurf(B,1.25,1.12) if i in(0,1,5,7,9) or (i in(2,6,8) and q<.8) else None
        if i==0:
            QU=P_(UZ,ctr,f); shadow(QU,14,22,22,.6*ease((t-1)/1.5),c)
            for m in REIHE:
                u=(t-STA[m])/.38
                if u<=0: continue
                Q=P_(LA[m],ctr,f)
                klein=not Q or max(np.ptp(Q[0][:,0]),np.ptp(Q[0][:,1]))<13; k=max(.01,back(u))
                if klein:
                    x,y=XY(LA[m][0].mean(0)); c.save(); c.translate(x,y); c.scale(k,k); c.new_path(); c.arc(0,0,17,0,7); c.save(); c.clip(); flagge(c,AFR[m],(-24,-18,24,18)); c.restore(); c.new_path(); c.arc(0,0,17,0,7); c.set_source_rgb(1,1,1); c.set_line_width(3); c.stroke(); c.restore(); continue
                bb=bbx(Q); mx,my=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2; c.save(); c.translate(mx,my-26*(1-ease(u))); c.scale(k,k); c.translate(-mx,-my); allp(c,Q); c.set_line_join(C.LINE_JOIN_ROUND); c.save(); c.clip(); flagge(c,AFR[m],bb); c.restore(); allp(c,Q); c.set_source_rgba(1,1,1,.9); c.set_line_width(2.6); c.stroke()
                if u<1.6: allp(c,Q); c.set_source_rgba(1,1,1,.7*max(0,1-u/1.6)); c.fill()
                c.restore()
            c.save(); allp(c,QU); c.clip(); mult(c,rel,.62*ease((t-1)/1.5)); c.restore()
            u=(t-3.35)/.95
            if u>0:
                x,y=XY(PJ(20,4)); R=760*sm(u)+1; c.save(); c.new_path(); c.arc(x,y,R,0,7); c.clip(); gold(c,ctr,f,rel,.5,1,(t-4.1)/.9); c.restore()
                if u<1: c.save(); allp(c,QU); c.clip(); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgba(1,1,.9,.95*(1-u*.6)); c.set_line_width(16); c.stroke(); c.restore()
        if i==1:
            gold(c,ctr,f,rel,.5)
            for j,(Z,co,n,a,b) in enumerate(BD):
                u=(q-.55-.75*j)/.5; Q=P_(Z,ctr,f)
                if u<=0 or not Q: continue
                xa,ya=XY((x0,a)); xb,yb=XY((x1,b)); e=ease(u); ya=max(ya,-50)
                if co:
                    c.save(); c.translate(0,-6); allp(c,Q); c.clip(); bx=(XY((x0,0))[0],ya,XY((x1,0))[0],yb) if co!='in' else (min(z[:,0].min() for z in Q[:1]),ya,max(z[:,0].max() for z in Q[:1]),yb); dx=(1-e)*(-1 if j%2 else 1)*900; c.rectangle(dx-60,0,W+120,H) if u<1 else None
                    if u<1: c.clip()
                    c.translate(dx if u<1 else 0,0); flagge_h(c,co,bx[0]+(118 if co=='us' else 118 if co=='cn' else (bx[2]-bx[0])/2-(yb-ya)*2/3),ya,yb); mult(c,rel,.6,x=-dx if u<1 else 0); c.restore(); c.save(); c.translate(0,-6); allp(c,Q); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,.97,.86,.95*e); c.set_line_width(5); c.stroke(); c.restore()
                    lx,ly={'us':(21,24.5),'cn':(20,9.5),'in':(46.5,-4.2)}[co]; X,Y=XY(PJ(lx,ly)); schild(c,n,X,Y,50 if co!='in' else 42,ease((u-.6)/.6))
                else: X,Y=XY(PJ(23.5,-21)); schild(c,'26% left',X,Y,50,e,GOLD)
        if i==2:
            if q<.6: gold(c,ctr,f,rel,.5,1-sm(q/.6))
            umriss(c,ctr,f,sm((q-.3)/.6),3); c.save(); c.set_operator(C.OPERATOR_ADD)
            for x,y,z,s,g_ in LI:
                a=ease((q-.35-s*2.4)/.5)*g_
                if a>0:
                    X,Y=XY((x,y)); r=z*4.6*(.92+.08*math.sin(t*5+s*40)); G_=C.RadialGradient(X,Y,0,X,Y,r); G_.add_color_stop_rgba(0,1,.95,.72,a); G_.add_color_stop_rgba(.22,1,.76,.28,.62*a); G_.add_color_stop_rgba(1,1,.5,.05,0); c.set_source(G_); c.new_path(); c.arc(X,Y,r,0,7); c.fill()
            c.restore()
            for j in range(5):
                u=back((q-1.6-.13*j)/.35)
                if q>1.6+.13*j: g_=sm((q-2.9)/.4) if j==0 else 0; person(c,92+j*78,1050,.92*max(.01,u)*(1+.22*g_*(1 if q<9 else 0)),[lerp(a,b,g_) for a,b in zip((.80,.86,.95),GOLD)])
        if i==3:
            a0=sm(q/.5); umriss(c,ctr,f,1,3); allp(c,P_(UZ,ctr,f)); c.set_source_rgba(.02,.05,.13,.50*a0); c.fill()
            for j,(x,y,s) in enumerate(GI):
                X,Y=XY((x,y)); u=(q-.15-1.3*(y-y0)/(y1-y0))/.35
                if u>0: g_=sm((q-2.2-s*.7)/.35) if j in JU else 0; person(c,X,Y,.25*max(.02,back(u))*(1+.5*math.sin(math.pi*g_)),[lerp(a,b,g_) for a,b in zip((.86,.90,.96),(.36,.95,.50))])
        if i==4:
            umriss(c,ctr,f,1,3)
            for x,y,s,co in PU:
                a=ease((q-s)/.3)
                if a>0: X,Y=XY((x,y)); c.new_path(); c.arc(X,Y,3.6*a,0,7); c.set_source_rgba(*co,.9); c.fill()
            for j,(s_,lo,la,sd) in enumerate(GR):
                u=(q-.3-.17*j)/.4
                if u<=0: continue
                X,Y=XY(PJ(lo,la)); k=max(.01,back(u)); bw=tw(c,s_,40,False)+44; co=FB[j%6]; wob=3*math.sin(t*2.4+j); dx=max(20-(X-bw/2+sd*26),0)-max(X+bw/2+sd*26-(W-20),0); c.save(); c.translate(X,Y); c.scale(k,k); c.translate(0,wob)
                for o,cc,al in ((7,(0,0,.05),.5),(0,co,1)): rr(c,-bw/2+sd*26+dx+o*.6,-92+o,bw,66,28); c.set_source_rgba(*cc,al); c.fill(); c.move_to(-13+o*.6,-32+o); c.line_to(15+o*.6,-32+o); c.line_to(0+o*.6,-2+o); c.close_path(); c.fill()
                rr(c,-bw/2+sd*26+dx+6,-88,bw-12,26,13); c.set_source_rgba(1,1,1,.20); c.fill(); text(c,s_,sd*26+dx,-45,40,(.04,.06,.15),False); c.restore()
        if i==5:
            grenz(c,ctr,f,.45*sm((q-.3)/.6)); Q=P_(LA['Dem. Rep. Congo'],ctr,f); x,y=XY(kong); y-=34; u=(q-.55)/.45
            if u>0: raised(c,Q,'cd',rel,.8*back(u),0,(.5,.5,.5),1,(q-1.0)/.9)
            e=sm((q-.6)/2.4); R=378; a=ease((q-.7)/.4); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgba(.02,.05,.13,.72*a); c.set_line_width(40); c.stroke(); c.set_line_cap(C.LINE_CAP_ROUND)
            if e>0: 
                for lw,al in ((52,.22),(28,1)): c.new_path(); c.arc(x,y,R,-math.pi/2,-math.pi/2+2*math.pi*.73*e); c.set_source_rgba(.25,.55,1,al*a); c.set_line_width(lw); c.stroke()
                b_=-math.pi/2+2*math.pi*.73*e; hx,hy=x+R*math.cos(b_),y+R*math.sin(b_); G_=C.RadialGradient(hx,hy,0,hx,hy,52); G_.add_color_stop_rgba(0,1,1,1,1); G_.add_color_stop_rgba(.4,.6,.8,1,.6); G_.add_color_stop_rgba(1,.3,.6,1,0); c.set_source(G_); c.new_path(); c.arc(hx,hy,52,0,7); c.fill()
            for an,v,z,s,dr,hl in KR: # Kobalt-Kristalle
                u=(q-1.0-s)/1.9
                if not 0<u<1: continue
                X=x+math.cos(an)*v*.8*u; Y=y+math.sin(an)*v*.62*u+330*u*u-90*u; al=min(1,u*8)*min(1,(1-u)*4); c.save(); c.translate(X,Y); c.rotate(dr*3*u+an); c.scale(z/20,z/20)
                for P,cc in (([(0,-26),(-14,-8),(-10,20),(0,28)],(.10,.24,.80)),([(0,-26),(14,-8),(10,20),(0,28)],(.28,.52,1)),([(0,-26),(-14,-8),(0,-2),(14,-8)],(.70,.86,1))): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgba(*[min(1,k*(.8+.4*hl)) for k in cc],al); c.fill()
                c.restore()
        if i==6:
            sx,sy=lerp(250,800,sm(q/D[6])),500; px,py=XY(pc); c.save(); c.set_operator(C.OPERATOR_ADD); a=ease(q/.7)
            for k in range(16):
                b_=k*math.pi/8+t*.10; c.new_path(); c.move_to(sx,sy); c.line_to(sx+1500*math.cos(b_-.055),sy+1500*math.sin(b_-.055)); c.line_to(sx+1500*math.cos(b_+.055),sy+1500*math.sin(b_+.055)); c.close_path(); G_=C.RadialGradient(sx,sy,60,sx,sy,900); G_.add_color_stop_rgba(0,1,.80,.35,.34*a); G_.add_color_stop_rgba(1,1,.6,.1,0); c.set_source(G_); c.fill()
            c.restore(); g_=gs*f
            for X0,Y0 in PA:
                d=math.dist((X0,Y0),pc)/1000; u=(q-.6-d*.75)/.4
                if u<=0: continue
                X,Y=XY((X0,Y0)); k=max(.01,back(u)); z=g_*.80; gl_=math.exp(-((X-sx+(Y-900)*.35)/85)**2); c.save(); c.translate(X+g_/2,Y+g_/2); c.scale(k,k); c.rectangle(-z/2+3,-z/2+4,z,z); c.set_source_rgba(0,0,.05,.5); c.fill(); G_=C.LinearGradient(-z/2,-z/2,z/2,z/2); G_.add_color_stop_rgb(0,.16+.8*gl_,.36+.6*gl_,.80+.1*gl_); G_.add_color_stop_rgb(1,.05+.8*gl_,.13+.65*gl_,.42+.3*gl_); c.set_source(G_); c.rectangle(-z/2,-z/2,z,z); c.fill_preserve(); c.set_source_rgba(.85,.92,1,.9); c.set_line_width(1.6); c.stroke(); c.move_to(0,-z/2); c.line_to(0,z/2); c.move_to(-z/2,0); c.line_to(z/2,0); c.set_source_rgba(.75,.87,1,.55); c.set_line_width(1.1); c.stroke(); c.restore()
            for r,al in ((190,.30),(120,.55)): G_=C.RadialGradient(sx,sy,20,sx,sy,r); G_.add_color_stop_rgba(0,1,.9,.5,al*a); G_.add_color_stop_rgba(1,1,.6,.1,0); c.set_source(G_); c.new_path(); c.arc(sx,sy,r,0,7); c.fill()
            G_=C.RadialGradient(sx-14,sy-16,4,sx,sy,66*back(q/.5)+1); G_.add_color_stop_rgb(0,1,1,.86); G_.add_color_stop_rgb(.7,1,.86,.36); G_.add_color_stop_rgb(1,1,.70,.16); c.set_source(G_); c.new_path(); c.arc(sx,sy,66*max(.01,back(q/.5)),0,7); c.fill()
        if i==7:
            umriss(c,ctr,f,.7*sm(q/.5),2.5); grenz(c,ctr,f,.28*sm(q/.5))
            for j,(m,co,_,_) in enumerate(TOP5):
                u=(q-.5-.45*j)/.4; Q=P_(LA[m][:1],ctr,f)
                if u>0: raised(c,Q,co,rel,.6*back(u),0,(.5,.5,.5),1,(u-.8)/2)
            for m in ('Lesotho',):
                if q>.9: allp(c,P_(LA[m],ctr,f)); c.set_source_rgb(.13,.14,.2); c.fill()
            for j,(m,co,g_,o) in enumerate(TOP5): # Muenzstapel, Hoehe nach Wirtschaftsleistung
                u=(q-.8-.45*j)/1.1
                if u<=0: continue
                X,Y=XY(PJ(*o)); n=int(round(g_/24*sm(u)))
                for k in range(n):
                    yy=Y+24-k*7.6; c.save(); c.translate(X,yy); c.scale(.76,.33)
                    c.new_path(); c.arc(0,14,31,0,7); c.set_source_rgb(.55,.34,.06); c.fill(); c.new_path(); c.arc(0,0,31,0,7); c.set_source_rgb(1,.80,.30); c.fill_preserve(); c.set_source_rgb(.72,.47,.10); c.set_line_width(3); c.stroke(); c.new_path(); c.arc(0,0,20,0,7); c.set_source_rgb(1,.90,.52); c.fill(); c.restore()
        if i==8:
            if q<.6: grenz(c,ctr,f,.28*(1-q/.6))
            umriss(c,ctr,f,1,3.5); allp(c,P_(UZ,ctr,f)); c.set_source_rgba(1,.76,.27,.10+.22*sm((q-3.3)/1)); c.fill()
            for k,(a,b) in enumerate(KA):
                s=.35+(2.2*k/nb if k<nb else 2.4+1.2*(k-nb)/max(1,len(KA)-nb)); u=sm((q-s)/.45)
                if u<=0: continue
                xa,ya=XY(HP[a]); xb,yb=XY(HP[b]); d=math.hypot(xb-xa,yb-ya); mx,my=(xa+xb)/2+(ya-yb)*.16,(ya+yb)/2+(xb-xa)*.16-d*.08; bz=lambda v:((1-v)**2*xa+2*v*(1-v)*mx+v*v*xb,(1-v)**2*ya+2*v*(1-v)*my+v*v*yb); n=max(2,int(14*u)); hell=k<nb
                for lw,cc in ((9,(.3,1,.55,.16)),(3.2 if hell else 2,(.55,1,.70,.95 if hell else .55))): c.new_path(); [c.line_to(*bz(u*h_/n)) for h_ in range(n+1)]; c.set_source_rgba(*cc); c.set_line_width(lw); c.stroke()
                if u>=1: v=(t*.55+k*.37)%1; X,Y=bz(v); c.new_path(); c.arc(X,Y,6,0,7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgba(.05,.05,.1,.6); c.set_line_width(2); c.stroke()
            for k,p in enumerate(HP):
                X,Y=XY(p); a=ease((q-.2-k*.05)/.3)
                if a>0: c.new_path(); c.arc(X,Y,9*a,0,7); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(.10,.62,.32); c.set_line_width(4); c.stroke()
        if i==9:
            pu=.5+.5*math.sin(q*3.2-1.5); gold(c,ctr,f,rel,.45+.35*pu,ease(q/.5),((q-.6)%1.9)/1.1); x,y=XY(PJ(19,2)); sparks(c,x,y,(q-.35)/1.5,5,70)
        topbar(c); bottom(c); T1,T2,tq=(('But here is',WHITE),('the problem!',(1,.5,.4)),q+.05) if i==7 else (('But it has',WHITE),('already started!',GREEN),q+.05) if i==8 else (('What if Africa',WHITE),('were ONE country?',GOLD),t+.5 if i<7 else 9); lines(c,[T1,T2],238,tq,84,96)
        if i==0: lines(c,[(f'{sum(t>=s for s in STA.values())} countries',WHITE),('become ONE giant nation',GOLD)] if t>3.3 else [(f'{sum(t>=s for s in STA.values())} countries',WHITE)],1330,t-.95 if t<3.3 else min(9,t-3.0) if t>3.75 else (t-3.3)+.12+0 if 0 else 9 if t>3.9 else max(.36,t-3.3),88,92); src(c,'54 African members of the United Nations')
        if i==1: lines(c,[(f'{30.4*ease((q-.1)/2.6):.0f} million km²',GOLD),('USA + China + India fit inside',WHITE)],1320,q-.1,84,90); src(c,'Flags show the share of area · Scientific American')
        if i==2: lines(c,[(f'{1.58*ease((q-.3)/2.8):.2f} billion people',GOLD),('almost 1 in 5 humans on Earth',WHITE)],1320,q-.2,84,90); src(c,'Lights: illustration · Worldometer (UN data), Pew Research')
        if i==3: lines(c,[('Half of all people would be',WHITE),('younger than 20',GREEN)],1320,q-.2,80,90); src(c,'Median age 19.5 years · Worldometer (UN data)')
        if i==4: lines(c,[(f'{int(2000*ease((q-.2)/3)):,}+ languages',GOLD),('a third of all on Earth',WHITE)],1320,q-.2,88,90); src(c,'Which hello do you know? · Christian Science Monitor')
        if i==5: lines(c,[(f"{int(round(73*sm((q-.6)/2.4)))}% of the world’s cobalt",(.55,.78,1)),('comes from DR Congo',WHITE)],1320,q-.3,84,90); src(c,'Mine production, 2025 · US Geological Survey')
        if i==6: lines(c,[(f"{int(round(60*sm((q-.5)/2.4)))}% of the world’s",GOLD),('best solar spots are here',WHITE)],1320,q-.2,84,90); src(c,'Panels: illustration · International Energy Agency')
        if i==7: lines(c,[('Just 5 of 54 countries earn',WHITE),('about HALF of the money',GOLD)],1320,q-.2,80,90); src(c,'Share of total GDP, 2026 · Worldometer (IMF data)')
        if i==8: lines(c,[('Its free trade area has more',WHITE),('countries than any other',GREEN)],1320,q-.2,80,90); src(c,'Lines: illustration · AfCFTA, African Union')
        if i==9: lines(c,[('Could it work?',GOLD),('Yes or no? Comment!',WHITE)],1330,q+.2,88,92); v2.brand(c,1590)
    v2.AKZENT2=TT[9]+.8+.7 # Guthaben fuer Stimme fehlte: nur Musik und Text
    S=[(0,1.9),(0,3.7),(0,5.0),(1,1.6),(1,4.5),(2,1.2),(2,4.8),(3,1.2),(3,4.6),(4,1.4),(4,4.8),(5,1.8),(5,4.4),(6,1.4),(6,4.6),(7,1.6),(7,5),(8,1.6),(8,5.4),(9,1.4),(5,.45),(6,.4),(7,.4)]
    serie('/home/claude/prod/v3/w4.mp4',TT[-1],frame,ev,TT[7]+.1,'4','w4',st and [TT[a]+b for a,b in S],[('Africa were',WHITE),('ONE country?',WHITE)],18,4)
# ---------- Folge w5: einmal um den Aequator ----------
KM=111.32
class Band:
    """durchgehende Reliefkarte entlang des Aequators (Plattkarte, dort unverzerrt); lon laeuft ueber 180 weiter"""
    def __init__(s):
        T,R=v3.tex(); s.T=np.concatenate([T,T[:,:4500]],1); s.R=np.concatenate([R,R[:,:4500]],1); s.H=[cv2.resize(z,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for z in (s.T,s.R)]
    def at(s,w,lon,lat=0.):
        k=W/w*KM/30; T,R,p=(s.T,s.R,30.) if k>.7 else (*s.H,15.); k=k if p==30 else k*2; l0=(lon-w/2/KM+180)%360; x0=l0*p-.5; y0=(90-lat)*p-.5; a=int(x0)-3; b=int(x0+W/k)+4; a=max(0,a); c0=max(0,int(y0-CY/k)-3); d0=min(T.shape[0],int(y0+(H-CY)/k)+4)
        M=np.float32([[k,0,-(x0-a)*k],[0,k,CY-(y0-c0)*k]]); f=cv2.INTER_CUBIC if k>1.3 else cv2.INTER_LINEAR
        return [cv2.warpAffine(z[c0:d0,a:b],M,(W,H),flags=f,borderMode=cv2.BORDER_REPLICATE) for z in (T,R)]
def glied(c,P,lw,col):
    c.new_path(); [c.line_to(*p) for p in P]; c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(lw); c.set_source_rgb(*col); c.stroke()
def wanderer(c,x,y,k,ph,ri=1,rad=False):
    """Figur in Seitenansicht, Fuesse bei (x,y), etwa 160*k hoch; ph=Schrittphase; rad=auf dem Fahrrad"""
    DK=(.03,.06,.16); c.save(); c.translate(x,y); c.scale(k*ri,k); teile=[]
    if not rad:
        c.save(); c.scale(1,.28); c.new_path(); c.arc(0,4,46,0,7); c.restore(); c.set_source_rgba(0,0,.05,.45); c.fill()
    bob=0 if rad else -3*abs(math.sin(ph)); hip=(-14,-70) if rad else (0,-66+bob); sch=(12,-112) if rad else (5,-116+bob); kopf=(24,-140) if rad else (10,-146+bob)
    def bein(a):
        if rad:
            f=(math.cos(a)*13,-26+math.sin(a)*13); mx,my=(hip[0]+f[0])/2,(hip[1]+f[1])/2; dx,dy=f[0]-hip[0],f[1]-hip[1]; d=math.hypot(dx,dy); h=math.sqrt(max(0,31**2-(d/2)**2)); kn=(mx-dy/d*h*-1,my+dx/d*h*-1); kn=kn if kn[0]>mx else (2*mx-kn[0],2*my-kn[1]); return [hip,kn,f]
        o=.52*math.sin(a); b=.12+.75*max(0,math.cos(a)); kn=(hip[0]+33*math.sin(o),hip[1]+33*math.cos(o)); f=(kn[0]+33*math.sin(o-b),kn[1]+33*math.cos(o-b)); return [hip,kn,f,(f[0]+10,f[1]+1)]
    def arm(a):
        if rad: return [sch,(30,-90),(44,-84)]
        o=-.5*math.sin(a); e=(sch[0]+24*math.sin(o),sch[1]+4+24*math.cos(o)); return [sch,e,(e[0]+22*math.sin(o+.6),e[1]+22*math.cos(o+.6))]
    if rad:
        for lw,co in ((13,DK),(6,(1,1,1))):
            for wx in (-42,42): c.new_path(); c.arc(wx,-26,27,0,7); c.set_line_width(lw); c.set_source_rgb(*co); c.stroke()
            for P in ([(-42,-26),(-14,-60),(34,-62),(0,-26),(-42,-26)],[(0,-26),(-14,-64)],[(42,-26),(34,-66),(44,-82)]): glied(c,P,lw,co if co==DK else GOLD)
        for wx in (-42,42):
            for j in range(3): a=ph+j*math.pi/3; c.new_path(); c.move_to(wx-25*math.cos(a),-26-25*math.sin(a)); c.line_to(wx+25*math.cos(a),-26+25*math.sin(a)); c.set_line_width(1.6); c.set_source_rgba(1,1,1,.7); c.stroke()
    teile=[(bein(ph+math.pi),13,(.42,.50,.66)),(arm(ph+math.pi),10,(.70,.42,.10)),([hip,sch],25,(1,.62,.16)),(bein(ph),14,(.72,.80,.93)),(arm(ph),10,(1,.80,.40))]
    def pack(col,g): rr(c,sch[0]-36-g,sch[1]-6-g,24+2*g,46+2*g,9+g); c.set_source_rgb(*col); c.fill()
    pack(DK,5)
    for P,lw,co in teile: glied(c,P,lw+10,DK)
    c.new_path(); c.arc(*kopf,23,0,7); c.set_source_rgb(*DK); c.fill()
    pack((.88,.28,.22),0)
    for P,lw,co in teile: glied(c,P,lw,co)
    c.new_path(); c.arc(*kopf,18,0,7); c.set_source_rgb(1,.86,.70); c.fill(); c.new_path(); c.arc(kopf[0],kopf[1]-2,19,math.pi,2*math.pi); c.close_path(); c.set_source_rgb(.88,.28,.22); c.fill(); glied(c,[(kopf[0]+4,kopf[1]-3),(kopf[0]+27,kopf[1]-2)],6,(.88,.28,.22)); c.restore()
def segler(c,x,y,k,t,ri=1):
    """Segelboot mit Bugwelle"""
    c.save(); c.translate(x,y); c.scale(k*ri,k)
    for j in range(3): u=(t*.7+j/3)%1; c.save(); c.translate(-20-70*u,8); c.scale(1,.3); c.new_path(); c.arc(0,0,16+34*u,0,7); c.restore(); c.set_source_rgba(.85,.97,1,.75*(1-u)); c.set_line_width(3); c.stroke()
    c.translate(0,3*math.sin(t*4)); c.rotate(.07*math.sin(t*2.7)); DK=(.03,.06,.16)
    def form(P): c.new_path(); [c.line_to(*p) for p in P]; c.close_path()
    R=[(-52,-16),(58,-16),(38,10),(-38,10)]; S1=[(-4,-128),(-4,-24),(-50,-24)]; S2=[(5,-116),(5,-24),(50,-24)]
    for P in (R,S1,S2): form(P); c.set_source_rgb(*DK); c.set_line_width(11); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    form(R); c.set_source_rgb(.62,.30,.12); c.fill(); c.rectangle(-48,-16,102,7); c.set_source_rgb(1,.90,.70); c.fill(); form(S1); c.set_source_rgb(1,1,1); c.fill(); form(S2); c.set_source_rgb(*GOLD); c.fill(); c.restore()
def berg(n=1160,HO=640):
    """verschneiter Vulkan, schraeg von vorn; liefert Bild und Wegprofil (auf der Suedseite)"""
    m=int(n*.62); yy,xx=np.mgrid[0:m,0:n].astype('f4'); X=(xx-n/2)/(n/2); Y=(yy-m/2)/(m/2); r=np.sqrt(X*X+Y*Y); an=np.arctan2(Y,X); a=noise(m,n,260,71)-.5; b=noise(m,n,70,72)-.5; ri=np.abs(np.sin(an*4.5+a*7))**.7
    h=np.clip(1-r,0,1); h=h**1.45*(1+.16*(1-ri)*np.clip(r*3,0,1))+(.17*a+.075*b)*np.clip(1-r,0,1)**.8*np.clip(r*4,.25,1); h=np.clip(h,0,None); gy,gx=np.gradient(cv2.GaussianBlur(h,(0,0),1.2)*n*.5); li=np.clip(.70-gx*.42+gy*-.10,.20,1.35)[...,None]
    s=np.clip((h-.36-.22*a-.18*b)*9,0,1)[...,None]; fels=np.array([62,84,104],'f4')*(.8+.6*(noise(m,n,30,73)))[...,None]; gr=np.array([48,98,72],'f4'); g=np.clip((.20-h)*7,0,1)[...,None]; col=(fels*(1-g)+gr*g)*(1-s)+np.array([255,247,238],'f4')*s; col=np.clip(col*li+np.array([26,14,4],'f4')*(1-li)*s*2,0,255); al=np.clip((1-r)*3.2,0,1)**1.3
    top=int(HO*1.05); hh=top+int(m*.45)+4; I=np.zeros((hh,n,4),'f4'); Yy=np.arange(hh)[:,None]
    for j in range(m):
        b0=top+j*.45; ys=b0-h[j]*HO; k=(Yy>=ys[None])&(Yy<=b0+1)&(al[j][None]>0); A=al[j][None,:,None]; q=np.concatenate([col[j],np.full((n,1),255,'f4')],1)[None]; y0=max(0,int(ys.min())-1); y1=int(b0)+3; sl=I[y0:y1]; sl[:]=np.where(k[y0:y1][...,None],sl*(1-A)+q*A,sl)
    jf=int(m*.60); prof=cv2.GaussianBlur((h[jf]*HO).reshape(1,-1),(0,0),7)[0]; basis=top+jf*.45; I=np.ascontiguousarray(np.clip(I,0,255).astype('u1')); return C.ImageSurface(C.FORMAT_ARGB32,n,hh,data=bytearray(I.tobytes()),stride=n*4),prof,basis,n
def equator(st=None):
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    D=[5.4,5.8,5.6,6.2,5.4,5.8,5.8,5.8,6.4,4.4]; TT=zeit(D); wd=world(); BM=Band(); LY=CY+70; rnd=random.Random(21); HI=(.35,.78,1); ROT=(1,.5,.4)
    # Land/Meer genau auf dem Aequator, zur Kontrolle der 78 Prozent
    lin=LineString([(-180,0),(180,0)]); LAND=[]
    for m,r in wd.items():
        if m=='Antarctica': continue
        for q in r:
            if q[:,1].min()<0<q[:,1].max() and np.ptp(q[:,0])<350:
                z=Polygon(q).buffer(0).intersection(lin); LAND+=[g.bounds[::2] for g in (z.geoms if hasattr(z,'geoms') else [z]) if not g.is_empty]
    LAND.sort(); la_=sum(b-a for a,b in LAND)/360; print('Meer auf dem Aequator %.1f %%'%(100*(1-la_)))
    an_land=lambda lo: any(a-.4<=((lo+180)%360-180)<=b+.4 for a,b in LAND)
    # Laender: (Name, Code, Laenge beim Betreten)
    KI=[('Ecuador','ec',-80.0),('Colombia','co',-75.5),('Brazil','br',-69.4),('São Tomé','st',6.5),('Gabon','ga',9.4),('Congo','cg',13.9),('DR Congo','cd',17.8),('Uganda','ug',29.8),('Kenya','ke',34.0),('Somalia','so',41.0),('Maldives','mv',73.2),('Indonesia','id',109.2),('Kiribati','ki',173.6)]
    KM_=lambda q,off=0: np.stack([(q[:,0]+off)*KM,-q[:,1]*KM],1)
    G_={}
    for n,o in (('Ecuador',0),('Colombia',0),('Brazil',0),('Gabon',0),('Congo',0),('Dem. Rep. Congo',0),('Uganda',0),('Kenya',0),('Indonesia',0),('Somalia',0)):
        r=[q for q in wd[n]+(wd['Somaliland'] if n=='Somalia' else []) if not (n=='Ecuador' and q[:,0].min()<-85)]; Z=[KM_(q) for q in r]
        if n=='Somalia': Z=[np.array(p.exterior.coords) for p in geo.polys(unary_union([Polygon(z).buffer(6) for z in Z]).buffer(-5))]
        G_[n]=sorted(Z,key=lambda z:-np.ptp(z[:,0])*np.ptp(z[:,1]))[:60]
    ALLE=[]
    for m,r in wd.items():
        if m!='Antarctica': ALLE+=[KM_(q,o) for q in r if len(q)>12 and np.ptp(q[:,0])<300 and q[:,1].min()<48 and q[:,1].max()>-48 for o in ((0,360) if q[:,0].mean()<-60 else (0,))]
    FL=[np.array(z) for z in json.load(open('kongo.json'))]
    FL=np.concatenate(FL); FK=np.stack([FL[:,0]*KM,-FL[:,1]*KM],1); FS=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(FK,axis=0),axis=1))]); X2=[(i,FK[i]) for i in range(len(FK)-1) if FK[i][1]*FK[i+1][1]<=0 and FK[i][1]!=FK[i+1][1]]; print('Kongo quert den Aequator bei',[round(p[0]/KM,2) for _,p in X2]); X2=sorted(X2,key=lambda z:z[1][0])[:1]+sorted(X2,key=lambda z:z[1][0])[-1:]
    BG,PR,BA_,BN=berg(); BS=.50
    # je Szene: Kamera (Laenge von/bis, Breite von/bis), Figur (Laenge von/bis)
    KA={1:(-79.6,-78.6,1130,980,-80.3,-78.05),2:(-71,-58,3900,3700,-75.6,-54.5),3:(19.6,21.2,2500,2250,11.5,26.6),4:(37.6,38.8,2700,2500,32.6,43.6),5:(62,84,5000,5200,59,88),6:(112,163,5900,5700,107,174.6),7:(196,222,5200,4900,193,226)}
    def cam(t):
        i=max(j for j in range(10) if t>=TT[j]); q=t-TT[i]; p=q/D[i]
        if i not in KA: return i,q,None,None,None
        a,b,wa,wb,fa,fb=KA[i]; p=.985*sm(q/4.1)+.015*p if i==6 else p; lo=lerp(a,b,p); w=lerp(wa,wb,p); f=lerp(fa,fb,sm(q/(D[i]-.9)) if i==1 else p)
        if i-1 in KA:
            e=sm(q/1.15); A_=KA[i-1]; lo=lerp(A_[1],lo,e); w=math.exp(lerp(math.log(A_[3]),math.log(w),e)); w*=1+.25*math.sin(math.pi*e); f=lerp(A_[5],f,e)
        return i,q,lo,w,f
    TS=np.arange(TT[1],TT[8],.02); FS_=[cam(t)[4] for t in TS]; STP=[next((float(t) for t,f in zip(TS,FS_) if f>=lo),TT[8]) for _,_,lo in KI]; STP[0]=TT[1]+.45; print('Stempel',[round(x,1) for x in STP])
    SNOW=[(rnd.uniform(0,W),rnd.uniform(0,1),rnd.uniform(2.2,7),rnd.uniform(0,6.28),rnd.uniform(.5,1.2)) for _ in range(300)]; BL=[(rnd.uniform(-1,1),rnd.uniform(0,2.9),rnd.uniform(-1,1),rnd.uniform(-3,3)) for _ in range(26)]; STR=[(rnd.uniform(0,1),rnd.uniform(470,1230),rnd.uniform(140,460),rnd.uniform(1.1,2.4),rnd.uniform(2,6)) for _ in range(70)]; GLI=[(rnd.uniform(0,1),rnd.uniform(470,1260),rnd.uniform(14,46),rnd.uniform(0,6.28)) for _ in range(170)]
    ev=[(4.35,'ding',.7)]+[(t,'whoosh',.75) for t in TT[1:-1]]+[(x,'pop',.6) for x in STP]+[(TT[1]+4.4,'ding',.5),(TT[2]+4.2,'ding',.5),(TT[3]+2.6,'boom',.5),(TT[3]+4.3,'boom',.5),(TT[4]+2.6,'ding',.5),(TT[7]+.1,'boom',.7),(TT[8]+.1,'ding',.9),(TT[8]+5.0,'ding',.6)]
    def sterne(c,cx,cy,R):
        for x,y,r in STARS:
            if (x-cx)**2+(y-cy)**2>(R*1.12)**2: c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(1,1,1,.75); c.fill()
    def gring(c,lon,lat,R,cx,cy,a,b,col=GOLD,lw=10,al=1):
        """Linie auf dem Aequator der Kugel von Laenge a bis b, nur Vorderseite"""
        f=math.radians(lat); n=max(2,int(abs(b-a)/2)); S=[]; cur=[]
        for j in range(n+1):
            d=math.radians(lerp(a,b,j/n)-lon)
            if math.cos(d)>.02: cur.append((cx+R*1.004*math.sin(d),cy+R*1.004*math.sin(f)*math.cos(d)))
            elif cur: S.append(cur); cur=[]
        if cur: S.append(cur)
        for lw_,co,al_ in ((lw*3.4,col,.22),(lw*1.9,(.02,.04,.10),.45),(lw,col,1),(lw*.35,(1,.97,.8),.9)):
            for P in S:
                if len(P)>1: c.new_path(); [c.line_to(*p) for p in P]; c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(*co,al_*al); c.set_line_width(lw_); c.stroke()
    def male_globus(c,lon,lat,R,cy): A=globe(lon,lat,R,W/2,cy); c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint(); sterne(c,W/2,cy,R)
    def leiste(c,t,a=1,gross=0):
        """13 Flaggen-Plaketten, fuellen sich unterwegs"""
        c.push_group()
        for j,(n,co,_) in enumerate(KI):
            x=W/2+(j-6)*76; y=440; u=(t-STP[j])/.4; c.new_path(); c.arc(x,y,31,0,7); c.set_source_rgba(.02,.05,.13,.78); c.fill_preserve(); c.set_source_rgba(1,1,1,.45); c.set_line_width(3); c.stroke()
            if u>0:
                k=max(.01,back(u))*(1+gross*.16*max(0,math.sin(t*5-j*.55))); c.save(); c.translate(x,y); c.scale(k,k); s=v2.fflag(co); c.new_path(); c.arc(0,0,30,0,7); c.save(); c.clip(); z=64/s.get_height(); c.scale(z,z); c.set_source_surface(s,-s.get_width()/2,-s.get_height()/2); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore(); c.new_path(); c.arc(0,0,30,0,7); c.set_source_rgb(*GOLD); c.set_line_width(4.5); c.stroke(); c.restore()
                if u<1.8: c.new_path(); c.arc(x,y,30+34*u/1.8,0,7); c.set_source_rgba(*GOLD,1-u/1.8); c.set_line_width(5); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(a)
    def marke(c,x,y,s,a,oben=True):
        if a<=0: return
        w_=tw(c,s,46,False)+44; yy=y-(96 if oben else -78); x_=min(max(x,w_/2+16),W-w_/2-16); c.push_group(); c.new_path(); c.arc(x,y,17+7*math.sin(a*3),0,7); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke(); rr(c,x_-w_/2,yy-36,w_,70,24); c.set_source_rgba(.02,.05,.13,.88); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); text(c,s,x_,yy+16,46,WHITE,False); c.pop_group_to_source(); c.paint_with_alpha(min(1,a))
    def frame(c,t):
        t=min(t,TT[-1]-.001); i,q,lo,w,fi=cam(t)
        if i in(0,8,9):
            cy=CY+20
            if i==0:
                R=lerp(2500,415,ease(q/1.1)) if q<1.1 else 415; u=sm((q-.7)/3.6); lon=-78+360*u; lat=lerp(0,22,sm(q/1.1)); a=-78; b=lon
            elif i==8: R=lerp(520,415,ease(q/.7)); u=sm((q-.3)/4.7); lon=9.5-360*u; lat=22; a=9.5; b=lon
            else: R=415*(1+.012*math.sin(q*4)); lon=-76+q*5; lat=22; u=1; a,b=lon-180,lon+180
            male_globus(c,lon,lat,R,cy); gring(c,lon,lat,R,W/2,cy,lon-90,lon+90,(1,1,1),3,.35)
            if abs(b-a)>.5: gring(c,lon,lat,R,W/2,cy,a,b,lw=11 if i!=9 else 12+3*math.sin(q*4))
            fy=cy+R*math.sin(math.radians(lat)); k_=ease((q-.8)/.4) if i==0 else ease(q/.4)
            if i==0 and k_>0: (wanderer(c,W/2,fy,1.15*k_,q*11) if u<=0 or u>=1 or an_land(lon) else segler(c,W/2,fy+6,1.15*k_,q))
            if i==8:
                l=(lon+180)%360-180; m='rad' if 9.3<=l<=43 and u>.5 else 'fuss' if an_land(l) else 'boot'
                if u>=1: m='rad'
                if m=='boot': segler(c,W/2,fy+8,1.25*k_,q,-1)
                else: wanderer(c,W/2,fy,1.25*k_,q*(9 if m=='rad' else 11),-1,m=='rad')
                sparks(c,W/2,fy-60,(q-5.0)/1.2,8,60)
            if i==9: wanderer(c,W/2,fy,1.3,q*11); sparks(c,W/2,fy-60,(q-.3)/1.5,5,60)
            if i==0: sparks(c,W/2,fy-60,(q-4.35)/1.2,3,60)
        else:
            A,B=BM.at(w,lo,(LY-CY)*w/W/KM); A=A.astype('f4')*VIG; f=W/w; ctr=(lo*KM,-(LY-CY)/f); PX=lambda l,la=0.: (W/2+(l-lo)*KM*f,LY-la*KM*f); nacht=0; fahrt=1-sm(q/1.0)
            if i==5: ph=(q-.55)/2.55; so=ph%2; nacht=sm((so-.92)/.16)*(1-sm((so-1.88)/.12)) if ph>0 else 0
            if nacht: L=A.mean(2,keepdims=True); A=A*(1-.86*nacht)+(L*np.array([.52,.28,.18],'f4'))*.86*nacht
            if i==1: A=A*(1-.18*sm(q/1))+np.array([190,176,160],'f4')*.18*sm(q/1)*VIG
            if i==4: s_=sm((q-.6)/1.6); A=A*(1-.55*s_)+cv2.blur(np.clip(A,0,255),(int(1+90*s_)|1,1)).astype('f4')*.55*s_
            A=clouds(A,t,w,(ctr[0]%3000,0),.30 if i in(2,5,6,7) else .2); c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint(); rel=None
            for z in ALLE:
                P=pts(z,ctr,f,CY)
                if P is not None and len(P)>2 and max(np.ptp(P[:,0]),np.ptp(P[:,1]))>9: allp(c,[P]); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,1,1,.34*(1-.4*nacht)); c.set_line_width(2); c.stroke()
            def land(n,co,q0,lift=.5,a=1):
                nonlocal rel
                if q0<=0: return
                Q=[p for p in (pts(z,ctr,f,CY) for z in G_[n]) if p is not None and len(p)>2 and max(np.ptp(p[:,0]),np.ptp(p[:,1]))>5]
                if Q:
                    if rel is None: rel=relsurf(B,1.25,1.1)
                    c.push_group(); raised(c,Q,co,rel,lift*back(q0/.4),0,(.5,.5,.5),1,(q0-.3)/.8); c.pop_group_to_source(); c.paint_with_alpha(a*min(1,q0/.2))
            if i==2: land('Colombia','co',q-.5); land('Brazil','br',t-STP[2])
            if i==3:
                for n,j in (('Gabon',4),('Congo',5)): land(n,KI[j][1],t-STP[j],.3,1-sm((q-1.7)/.6))
            if i==4:
                for n,j in (('Uganda',7),('Kenya',8),('Somalia',9)): land(n,KI[j][1],t-STP[j],.55)
            if i==6: land('Indonesia','id',q-.7)
            if i in(5,7): # Glitzern auf dem Meer
                for a,y,l,p0 in GLI:
                    x=((a*1500-lo*KM*f*1.0)%1500)-200; s_=max(0,math.sin(t*2.2+p0))**2
                    if s_>.05 and abs(y-LY)>26: c.new_path(); c.move_to(x,y); c.curve_to(x+l*.3,y-5,x+l*.7,y-5,x+l,y); c.set_source_rgba(.75,.95,1,.5*s_); c.set_line_width(3); c.stroke()
            fx,_=PX(fi); prof=lambda x:0.
            if i==1:
                bx,by=PX(-78.0); g=back((q-.35)/.8) if q>.35 else 0; bs=BS
                if g>0:
                    prof=lambda x: float(np.interp((x-bx)/bs+BN/2,np.arange(BN),PR,left=0,right=0))*bs*g
                    c.save(); c.translate(bx,LY); c.scale(bs,bs*g); c.set_source_surface(BG,-BN/2,-BA_); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
            # Weg: gegangen gold, voraus gestrichelt
            for x0,x1,ga in ((-20,min(W+20,fx),1),(max(-20,fx),W+20,0)):
                if x1<=x0: continue
                P=[(x,LY-prof(x)) for x in (np.arange(x0,x1+6,6) if i==1 else (x0,x1))]
                for lw,co,al in (((30,GOLD,.25),(17,(.02,.04,.1),.5),(9,GOLD,1),(3,(1,.97,.8),.9)) if ga else ((12,(.02,.04,.1),.35),(5,(1,1,1),.9))):
                    c.new_path(); [c.line_to(*p) for p in P]; c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgba(*co,al); c.set_line_width(lw)
                    if not ga and lw==5: c.set_dash([4,20],(lo*KM*f)%24)
                    c.stroke(); c.set_dash([])
            if i==3: # Kongo
                e=sm((q-1.0)/2.9); S_=FS[-1]*(1-e); P=[(W/2+(a-ctr[0])*f,CY+(b-ctr[1])*f) for (a,b),s_ in zip(FK,FS) if s_>=S_]
                P=P if FL[-1][1]<-6 and FL[-1][0]>20 else [(W/2+(a-ctr[0])*f,CY+(b-ctr[1])*f) for (a,b),s_ in zip(FK,FS) if s_<=FS[-1]*e]
                if len(P)>1:
                    for lw,co,al in ((46,HI,.20),(27,HI,.35),(17,(.02,.07,.2),.75),(12,HI,1),(4,(.9,1,1),.95)): c.new_path(); [c.line_to(*p) for p in P]; c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(*co,al); c.set_line_width(lw); c.stroke()
                    if e>=1:
                        for j in range(9): s_=((t*.13+j/9)%1)*FS[-1]; a=np.interp(s_,FS,FK[:,0]); b=np.interp(s_,FS,FK[:,1]); c.new_path(); c.arc(W/2+(a-ctr[0])*f,CY+(b-ctr[1])*f,6,0,7); c.set_source_rgb(1,1,1); c.fill()
            if i==4: # Fahrtwind
                s_=sm((q-.6)/1.6)
                for a,y,l,v_,lw in STR:
                    if abs(y-LY+80)<100 and lw>3: continue
                    x=((a+t*v_*.9)%1.5)*W-300; G=C.LinearGradient(x,0,x+l,0); G.add_color_stop_rgba(0,1,1,1,0); G.add_color_stop_rgba(1,1,1,1,.55*s_); c.set_source(G); c.new_path(); c.move_to(x,y); c.line_to(x+l,y); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
            if i==5: # Sonne und Mond ziehen von Ost nach West
                ph=max(0,(q-.55)/2.55)
                for typ in (0,1):
                    u=(ph+typ)%2-0
                    if u>=1.06: continue
                    an=math.pi*u; X=W/2+430*math.cos(an); Y=880-330*math.sin(an); al=min(1,math.sin(min(math.pi,an))*4+.02)*(1 if ph>0 else 0)
                    if al<=0: continue
                    c.push_group()
                    for r_,a_ in ((210,.30),(130,.5)): g=C.RadialGradient(X,Y,20,X,Y,r_); g.add_color_stop_rgba(0,*((1,.86,.42) if typ==0 else (.70,.82,1)),a_); g.add_color_stop_rgba(1,1,.7,.3,0) if typ==0 else g.add_color_stop_rgba(1,.4,.6,1,0); c.set_source(g); c.new_path(); c.arc(X,Y,r_,0,7); c.fill()
                    c.new_path(); c.arc(X,Y,62,0,7); g=C.RadialGradient(X-16,Y-18,4,X,Y,62); g.add_color_stop_rgb(0,*((1,1,.88) if typ==0 else (1,1,1))); g.add_color_stop_rgb(1,*((1,.72,.18) if typ==0 else (.74,.80,.92))); c.set_source(g); c.fill()
                    if typ: [(c.new_path(),c.arc(X+a,Y+b,r_,0,7),c.set_source_rgba(.52,.58,.72,.5),c.fill()) for a,b,r_ in ((-20,-14,13),(18,10,17),(-8,26,9),(22,-26,8))]
                    c.pop_group_to_source(); c.paint_with_alpha(al)
                if nacht>.02:
                    for x,y,r in STARS:
                        if y<LY-190: c.new_path(); c.arc(x,y,r*1.1,0,7); c.set_source_rgba(1,1,1,.8*nacht*(.6+.4*math.sin(t*4+x))); c.fill()
            # Figur
            amLand=an_land(fi)
            y=LY-prof(fx)
            if i==7:
                for j,(r_,v_,ps) in enumerate(((300,.55,0),(400,-.42,2.2),(240,.7,4))): # Haifischflossen
                    an=q*v_*2+ps; X=fx+r_*math.cos(an); Y=LY+20+r_*.36*math.sin(an); ri=-1 if math.sin(an)*v_>0 else 1; a=ease((q-1.0-j*.2)/.4)
                    if a>0:
                        c.save(); c.translate(X,Y); c.scale(ri*1.15*a,1.15*a); [(c.new_path(),c.move_to(-14,4+3*k),c.line_to(-14-46-20*k,8+9*k),c.set_source_rgba(.85,.97,1,.7),c.set_line_width(3),c.stroke()) for k in (0,1)]; c.new_path(); c.move_to(-26,4); c.curve_to(-12,-22,0,-44,18,-54); c.curve_to(14,-32,18,-12,28,4); c.close_path(); c.set_source_rgb(.02,.05,.12); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgb(.45,.56,.66); c.fill(); c.restore()
            if amLand: wanderer(c,fx,y,.96 if i in(2,4) else 1.12,t*(9 if i==1 else 11))
            else: segler(c,fx,y+6,1.2,t)
            if i==1:
                sn=sm((q-.7)/1.6)
                for x,y0,r_,p0,v_ in SNOW:
                    Y=470+((y0+q*.22*v_)%1)*800; X=(x+34*math.sin(q*1.4+p0)-q*60*v_)%W; c.new_path(); c.arc(X,Y,r_,0,7); c.set_source_rgba(1,1,1,.92*sn*min(1,(Y-470)/60)*min(1,(1270-Y)/160)); c.fill()
                e=ease((q-1.2)/.4); hoe=4600*sm((q-1.0)/3.6)
                if e>0: s_=f'{int(round(hoe,-1)):,} m'; w2=320; c.push_group(); rr(c,W-w2-40,520,w2,92,32); c.set_source_rgba(.02,.05,.13,.9); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); text(c,s_,W-w2/2-40,586,62,GOLD); c.pop_group_to_source(); c.paint_with_alpha(e)
            if i==2: # Abreisskalender
                k=back((q-.5)/.4); n=int(1002*sm((q-.7)/3.6)); cx,cy_=W/2,612
                for dx,s0,dr,ph in BL:
                    u=(q-.9-s0)/1.3
                    if 0<u<1: c.save(); c.translate(cx+dx*430*u,cy_+520*u*u-190*u); c.rotate(dr*u*2.2); c.scale(1-.35*u,(1-.35*u)*(.55+.45*abs(math.cos(ph+u*5)))); rr(c,-105,-100,210,200,14); c.set_source_rgba(0,0,.05,.3*(1-u)); c.fill(); rr(c,-110,-106,210,200,14); c.set_source_rgba(.97,.97,1,1-u**3); c.fill(); rr(c,-110,-106,210,44,14); c.set_source_rgba(.90,.30,.24,1-u**3); c.fill(); c.restore()
                if q>.5:
                    c.save(); c.translate(cx,cy_); c.scale(.82*max(.01,k),.82*max(.01,k)); [(rr(c,-160-d/2,-140-d/2+12,320+d,290+d,34),c.set_source_rgba(0,0,.04,a),c.fill()) for d,a in ((28,.12),(16,.18),(8,.25))]
                    rr(c,-160,-140,320,290,28); c.set_source_rgb(.98,.98,1); c.fill(); c.save(); rr(c,-160,-140,320,290,28); c.clip(); c.rectangle(-160,-140,320,84); c.set_source_rgb(.90,.30,.24); c.fill(); c.restore(); text(c,'DAY',0,-78,58,WHITE,False); [(c.new_path(),c.arc(x,-140,13,0,7),c.set_source_rgb(.75,.80,.88),c.fill_preserve(),c.set_source_rgb(.03,.06,.16),c.set_line_width(4),c.stroke()) for x in (-90,90)]; text(c,f'{max(1,n):,}',0,80,96,(.04,.08,.18)); c.restore()
            if i==3:
                for j,(k_,p) in enumerate(X2):
                    u=q-(2.6 if j==0 else 4.3); x,y=W/2+(p[0]-ctr[0])*f,LY
                    if u>0:
                        for h_ in (0,.5): z=((u*.9+h_)%1); c.new_path(); c.arc(x,y,40+70*z,0,7); c.set_source_rgba(*GOLD,(1-z)*.9); c.set_line_width(6); c.stroke()
                        k=max(.01,back(u/.4)); c.save(); c.translate(x,y+(118)); c.scale(k,k); c.new_path(); c.arc(0,0,46,0,7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(.03,.06,.16); c.set_line_width(6); c.stroke(); text(c,str(j+1),0,24,68,(.04,.08,.18)); c.restore()
            if i==4: # Tacho
                v_=1670*sm((q-.6)/2.0); k=back((q-.35)/.45)
                if q>.35:
                    cx,cy_,R=W/2,682,205; c.save(); c.translate(cx,cy_); c.scale(.84*max(.01,k),.84*max(.01,k)); c.new_path(); c.arc(0,0,R+34,math.pi-.25,2*math.pi+.25); c.close_path(); c.set_source_rgba(.02,.05,.13,.88); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); c.new_path(); c.arc(0,0,R-8,math.pi,2*math.pi); c.set_source_rgba(1,1,1,.16); c.set_line_width(26); c.set_line_cap(C.LINE_CAP_BUTT); c.stroke(); u=v_/2000
                    if u>0: g=C.LinearGradient(-R,0,R,0); g.add_color_stop_rgb(0,.36,.95,.5); g.add_color_stop_rgb(.55,1,.78,.25); g.add_color_stop_rgb(1,1,.35,.25); c.new_path(); c.arc(0,0,R-8,math.pi,math.pi*(1+u)); c.set_source(g); c.stroke()
                    for j in range(11): a=math.pi*(1+j/10); r0=R-34; c.new_path(); c.move_to(r0*math.cos(a),r0*math.sin(a)); c.line_to((r0-(18 if j%5==0 else 10))*math.cos(a),(r0-(18 if j%5==0 else 10))*math.sin(a)); c.set_source_rgba(1,1,1,.8); c.set_line_width(4); c.stroke()
                    a=math.pi*(1+u+(.006*math.sin(t*40) if u>.7 else 0)); glied(c,[(0,0),((R-50)*math.cos(a),(R-50)*math.sin(a))],9,ROT); c.new_path(); c.arc(0,0,18,0,7); c.set_source_rgb(1,1,1); c.fill(); text(c,'km/h',0,-62,38,(.8,.86,.95),False); c.restore()
            if i==6: x,yy=PX(174.2); marke(c,x,LY,'Kiribati',ease((t-STP[12]+.35)/.4),False) if x<W+60 else None
            if i==5: x,yy=PX(73.3); marke(c,x,LY,'Maldives',ease((t-STP[10])/.4)*(1-ease((t-STP[10]-1.7)/.4)),False) if -60<x<W+60 else None
            if i==7: # Streifen: Land und Meer entlang der Linie, ab Ecuador nach Osten
                e=ease((q-.35)/.4); u=sm((q-.6)/2.8); x0,w_,y0,h_=70,940,560,84; c.push_group(); rr(c,x0-14,y0-14,w_+28,h_+28,34); c.set_source_rgba(.02,.05,.13,.9); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); c.save(); rr(c,x0,y0,w_,h_,22); c.clip(); c.rectangle(x0,y0,w_*u,h_); g=C.LinearGradient(0,y0,0,y0+h_); g.add_color_stop_rgb(0,.35,.80,1); g.add_color_stop_rgb(1,.06,.38,.78); c.set_source(g); c.fill()
                for a,b in LAND:
                    s0=((a+80.1)%360)/360; s1=s0+(b-a)/360
                    if s0<u: c.rectangle(x0+w_*s0,y0,max(1.5,w_*(min(s1,u)-s0)),h_); c.set_source_rgb(*GOLD); c.fill()
                c.restore(); al=ease((q-1.2)/.4); [text(c,s_,x,y0+h_+66,42,co,False,al) for s_,x,co in (('land',x0+70,GOLD),('ocean',W/2+170,HI))]; c.pop_group_to_source(); c.paint_with_alpha(e)
        topbar(c); bottom(c)
        if i==8: s_=f'{int(lerp(1,513,u)):,} days'; w2=430; yk=476; e=back((q-.2)/.4); c.save(); c.translate(W/2,yk); c.scale(max(.01,e),max(.01,e)); rr(c,-w2/2,-52,w2,104,36); c.set_source_rgba(.02,.05,.13,.9); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); text(c,s_,0,28,80,GOLD); c.restore()
        if 1<=i<=7: leiste(c,t,ease((t-TT[1]-.1)/.4)*(1-sm((q)/.35) if i==7 else 1),1 if i==6 and q>3.9 else 0)
        T1,T2,tq=(('But here is',WHITE),('the problem!',ROT),q+.05) if i==7 else (('But one man',WHITE),('really did it!',GREEN),q+.05) if i==8 else (('What if you walked',WHITE),('around the whole equator?',GOLD),t+.5 if i<7 else 9); lines(c,[T1,T2],238,tq,84,96)
        if i==0: lines(c,[('You would travel',WHITE),(f'{int(40075*sm((q-.7)/3.6)):,} km',GOLD)],1320,q-.5,80,104); src(c,'24,901 miles · National Geographic')
        if i==1: lines(c,[('You would need SNOW boots',WHITE),('at 4,600 metres',(.70,.90,1))],1320,q-.3,80,90); src(c,'Cayambe volcano, Ecuador · Oregon State University')
        if i==2: lines(c,[('More than 1,000 days,',GOLD),('walking 8 hours every day',WHITE)],1320,q-.3,82,90); src(c,'At 5 km/h, if you could walk on water too · our calculation')
        if i==3: lines(c,[('One giant river blocks you',WHITE),('TWICE: the Congo',HI)],1320,q-.6,80,90); src(c,'It crosses the equator two times · Live Science')
        if i==4: lines(c,[('Even standing still, you move at',WHITE),(f'{int(1670*sm((q-.6)/2.0)):,} km/h',GOLD)],1320,q-.3,74,100); src(c,'Speed of Earth’s spin at the equator · National Geographic')
        if i==5: lines(c,[('About 12 hours of daylight,',GOLD),('every single day of the year',WHITE)],1320,q-.3,80,90); src(c,'timeanddate.com')
        if i==6: lines(c,[(f'{sum(t>=s_ for s_ in STP)} countries',GOLD),('on one single line',WHITE)],1320,q-.3,96,96); src(c,'2 of them only touch it with their waters · timeanddate.com')
        if i==7: lines(c,[(f'{int(round(78*sm((q-.6)/2.8)))}% of your path',HI),('is open OCEAN',WHITE)],1320,q-.2,88,92); src(c,'31,361 of 40,075 km · Wikipedia, Natural Earth map data')
        if i==8: lines(c,[('Mike Horn circled the equator',WHITE),('with no motor, 1999 to 2000',GOLD)],1320,q-.2,76,90); src(c,'By foot, bike, canoe and sail · Guinness World Records')
        if i==9: lines(c,[('Would you do it?',GOLD),('Yes or no? Comment!',WHITE)],1330,q+.2,88,92); v2.brand(c,1590)
    v2.AKZENT2=TT[9]+.8+.7 # Guthaben fuer Stimme fehlte: nur Musik und Text
    S=[(0,.5),(0,2.6),(0,4.6),(1,.6),(1,2.6),(1,5.2),(2,.5),(2,2.4),(2,5.0),(3,.5),(3,3.0),(3,5.6),(4,.8),(4,3.6),(5,.5),(5,1.9),(5,3.4),(5,4.6),(6,1.6),(6,3.5),(6,5.5),(7,1.4),(7,4.6),(8,1.2),(8,3.0),(8,5.4),(9,1.6)]
    serie('/home/claude/prod/v3/w5.mp4',TT[-1],frame,ev,TT[7]+.1,'4','w5',st and [TT[a]+b for a,b in S],[('you walked around',WHITE),('the whole EQUATOR?',WHITE)],-78,4)
if __name__=='__main__':
    st='-s' in sys.argv
    if 'w1' in sys.argv: pollute2(st)
    if 'w2' in sys.argv: city2(st)
    if 'w3' in sys.argv: ice(st)
    if 'w4' in sys.argv: africa(st)
    if 'w5' in sys.argv: equator(st)
