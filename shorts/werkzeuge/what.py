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
        w=cw(t); f=W/w; u2=sm((t-9.4)/1); u3=sm((t-15.2)/1); u4=sm((t-20.6)/1.6); ctr=(lerp(lerp(c1[0],-230,u2),lerp(c1[0],330,u3)*(1-u4),u3),lerp(lerp(c1[1],-390,u2),-160*(1-u4),u3)); A=cam.at(w,ctr); c.set_source_surface(surf(grade(A,.92)),0,0); c.paint()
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
            A=w0.at(13000-90*(t if i==0 else t-16),(0,0)).astype('f4')*VIG
            if i==0:
                s=np.clip((n1-(1-.95*sm(t/3.4)))*3.2,0,.86)[...,None]; A=A*(1-s)+np.array([30,48,62],'f4')*s
            else:
                h=sm(q/2.4) if i==3 else 1-sm(q/1.6)*.92 if i==4 else .08; L=A.mean(2,keepdims=True); hot=np.concatenate([L*.18,L*.55,np.clip(L*2.0+35,0,255)],2); s=(h*(.72+.28*n2))[...,None]; A=A*(1-s)+hot*s
                if i>=4: A[...,1]*=1+.22*(1-h)
        elif i==1:
            A=ar.at(5900-120*q,(0,0)).astype('f4')*VIG; r=np.sqrt((xx-W/2)**2+(yy-CY)**2)*(5900-120*q)/W; lim=lerp(2050,170,sm((q-.5)/3.6)); fld=(lim-r)/430+(n1-.5)*3.2+(n3-.5)*1.7; ice=np.clip(fld*5,0,1); sea=(A[...,0]>A[...,2]*1.12).astype('f4'); sea=cv2.GaussianBlur(sea,(0,0),2); ice=(ice*sea)[...,None]; tex_=(205+48*n3[...,None])*np.array([1,.985,.95],'f4'); sh=np.clip(cv2.GaussianBlur(ice[...,0],(0,0),14),0,1)[...,None]; A=A*(1-.35*sh*(1-ice)); A=A*(1-ice)+tex_*ice*np.clip(VIG+.15,0,1.05)
        else: A=pa.at(9300-150*q,(0,0)).astype('f4')*VIG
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
if __name__=='__main__':
    st='-s' in sys.argv
    if 'w1' in sys.argv: pollute(st)
    if 'w2' in sys.argv: city(st)
