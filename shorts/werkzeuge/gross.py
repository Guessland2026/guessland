"""Groessenvergleich "X fits inside Y" (Map Lies, Test seit 28.12.2026, Vorlage fuer einen eigenen Kanal). python3 gross.py sz1 .. sz5 [-s]
sz1 Erden in der Sonne | sz2 Blauwal gegen Bus | sz3 Eiffeltuerme im Burj Khalifa | sz4 alle Planeten zwischen Erde und Mond | sz5 Everest im Marianengraben"""
from v9 import *
from v4 import mark
OUT='/home/claude/prod/gross'
def noise(h,w,seed,scx=1,scy=1,oct=(64,32,16,8,4)):
    r=np.random.default_rng(seed); n=np.zeros((h,w),'f4')
    for i,s in enumerate(oct):
        q=r.random((max(2,int(h/s*scy))+1,max(2,int(w/s*scx)))).astype('f4'); q=np.concatenate([q,q[:,:2]],1); z=cv2.resize(q,(w+int(2*w/(q.shape[1]-2)),h),interpolation=cv2.INTER_CUBIC)[:,:w]; n+=z*.62**i
    return (n-n.mean())/n.std()
def ramp(v,stops):
    xs=[s[0] for s in stops]; return np.stack([np.interp(v,xs,[s[1][j] for s in stops]) for j in (2,1,0)],2).astype('f4')
