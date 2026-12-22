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
if __name__=='__main__':
    st='-s' in sys.argv
    if 'w1' in sys.argv: pollute2(st)
    if 'w2' in sys.argv: city2(st)
    if 'w3' in sys.argv: ice(st)