_TX={}
def tx(n):
    """Oberflaechen 1024x512 (BGR), selbst gerechnet"""
    if n in _TX: return _TX[n]
    h,w=512,1024; la=np.linspace(-1,1,h)[:,None]*np.ones((1,w))
    if n=='earth':
        a=cv2.resize(v3.tex()[0],(2048,1024),interpolation=cv2.INTER_AREA).astype('f4')*1.12; cl=np.clip(noise(1024,2048,5,1,2.4,(128,64,32,16,8))-.55,0,1.3)[...,None]*.62; cl=np.minimum(cl,.85); a=a*(1-cl)+250*cl
    elif n=='sun':
        a=ramp(noise(h,w,2,1,1,(48,24,12,6,3)),[(-2.5,(225,70,5)),(-.6,(255,135,15)),(.6,(255,190,50)),(2.5,(255,245,170))])
    elif n=='jupiter':
        d=noise(h,w,3,.35,1.6,(64,32,16,8)); v=np.sin((la*9.5+d*.13)*math.pi*.9)+.35*np.sin(la*41+d*.6); a=ramp(v,[(-1.3,(150,95,62)),(-.4,(205,160,118)),(.3,(236,214,184)),(1.3,(250,240,222))]); yy,xx=np.mgrid[0:h,0:w]; e=np.exp(-(((xx-640)/62)**2+((yy-345)/30)**2)**2)[...,None]; a=a*(1-e*.85)+np.array([60,85,200],'f4')*e*.85
    elif n=='saturn': v=np.sin(la*22)+.4*np.sin(la*57)+noise(h,w,4,.2,2)*.12; a=ramp(v,[(-1.4,(196,160,108)),(0,(226,196,142)),(1.4,(246,226,180))])
    elif n=='uranus': a=ramp(la+noise(h,w,6)*.03,[(-1,(150,222,230)),(1,(188,240,242))])
    elif n=='neptune': a=ramp(noise(h,w,7,.25,2.2)*.5+np.sin(la*8)*.5,[(-1.5,(38,72,190)),(0,(60,110,225)),(1.6,(150,195,250))])
    elif n=='venus': a=ramp(noise(h,w,8,.4,1.6)+np.sin(la*9)*.4,[(-2,(196,130,58)),(0,(232,184,106)),(2,(252,232,180))])
    elif n=='mars': a=ramp(noise(h,w,9),[(-2,(110,48,26)),(0,(196,92,48)),(2,(238,160,108))]); a[np.abs(la)>.93]=(245,245,250)
    else:
        a=ramp(noise(h,w,{'mercury':10}.get(n,11),1,1,(96,48,24,12,6)),[(-2,(82,80,80)),(0,(150,148,146)),(2,(214,212,208))]); r=np.random.default_rng(12)
        for _ in range(130): x,y,q=int(r.integers(0,w)),int(r.integers(50,h-50)),int(3+r.pareto(2)*5); q=min(q,34); cv2.circle(a,(x,y),q,(205,206,208),1+q//6,cv2.LINE_AA); cv2.circle(a,(x+1,y+1),max(1,int(q*.8)),(112,114,116),-1,cv2.LINE_AA)
        a=cv2.GaussianBlur(a,(0,0),1.1)
    _TX[n]=a.astype('f4'); return _TX[n]
_gk={}
def kugel(n,D,rot=0,tilt=.3,light=True):
    """fertige Kugel als Surface, Durchmesser D"""
    D=int(max(6,D)); key=(D,round(tilt,2))
    if key not in _gk:
        m=D+4; y,x=np.mgrid[0:m,0:m].astype('f4'); x=(x-m/2+.5)/(D/2); y=(y-m/2+.5)/(D/2); r2=x*x+y*y; z=np.sqrt(np.clip(1-r2,0,1)); X=x*math.cos(tilt)+y*math.sin(tilt); Y=-x*math.sin(tilt)+y*math.cos(tilt); lat=np.arcsin(np.clip(Y,-1,1)); lon=np.arctan2(X,z); r=np.sqrt(r2); al=np.clip((1-r)*D/2+.5,0,1); li=np.clip(.10+1.05*(-x*.45-y*.42+z*.79),.06,1.12); _gk[key]=(lat,lon,z,al,li)
    lat,lon,z,al,li=_gk[key]; T=tx(n); h,w=T.shape[:2]
    if D<w/6: f=max(1,int(w/6/D)); T=cv2.resize(T,(max(16,w//f),max(8,h//f)),interpolation=cv2.INTER_AREA); h,w=T.shape[:2]
    u=(((lon/(2*math.pi)+rot)%1)*w).astype('f4'); v=((lat/math.pi+.5)*(h-1)).astype('f4'); a=cv2.remap(np.concatenate([T,T[:,:2]],1),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if n=='sun': a=a*(.72+.38*z[...,None]**.6)
    else: a=a*li[...,None]
    if n=='earth': a=a+np.array([255,170,80],'f4')*((1-z)**3*np.clip(li,0,1)*.55)[...,None]
    b=np.ascontiguousarray(np.dstack([np.clip(a,0,255)*al[...,None],al*255]).astype('u1')); return C.ImageSurface(C.FORMAT_ARGB32,b.shape[1],b.shape[0],data=bytearray(b.tobytes()),stride=b.shape[1]*4)
_st=[(np.random.default_rng(i+300).uniform(0,W),np.random.default_rng(i+700).uniform(0,H),np.random.default_rng(i+900).exponential(1.1)+.5) for i in range(330)]
def all_(c,t):
    g=C.LinearGradient(0,0,W,H); g.add_color_stop_rgb(0,.015,.02,.07); g.add_color_stop_rgb(.5,.05,.04,.14); g.add_color_stop_rgb(1,.01,.02,.06); c.set_source(g); c.paint()
    for x,y,r,cl in ((250,520,700,(.35,.18,.65)),(900,1350,760,(.10,.32,.62))): g=C.RadialGradient(x+30*math.sin(t*.2),y,0,x,y,r); g.add_color_stop_rgba(0,*cl,.24); g.add_color_stop_rgba(1,*cl,0); c.set_source(g); c.paint()
    for i,(x,y,r) in enumerate(_st): c.new_path(); c.arc((x-6*t*r)%W,y,min(r,3.6),0,7); c.set_source_rgba(1,1,1,.35+.35*math.sin(t*2.4+i)); c.fill()
def kopf(c,a,b,col=GOLD): c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); head(c,a,b,col)
def unten(c,y=1330):
    g=C.LinearGradient(0,y,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.4,.01,.02,.07,.80); g.add_color_stop_rgba(1,.01,.02,.07,.95); c.set_source(g); c.rectangle(0,y,W,H-y); c.fill()
def raten(c,t,Q,y=1540): ring(c,W/2,y,1-t/Q,max(1,min(4,int(math.ceil(Q-t-.0001)))),r=84); pill(c,'Comment your guess!',W/2,y-160,50,bg=GOLD,sc=back((t-.5)/.3)*(1+.015*math.sin(t*9)))
def quelle(c,s): text(c,s,W/2,1705,28,(.72,.78,.88),False,maxw=W-120)
def go(k,D,frame,ev,T,mk,st,times): fin(f'{OUT}/{k}.mp4',D,frame,ev,T,mk,k,st and times)
sm=lambda p:(lambda q:q*q*(3-2*q))(max(0,min(1,p)))
# ---------- sz1
def sonne(k,st):
    Q=3.6; T1=Q; T2=T1+5.0; T3=T2+1.7; T4=T3+4.2; DUR=T4+3.4; SD=960; CX,CY_=W/2,880; ed=SD/109; sun=kugel('sun',1500,.45,.1); er=kugel('earth',360,.05); mini=kugel('earth',44,.05); rnd=np.random.default_rng(3)
    gl=C.RadialGradient(CX,CY_,SD*.44,CX,CY_,SD*.80); gl.add_color_stop_rgba(0,1,.62,.15,.75); gl.add_color_stop_rgba(.4,1,.40,.08,.24); gl.add_color_stop_rgba(1,1,.3,0,0)
    N=2600; ang=rnd.uniform(0,6.283,N); rad=np.sqrt(rnd.uniform(0,1,N))*(SD/2-10); px=CX+np.cos(ang)*rad; py=CY_+np.sin(ang)*rad; o=np.argsort(-py+rnd.normal(0,40,N)); px,py=px[o],py[o]
    ev=[(0,'boom',.7)]+[(Q-j,'tick',.9) for j in (3,2,1)]+[(T1,'whoosh',.8)]+[(T1+.5+i*.21,'pop',.3) for i in range(19)]+[(T2,'ding',.8),(T3,'whoosh',.9)]+[(T3+.3+i*.16,'pop',.28) for i in range(22)]+[(T4,'boom',.9),(T4+.02,'ding',1)]
    def frame(c,t):
        all_(c,t); p=sm((t-T1)/.7)*(1-sm((t-T1-1.3)/2.6)); Z=12**p; fx,fy=CX-SD/2,CY_; ox=fx+(150-fx)*p; c.save(); c.translate(ox,fy); c.scale(Z,Z); c.translate(-fx,-fy)
        c.set_source(gl); c.paint(); pu=1+.006*math.sin(t*3); c.save(); c.translate(CX,CY_); c.rotate(t*.02); s=SD/1500*pu; c.scale(s,s); c.set_source_surface(sun,-752,-752); c.paint(); c.restore()
        n=0
        if T1<=t<T3+.3:
            n=min(109,int(1+108*sm((t-T1-.5)/4.2)**1.6)) if t>T1+.4 else 0
            for i in range(n):
                x=fx+(i+.5)*ed
                if ox+(x-fx)*Z>W+80: break
                sp=er if Z>2.2 else mini; q=ed/(360 if Z>2.2 else 44); c.save(); c.translate(x,CY_); c.scale(q,q); c.set_source_surface(sp,-sp.get_width()/2,-sp.get_height()/2); c.paint(); c.restore()
        if t>=T3:
            m=int(N*sm((t-T3-.2)/3.8)); al=1 if t<T4 else max(.55,1-(t-T4)*.5)
            for i in range(m):
                a=min(1,(m-i)/60); y=py[i]-(1-a)*260; c.new_path(); c.arc(px[i],y,ed*.72,0,7); c.set_source_rgba(*((.25,.55,.95) if i%3 else (.35,.75,.45)),al); c.fill()
        c.restore()
        if t<T1:
            c.save(); x,y=205,1395; c.set_source_surface(mini,x-26,y-190); 
            c.restore(); ex,ey=CX-SD/2-4,1290; soft(c,'This dot is Earth',330,1322,46,WHITE,False); c.new_path(); c.arc(80,1306,ed/2,0,7); c.set_source_rgb(.35,.65,1); c.fill(); c.new_path(); c.arc(80,1306,24+5*math.sin(t*7),0,7); c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke()
        unten(c,1400)
        if t<T1: kopf(c,'How many EARTHS?','would fit inside the SUN?'); raten(c,t,Q,1572)
        elif t<T3: kopf(c,'Side by side','Earths across the Sun'); soft(c,str(n),W/2,1590,190,GOLD)
        elif t<T4: kopf(c,'Now FILL it up','Keep watching the number'); v=1.3e6*sm((t-T3-.2)/3.8)**2.2; soft(c,f'{int(v/1000)*1000:,}',W/2,1590,150,GOLD)
        else: kopf(c,'1.3 MILLION Earths','fit inside the Sun (by volume)',GREEN); soft(c,'1,300,000',W/2,1570,165*(1+.03*math.sin(t*6)),GOLD); sparks(c,W/2,CY_,t-T4,4,110); mark(c,'ml',1650)
        quelle(c,'Source: NASA/IPAC Cool Cosmos · dots not to scale' if t>=T3 else 'Earth and Sun at true scale · NASA/IPAC')
    go(k,DUR,frame,ev,T4,'2',st,[1,T1+1.2,T1+3,T2+.8,T3+2,T4+.3,DUR-.5])
# ---------- sz4
def planeten(k,st):
    KM=(1520-452)/(6371*2+398000+1737*2); L=[('Mercury','mercury',4879),('Venus','venus',12104),('Mars','mars',6771),('Neptune','neptune',49244),('Uranus','uranus',50724),('Saturn','saturn',116464),('Jupiter','jupiter',139822)]; assert sum(x[2] for x in L)==380008
    Q=3.8; S_=1.28; TE=Q+7*S_+.5; DUR=TE+3.6; X=400; y0=452; yE=y0+12742*KM; Y=[]; y=yE
    for n,_,d in L: Y.append(y+d*KM/2); y+=d*KM
    yM=y0+(12742+398000)*KM; ev=[(0,'boom',.6)]+[(Q-j,'tick',.9) for j in (3,2,1)]+[(Q+i*S_+.1,'whoosh',.6) for i in range(7)]+[(Q+i*S_+.5,'pop',.9) for i in range(7)]+[(TE,'boom',.8),(TE+.03,'ding',1)]
    KU={t_:[kugel(t_,d*KM*1.5+2,r/36,.12 if t_!='saturn' else .0) for r in range(36)] for _,t_,d in L if d>20000}
    def frame(c,t):
        all_(c,t); c.set_source_rgba(1,1,1,.30); c.set_line_width(3); c.set_dash([10,12]); c.move_to(X,yE); c.line_to(X,yM); c.stroke(); c.set_dash([])
        def ku(t_,d,x,y,al=1):
            D=d*KM
            if t_ in KU: s=KU[t_][int(t*5)%36]; q=D/(s.get_width()-4)
            else: s=kugel(t_,max(40,D*2),t*.12,.3); q=D/(s.get_width()-4)
            c.save(); c.translate(x,y)
            if t_=='saturn':
                for half in (0,1):
                    c.save(); c.rectangle(-900,-900 if half==0 else 0,1800,900); c.clip(); 
                    if half: c.restore(); c.save(); c.scale(q,q); c.set_source_surface(s,-s.get_width()/2,-s.get_height()/2); c.paint(); c.restore(); c.save(); c.rectangle(-900,0,1800,900); c.clip()
                    c.scale(1,.13)
                    for r,wd,col,a in ((1.38,.22,(.78,.68,.50),.75),(1.72,.36,(.92,.83,.64),.9),(2.12,.24,(.80,.72,.56),.8)): c.new_path(); c.arc(0,0,D/2*r,0,7); c.set_source_rgba(*col,a); c.set_line_width(D/2*wd); c.stroke()
                    c.restore()
            else: c.scale(q,q); c.set_source_surface(s,-s.get_width()/2,-s.get_height()/2); c.paint_with_alpha(al)
            c.restore()
        n=0; lab=[]
        for i,(nm,t_,d) in enumerate(L):
            p=(t-Q-i*S_-.05)/.5
            if p<=0: continue
            e=back(p); n+=p>.8; x=X+(1-e)*900; ku(t_,d,x,Y[i])
            if p>.6: lab.append((nm,Y[i],d,back((p-.6)/.5)))
        ku('earth',12742,X,y0+6371*KM); ku('moon',3474,X,yM+1737*KM)
        for y_,r in ((y0+6371*KM,6371*KM),(yM+1737*KM,1737*KM)): c.new_path(); c.arc(X,y_,r+10+3*math.sin(t*5),0,7); c.set_source_rgba(*GOLD,.8); c.set_line_width(3); c.stroke()
        soft(c,'Earth',X-190,y0+30,52,WHITE); soft(c,'Moon',X-160,yM+24,52,WHITE)
        LY=dict(Mercury=462,Venus=520,Mars=578,Neptune=648,Uranus=748)
        for nm,y_,d,q in lab:
            yy=LY.get(nm,y_); x=835 if d>6e4 else 880 if d>2e4 else 690; 
            if d<2e4: c.move_to(X+d*KM/2+6,y_); c.line_to(600,yy-14); c.set_source_rgba(1,1,1,.6); c.set_line_width(3); c.stroke()
            c.save(); c.translate(x,yy); c.scale(q,q); 
            soft(c,nm,0,0,50 if d>2e4 else 44,GOLD); 
            if d>2e4: soft(c,f'{d:,} km',0,48,34,WHITE,False)
            c.restore()
        if t<Q: unten(c,1540); kopf(c,'Earth to the Moon','How many planets fit in between?'); ring(c,W-230,900,1-t/Q,max(1,min(4,int(math.ceil(Q-t-.0001)))),r=100); pill(c,'Comment 0 to 7!',W-255,1090,50,bg=GOLD,sc=back((t-.5)/.3))
        elif t<TE: kopf(c,'Earth to the Moon',f'{n} of 7 planets fit' if n else 'Drop them in!'); soft(c,str(n),120,1290,170,GOLD)
        else: kopf(c,'ALL 7 planets fit!','and about 18,000 km is still free',GREEN); sparks(c,X,980,t-TE,5,110); pill(c,'Did you say 7?',W/2,1610,54,bg=GOLD,sc=back((t-TE-.6)/.3))
        if t>TE+1: mark(c,'ml',1760) if False else None
        quelle(c,'Moon at its farthest · average diameters, rings not counted · True scale, NASA data')
    go(k,DUR,frame,ev,TE,'2',st,[1,Q+1.2,Q+3.8,Q+5.2,Q+7.6,TE-.3,TE+.6,DUR-.5])
# ---------- sz3
def eiffel(c,x,y,h,col=(.62,.43,.26),a=1):
    """y = Boden, h = Hoehe"""
    c.save(); c.translate(x,y); c.scale(h,h); hw=lambda v:.19*(1-v)**2.6*.92+.012 # v 0..1
    c.push_group(); g=C.LinearGradient(-.19,0,.19,0); g.add_color_stop_rgb(0,*[k_*1.25 for k_ in col]); g.add_color_stop_rgb(1,*[k_*.62 for k_ in col]); c.set_source(g)
    vs=np.linspace(0,.93,60); c.move_to(-hw(0),0); [c.line_to(-hw(v),-v) for v in vs]; [c.line_to(hw(v),-v) for v in vs[::-1]]; c.close_path(); c.fill()
    c.set_operator(C.OPERATOR_DEST_OUT); c.set_source_rgb(0,0,0); c.move_to(-.115,0); c.curve_to(-.10,-.135,.10,-.135,.115,0); c.close_path(); c.fill(); c.move_to(-.052,-.205); c.line_to(.052,-.205); c.line_to(.033,-.335); c.line_to(-.033,-.335); c.close_path(); c.fill()
    c.set_line_width(.0045)
    for lo,hi,n in ((.02,.17,4),(.20,.35,5),(.38,.9,16)):
        for i in range(n):
            v0=lo+(hi-lo)*i/n; v1=lo+(hi-lo)*(i+1)/n
            for s in (-1,1): c.move_to(s*hw(v0)*.86,-v0); c.line_to(-s*hw(v1)*.86 if lo>.3 else s*hw(v1)*.55,-v1); c.stroke()
    c.set_operator(C.OPERATOR_OVER); c.set_source(g)
    for v,wd in ((.185,1.12),(.36,1.25),(.905,2.0)): c.rectangle(-hw(v)*wd,-v-.012,hw(v)*2*wd,.02); c.fill()
    c.rectangle(-.012,-.955,.024,.04); c.fill(); c.move_to(-.004,-.95); c.line_to(0,-1); c.line_to(.004,-.95); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def burj(c,x,y,h):
    c.save(); c.translate(x,y); c.scale(h,h); T_=[(0,.098),(.10,.092),(.20,.083),(.30,.073),(.40,.062),(.49,.051),(.57,.041),(.645,.031),(.71,.022),(.77,.014),(.82,.008)]
    for j,(sx,co) in enumerate(((-1,1.0),(1,.62),(0,.86))):
        for i,(v,wd) in enumerate(T_):
            v2_=(T_[i+1][0] if i+1<len(T_) else .86)+(.03 if j==2 else -.022*(j+1)); w_=wd*(1.1 if j==2 else .56); X=(-wd if sx<0 else wd-w_ if sx>0 else -w_/2); g=C.LinearGradient(X,0,X+w_,0); q=co; g.add_color_stop_rgb(0,.60*q,.74*q,.88*q); g.add_color_stop_rgb(.45,.86*q,.94*q,1*q); g.add_color_stop_rgb(1,.36*q,.48*q,.64*q); c.set_source(g); c.rectangle(X,-v2_,w_,v2_-max(0,v-.05)); c.fill()
    c.set_source_rgba(.08,.16,.30,.35); c.set_line_width(.0014)
    for i in range(1,150): v=i*.0056; wd=np.interp(v,[a for a,_ in T_],[b for _,b in T_]); c.move_to(-wd,-v); c.line_to(wd,-v)
    c.stroke(); g=C.LinearGradient(-.006,0,.006,0); g.add_color_stop_rgb(0,.95,.98,1); g.add_color_stop_rgb(1,.45,.55,.68); c.set_source(g); c.move_to(-.007,-.84); c.line_to(-.0012,-1); c.line_to(.0012,-1); c.line_to(.007,-.84); c.fill(); c.restore()
def turm(k,st):
    G_=1470; PX=1010/828; EH=330*PX; PH=147*PX; Q=3.8; T1=Q; T2=T1+3.9; Q2=2.6; T3=T2+Q2; T4=T3+4.0; DUR=T4+3.5; BX=330; SX=760; r=np.random.default_rng(4); sky=[(x,r.uniform(60,190),r.uniform(40,90)) for x in np.arange(-20,W+60,62)]
    ev=[(0,'boom',.6)]+[(Q-j,'tick',.9) for j in (3,2,1)]+[(T1+i*.75+.35,'boom',.45) for i in range(3)]+[(T1+2.6,'ding',.8),(T2,'whoosh',.7)]+[(T3-j,'tick',.9) for j in (2,1)]+[(T3+i*.42+.3,'pop',.9) for i in range(6)]+[(T3+3.1,'ding',.8),(T4,'boom',.8),(T4+.03,'ding',1)]
    def pyr(c,x,y,h,a=1):
        b=h*230/147/2; g=C.LinearGradient(x-b,0,x+b,0); g.add_color_stop_rgba(0,1,.86,.55,a); g.add_color_stop_rgba(.62,.90,.70,.38,a); g.add_color_stop_rgba(.621,.62,.44,.22,a); g.add_color_stop_rgba(1,.50,.34,.16,a); c.set_source(g); c.move_to(x-b,y); c.line_to(x,y-h); c.line_to(x+b,y); c.close_path(); c.fill()
        c.set_source_rgba(.35,.22,.08,.35*a); c.set_line_width(1.5)
        for j in range(1,14): q=j/14; c.move_to(x-b*(1-q),y-h*q); c.line_to(x+b*(1-q),y-h*q)
        c.stroke()
    def cut(fn):
        c.save(); c.rectangle(0,G_-828*PX,W,828*PX+20); c.clip(); fn(1); c.restore(); c.save(); c.rectangle(0,0,W,G_-828*PX); c.clip(); fn(.22); c.restore()
    def frame(c_,t):
        nonlocal_c[0]=c_; c=c_; g=C.LinearGradient(0,0,0,G_); g.add_color_stop_rgb(0,.03,.05,.16); g.add_color_stop_rgb(.55,.22,.16,.40); g.add_color_stop_rgb(.85,.85,.42,.34); g.add_color_stop_rgb(1,1,.72,.42); c.set_source(g); c.paint()
        for i,(x,y,r_) in enumerate(_st[:120]):
            if y<800: c.new_path(); c.arc(x,y,min(r_,3),0,7); c.set_source_rgba(1,1,1,.3+.3*math.sin(t*2+i)); c.fill()
        for x,h,w_ in sky: c.rectangle(x+4*math.sin(t*.3),G_-h,w_,h); c.set_source_rgba(.20,.13,.30,.8); c.fill()
        c.rectangle(0,G_,W,H-G_); c.set_source_rgb(.07,.06,.14); c.fill(); c.rectangle(0,G_,W,5); c.set_source_rgb(1,.80,.50); c.fill(); burj(c,BX,G_,828*PX); soft(c,'Burj Khalifa',BX,G_+66,44,WHITE); soft(c,'828 m',BX,G_+114,40,GOLD,False)
        yT=G_-828*PX; c.set_source_rgba(1,.85,.4,.85); c.set_line_width(4); c.set_dash([16,12],-t*20); c.move_to(BX+30,yT); c.line_to(W-60,yT); c.stroke(); c.set_dash([])
        nonlocal_c[0]=c
        if t<T2+.35:
            out=1-sm((t-T2)/.35)
            for i in range(3):
                p=1 if i==0 else (t-T1-(i-1)*.75)/.4
                if t<T1 and i>0: break
                if p<=0: break
                y=G_-i*EH-(1-ease(p))*600; cut(lambda a:eiffel(c,SX,y,EH,a=a*out*min(1,p*2)))
            soft(c,'Eiffel Tower',SX,G_+66,44,WHITE); soft(c,'330 m each',SX,G_+114,40,GOLD,False)
        elif t>=T4: # 487 Menschen als Saeule
            m=int(487*sm((t-T4+.25)/.5)); h_=828*PX/487
            for i in range(m): y=G_-(i+1)*h_; c.rectangle(SX-13+(i%2)*2,y,26,h_*.72); c.set_source_rgb(*(GOLD if i%10 else (1,1,1))); c.fill()
            soft(c,'People',SX,G_+66,44,WHITE); soft(c,'1.70 m each',SX,G_+114,40,GOLD,False)
        else:
            for i in range(6):
                p=1 if i==0 else (t-T3-(i-1)*.42)/.35
                if (t<T3 and i>0) or p<=0: break
                y=G_-i*PH-(1-ease(p))*600; cut(lambda a:pyr(c,SX,y,PH,a*min(1,p*2)))
            soft(c,'Great Pyramid',SX,G_+66,44,WHITE); soft(c,'147 m when built',SX,G_+114,40,GOLD,False)
        if t<T1: kopf(c,'Burj Khalifa','How many Eiffel Towers tall?')
        elif t<T1+2.6: kopf(c,'Stack them up!','How many Eiffel Towers tall?')
        elif t<T2: kopf(c,'2.5 Eiffel Towers!','828 m ÷ 330 m',GREEN); pill(c,'2.5×',SX,G_-560,120,bg=GOLD,sc=back((t-T1-2.6)/.3)); sparks(c,SX,G_-560,t-T1-2.6,2,60)
        elif t<T3: kopf(c,'Now the pyramids','How many Great Pyramids tall?')
        elif t<T3+3.1: kopf(c,'Stack them up!','How many Great Pyramids tall?')
        elif t<T4: kopf(c,'5.6 Great Pyramids!','828 m ÷ 147 m',GREEN); pill(c,'5.6×',SX,G_-560,120,bg=GOLD,sc=back((t-T3-3.1)/.3)); sparks(c,SX,G_-560,t-T3-3.1,3,60)
        else: kopf(c,'And 487 people!','stacked head to toe, 1.70 m each',GREEN); pill(c,'487×',SX,G_-560,120,bg=GOLD,sc=back((t-T4)/.3)); sparks(c,SX,G_-560,t-T4,5,90); mark(c,'ml',1675)
        if t<T1: ring(c,SX,860,1-t/Q,max(1,min(4,int(math.ceil(Q-t-.0001)))),r=92); pill(c,'Your guess?',SX,700,50,bg=GOLD,sc=back((t-.5)/.3))
        if T2+.3<t<T3: ring(c,SX,860,(T3-t)/Q2,max(1,min(3,int(math.ceil(T3-t-.0001)))),r=92)
        if t<T4: quelle(c,'Heights at true scale · Sources: Guinness World Records, Explore')
    nonlocal_c=[None]
    _cut=cut
    def cut(fn):
        c=nonlocal_c[0]; c.save(); c.rectangle(0,G_-828*PX,W,828*PX+20); c.clip(); fn(1); c.restore(); c.save(); c.rectangle(0,0,W,G_-828*PX); c.clip(); fn(.22); c.restore()
    go(k,DUR,frame,ev,T4,'2',st,[1,T1+.9,T1+3,T2+1.2,T3+1.2,T3+3.5,T4+.6,DUR-.4])
# ---------- sz2
def wal(k,st):
    PX=33.0; L_=30*PX; X0=(W-L_)/2; WY=760; Q=3.8; T1=Q; T2=T1+4.0; T3=T2+3.4; T4=T3+3.6; DUR=T4+3.0; BL=11*PX
    ev=[(0,'boom',.6)]+[(Q-j,'tick',.9) for j in (3,2,1)]+[(T1+i*.7,'whoosh',.6) for i in range(3)]+[(T1+2.5,'ding',.8),(T2,'whoosh',.6)]+[(T2+.2+i*.28,'pop',.9) for i in range(5)]+[(T2+2.0,'ding',.7),(T3,'whoosh',.6)]+[(T3+.15+i*.1,'pop',.5) for i in range(17)]+[(T3+2.3,'ding',.8),(T4,'boom',.8),(T4+.03,'ding',1)]
    def whale(c,t):
        n=60; u=np.linspace(0,1,n); top=np.interp(u,[0,.03,.10,.22,.38,.55,.72,.86,.95,1],[.010,.030,.048,.058,.060,.052,.036,.019,.010,.008]); bot=np.interp(u,[0,.03,.10,.22,.34,.5,.68,.84,.95,1],[.012,.042,.066,.080,.074,.052,.030,.016,.009,.008]); from numpy import convolve
        kk=np.ones(5)/5; top=np.convolve(np.pad(top,2,mode='edge'),kk,'valid'); bot=np.convolve(np.pad(bot,2,mode='edge'),kk,'valid'); wv=.020*np.sin(t*2.2-u*3)*u**2; X=X0+u*L_*.955; yc=WY+wv*L_
        pt=[(X[i],yc[i]-top[i]*L_) for i in range(n)]+[(X[i],yc[i]+bot[i]*L_) for i in range(n-1,-1,-1)]
        ex,ey=X[-1],yc[-1]; fl=.022*math.sin(t*2.2-3.6)*L_ # Fluke
        c.move_to(ex-14,ey-6); c.curve_to(ex+10,ey-10,ex+20,ey-62+fl,X0+L_,ey-86+fl); c.curve_to(ex+32,ey-22+fl,ex+32,ey+12+fl,X0+L_-6,ey+58+fl); c.curve_to(ex+14,ey+34+fl,ex+6,ey+8,ex-14,ey+6); c.close_path(); c.set_source_rgb(.20,.36,.52); c.fill()
        c.move_to(*pt[0]); [c.line_to(*p) for p in pt[1:]]; c.close_path(); g=C.LinearGradient(0,WY-.06*L_,0,WY+.08*L_); g.add_color_stop_rgb(0,.22,.40,.58); g.add_color_stop_rgb(.42,.36,.56,.73); g.add_color_stop_rgb(.68,.55,.72,.84); g.add_color_stop_rgb(1,.80,.89,.94); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
        c.set_source_rgba(.16,.30,.45,.55); c.set_line_width(2.4)
        for j in range(9): yy=WY+.020*L_+j*7.2; c.move_to(X0+18,yy-6+j*.6); c.curve_to(X0+120,yy+8,X0+260,yy+10,X0+L_*.45-j*13,yy+4-j*1.4)
        c.stroke(); rn=np.random.default_rng(2)
        for _ in range(150): x_=rn.uniform(X0+60,X0+L_*.9); c.new_path(); c.arc(x_,WY-rn.uniform(-.02,.055)*L_,rn.uniform(2,7),0,7); c.set_source_rgba(.75,.88,.96,.16); c.fill()
        c.restore(); c.set_source_rgba(.10,.20,.32,.9); c.set_line_width(4); c.move_to(X0+4,WY+2); c.curve_to(X0+70,WY+16,X0+130,WY+22,X0+178,WY+26); c.stroke(); c.new_path(); c.arc(X0+192,WY+16,6.5,0,7); c.set_source_rgb(.03,.06,.10); c.fill(); c.new_path(); c.arc(X0+190,WY+14,2.2,0,7); c.set_source_rgb(1,1,1); c.fill()
        a=.12*math.sin(t*1.8); c.save(); c.translate(X0+L_*.27,WY+.052*L_); c.rotate(.5+a); c.move_to(0,-13); c.curve_to(60,-16,118,6,136,24); c.curve_to(96,30,40,24,0,14); c.close_path(); c.set_source_rgb(.24,.42,.58); c.fill_preserve(); c.set_source_rgba(.12,.25,.38,.8); c.set_line_width(2.5); c.stroke(); c.restore()
        i=int(.74*n); c.move_to(X[i]-20,yc[i]-top[i]*L_+3); c.curve_to(X[i]+6,yc[i]-top[i]*L_-22,X[i]+22,yc[i]-top[i]*L_-22,X[i]+30,yc[i]-top[i]*L_-14); c.line_to(X[i]+34,yc[i]-top[i]*L_+8); c.close_path(); c.set_source_rgb(.22,.39,.55); c.fill()
    def bus(c,x,y,a=1):
        h=4.4*PX; c.push_group(); rr(c,x,y-h,BL-6,h-14,16); g=C.LinearGradient(0,y-h,0,y); g.add_color_stop_rgb(0,.95,.20,.18); g.add_color_stop_rgb(1,.70,.06,.08); c.set_source(g); c.fill()
        for r_ in (0,1):
            for j in range(7): rr(c,x+14+j*48,y-h+14+r_*62,40,36,6); c.set_source_rgb(.78,.92,1); c.fill()
        c.rectangle(x,y-h+58,BL-6,5); c.set_source_rgb(1,.88,.6); c.fill()
        for q in (.2,.8): c.new_path(); c.arc(x+BL*q,y-14,20,0,7); c.set_source_rgb(.06,.07,.10); c.fill(); c.new_path(); c.arc(x+BL*q,y-14,9,0,7); c.set_source_rgb(.7,.74,.8); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(a)
    def mensch(c,x,y,w,a=1): # liegend, Laenge w
        c.save(); c.translate(x,y); s=w/100; c.scale(s,s); c.set_source_rgba(1,.80,.35,a); c.new_path(); c.arc(9,0,9,0,7); c.fill(); rr(c,20,-11,36,22,9); c.fill(); rr(c,54,-10,44,9,4); c.fill(); rr(c,54,1,44,9,4); c.fill(); c.restore()
    def frame(c,t):
        g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.10,.52,.70); g.add_color_stop_rgb(.35,.04,.32,.54); g.add_color_stop_rgb(1,.01,.06,.18); c.set_source(g); c.paint(); c.save(); c.set_operator(C.OPERATOR_ADD)
        for i in range(6): a=1.2+i*.14+.05*math.sin(t*.7+i); g=C.LinearGradient(0,0,0,1400); g.add_color_stop_rgba(0,.5,.9,1,.12+.04*math.sin(t+i*2)); g.add_color_stop_rgba(1,.3,.7,1,0); c.set_source(g); x=-80+i*230; c.move_to(x,0); c.line_to(x+90,0); c.line_to(x+90-math.cos(a)*1500+300,1400); c.line_to(x-math.cos(a)*1500+140,1400); c.close_path(); c.fill()
        c.restore()
        for i,(x,y,r_) in enumerate(_st[:70]): c.new_path(); c.arc(x+12*math.sin(t+i),(y-55*t)%H,2+r_*2,0,7); c.set_source_rgba(.8,.95,1,.35); c.set_line_width(2); c.stroke()
        whale(c,t); yy=1190
        for x in (X0,X0+L_): c.move_to(x,WY+110); c.line_to(x,yy+40)
        c.set_source_rgba(1,1,1,.5); c.set_line_width(3); c.set_dash([10,10]); c.stroke(); c.set_dash([])
        pill(c,'Blue whale: up to 30 m',W/2,560,50,sc=back((t+.1)/.3))
        if t<T1: kopf(c,'The BIGGEST animal','How many buses long is it?'); bus(c,W/2-BL/2,yy); raten(c,t,Q)
        elif t<T2:
            for i in range(3):
                p=ease((t-T1-i*.7)/.6); x=X0+i*BL+(1-p)*1200
                if i<2: bus(c,x,yy)
                else: c.save(); c.rectangle(0,0,X0+L_,H); c.clip(); bus(c,x,yy); c.restore(); c.save(); c.rectangle(X0+L_,0,W,H); c.clip(); bus(c,x,yy,.35); c.restore()
            ok=t>T1+2.5; kopf(c,'Almost 3 buses!' if ok else 'Line them up!','London double-deckers, about 11 m each',GREEN if ok else GOLD)
            if ok: pill(c,'2.7 buses',W/2,1420,100,bg=GOLD,sc=back((t-T1-2.5)/.3)); sparks(c,W/2,1420,t-T1-2.5,1,60)
        elif t<T3:
            n=0; e=emoji('🐘',300)
            for i in range(5):
                p=back((t-T2-.2-i*.28)/.3)
                if p>0: n+=1; c.save(); c.translate(X0+(i+.5)*6*PX,yy-85); c.scale(6*PX/300*max(.08,p),6*PX/300*max(.08,p)); c.set_source_surface(e,-150,-150); c.paint(); c.restore()
            kopf(c,'5 elephants!' if t>T2+2 else 'And elephants?','nose to tail',GREEN if t>T2+2 else GOLD); soft(c,str(n),W/2,1460,190,GOLD)
        else:
            n=0; w_=L_/17
            for i in range(17):
                p=back((t-T3-.15-i*.1)/.25)
                if p>0: n+=1; mensch(c,X0+i*w_+2,yy-30+4*math.sin(t*4+i),w_*.95)
            if t<T4: kopf(c,'17 people!' if t>T3+2.3 else 'And people?','lying head to toe',GREEN if t>T3+2.3 else GOLD); soft(c,str(n),W/2,1460,190,GOLD)
            else: kopf(c,'Heavier than any dinosaur?','Yes: the heaviest animal ever known',GREEN); pill(c,'Did you know that?',W/2,1400,60,bg=GOLD,sc=back((t-T4)/.3)); soft(c,'Comment YES or NO!',W/2,1520,56,WHITE); sparks(c,W/2,1400,t-T4,5,80); mark(c,'ml',1610)
        quelle(c,'Lengths at true scale · Source: Guinness World Records')
    go(k,DUR,frame,ev,T4,'2',st,[1,T1+1.2,T1+3,T2+1,T2+2.6,T3+1,T3+2.8,T4+.8])
# ---------- sz5
def graben(k,st):
    Y0=470; PX=1040/10935; Q=3.8; T1=Q; T2=T1+3.4; T3=T2+2.8; T4=T3+3.6; DUR=T4+3.0; D=lambda m:Y0+m*PX; r=np.random.default_rng(6); EX=560
    def prof(side):
        y=np.linspace(Y0+20,1660,70); d=(y-Y0)/PX; w=np.interp(d,[0,2500,5000,8000,10200,10935,13000],[490,478,455,430,405,320,-60]); w=w+np.convolve(r.normal(0,26,74),np.ones(5)/5,'valid'); return y,EX+side*w
    LFT,RGT=prof(-1),prof(1)
    m=[(0,.0),(.10,.17),(.17,.22),(.25,.42),(.31,.47),(.38,.70),(.44,.80),(.50,1.0),(.55,.86),(.61,.78),(.68,.55),(.75,.47),(.83,.26),(.90,.18),(1,0)]
    ev=[(0,'boom',.6)]+[(Q-j,'tick',.9) for j in (3,2,1)]+[(T1,'whoosh',.9),(T1+1.7,'boom',.8),(T2,'ding',.9),(T3,'whoosh',.7)]+[(T3+.15+i*.17,'pop',.8) for i in range(13)]+[(T4,'boom',.8),(T4+.03,'ding',1)]
    def berg(c,yb,al=1):
        h=8849*PX; w=640; c.push_group(); P=[(EX-w/2+x*w,yb-v*h) for x,v in m]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); g=C.LinearGradient(EX-w/2,0,EX+w/2,0); g.add_color_stop_rgb(0,.62,.66,.76); g.add_color_stop_rgb(.49,.48,.51,.62); g.add_color_stop_rgb(.52,.26,.28,.38); g.add_color_stop_rgb(1,.36,.38,.48); c.set_source(g); c.fill_preserve(); c.clip()
        q=np.random.default_rng(9); c.set_line_width(3)
        for _ in range(70): x=q.uniform(EX-w/2,EX+w/2); y=yb-q.uniform(0,.9)*h; c.move_to(x,y); c.line_to(x+(x-EX)*.22+q.uniform(-10,10),y+q.uniform(30,100)); c.set_source_rgba(*((1,1,1) if x<EX else (0,0,.05)),.13); c.stroke()
        c.move_to(EX-300,yb-h*1.1); c.line_to(EX+300,yb-h*1.1); ys=yb-h*.66
        for i in range(17): c.line_to(EX+300-i*37.5,ys+(44 if i%2 else -20)+q.uniform(-14,14))
        c.close_path(); g=C.LinearGradient(EX-160,0,EX+160,0); g.add_color_stop_rgb(0,1,1,1); g.add_color_stop_rgb(.5,.93,.96,1); g.add_color_stop_rgb(.52,.66,.74,.88); g.add_color_stop_rgb(1,.74,.82,.94); c.set_source(g); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(al)
    def frame(c,t):
        g=C.LinearGradient(0,0,0,Y0); g.add_color_stop_rgb(0,.10,.22,.42); g.add_color_stop_rgb(1,.55,.78,.92); c.set_source(g); c.paint(); g=C.LinearGradient(0,Y0,0,1560); g.add_color_stop_rgb(0,.08,.52,.72); g.add_color_stop_rgb(.2,.03,.28,.52); g.add_color_stop_rgb(.6,.02,.10,.26); g.add_color_stop_rgb(1,.01,.03,.10); c.set_source(g); c.move_to(0,H); c.line_to(0,Y0); [c.line_to(x,Y0+7*math.sin(x/70+t*2)) for x in range(0,W+20,20)]; c.line_to(W,H); c.close_path(); c.fill()
        for i,(x,y,r_) in enumerate(_st[:80]):
            Y=(y-22*t)%H
            if Y>Y0+30: c.new_path(); c.arc(x,Y,r_*1.3,0,7); c.set_source_rgba(.8,.95,1,.25); c.fill()
        p=sm((t-T1)/1.7); yb=D(10935)-(1-p)*1500
        if T1<t<T3+.3: berg(c,yb,1-sm((t-T3)/.3))
        for (y,x),sd in ((LFT,-60),(RGT,W+60)):
            c.move_to(sd,Y0+20); [c.line_to(a,b) for a,b in zip(x,y)]; c.line_to(sd,1660); c.close_path(); g=C.LinearGradient(0,Y0,0,1660); g.add_color_stop_rgb(0,.44,.36,.30); g.add_color_stop_rgb(.4,.24,.20,.22); g.add_color_stop_rgb(1,.10,.08,.13); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.85,.72,.55,.55); c.set_line_width(4); c.stroke()
        c.rectangle(0,D(10935),W,H); g=C.LinearGradient(0,D(10935),0,H); g.add_color_stop_rgb(0,.20,.16,.20); g.add_color_stop_rgb(1,.04,.03,.07); c.set_source(g); c.fill(); c.rectangle(0,D(10935),W,4); c.set_source_rgba(.85,.72,.55,.7); c.fill()
        for d_,s in ((0,'Sea level'),(3810,'Titanic wreck: 3.8 km'),(10935,'Challenger Deep: about 10.9 km')):
            y=D(d_); 
            if d_ and d_<9000: c.move_to(60,y); c.line_to(W-60,y); c.set_source_rgba(1,1,1,.45); c.set_line_width(2.5); c.set_dash([9,11]); c.stroke(); c.set_dash([])
            if d_==0: text(c,s,W-40,y-22,34,WHITE,False,align=1,outline=6)
            elif d_<9000: (text(c,s,W-40,y-14,34,(.85,.94,1),False,align=1,outline=7))
            else: soft(c,s,W/2,y+58,40,WHITE,False)
        n=0
        if t>=T3:
            for i in range(13):
                q=(t-T3-.15-i*.17)/.3
                if q<=0: break
                n+=1; h=828*PX; y=D(10935)-i*h-(1-ease(q))*420; c.save(); c.translate(EX,0); c.scale(3.4,1); c.translate(-EX,0); burj(c,EX,y,h); c.restore()
        if T1+1.7<t<T3: # Restwasser
            a=back((t-T1-1.9)/.3); y1,y2=D(0)+8,D(2086)-6; x=EX; c.move_to(x,y1); c.line_to(x,y2); c.set_source_rgba(*GOLD,min(1,max(0,a))); c.set_line_width(7); c.stroke()
            for y,s in ((y1,1),(y2,-1)): c.move_to(x-16,y+20*s); c.line_to(x,y); c.line_to(x+16,y+20*s); c.stroke()
            pill(c,'2 km of water left',x,(y1+y2)/2,52,bg=GOLD,sc=max(.01,a))
        if t<T1: kopf(c,'The deepest hole','Would Mount Everest fit inside?'); ring(c,EX,930,1-t/Q,max(1,min(4,int(math.ceil(Q-t-.0001)))),r=100); pill(c,'Comment YES or NO!',EX,1110,56,bg=GOLD,sc=back((t-.5)/.3))
        elif t<T2-.6: kopf(c,'Drop it in!','Mount Everest: 8.85 km')
        elif t<T3: kopf(c,'Everest DISAPPEARS!','The peak is still 2 km under water',GREEN); sparks(c,EX,D(2086),t-T2+.6,2,70)
        elif t<T4: kopf(c,'Now Burj Khalifas','the tallest building on Earth'); soft(c,str(n),W-190,1240,170,GOLD)
        else: kopf(c,'13 Burj Khalifas!','stacked on top of each other',GREEN); pill(c,'13×',W-200,1230,110,bg=GOLD,sc=back((t-T4)/.3)); sparks(c,W-200,1230,t-T4,3,80); mark(c,'ml',1660)
        quelle(c,'Height at true scale, width not · Sources: NOAA, Guinness World Records')
    go(k,DUR,frame,ev,T4,'2',st,[1,T1+.7,T1+1.5,T2+.8,T3+1.2,T4-.3,T4+.8])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: dict(sz1=sonne,sz2=wal,sz3=turm,sz4=planeten,sz5=graben)[k](k,s)
