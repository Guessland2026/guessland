"""Teil 2 von v9.py: l2 Laender ohne Kueste (Map Lies), pair1-3 'Which TWO lived at the same time?' (History Royale)"""
from v9 import *
import v4
from v4 import buehne,dust,hbg,mark,glanz
# ---------- Laender ohne Kueste
KO=[('SOUTH AMERICA',['Bolivia','Paraguay'],(-60,-20),48,'Bolivia and Paraguay'),
 ('EUROPE',['Austria','Czechia','Hungary','Slovakia','Switzerland','Serbia','Macedonia','Belarus','Moldova','Luxembourg','Liechtenstein','Andorra','San Marino','Vatican'],(18,49),42,'Austria · Hungary · Serbia · Belarus …'),
 ('AFRICA',['Chad','Niger','Mali','Burkina Faso','Central African Rep.','S. Sudan','Ethiopia','Uganda','Rwanda','Burundi','Zambia','Zimbabwe','Malawi','Botswana','Lesotho','eSwatini'],(18,2),78,'Chad · Ethiopia · Zambia · Botswana …'),
 ('ASIA',['Kazakhstan','Mongolia','Uzbekistan','Turkmenistan','Kyrgyzstan','Tajikistan','Afghanistan','Nepal','Bhutan','Laos','Armenia','Azerbaijan'],(82,37),92,'Mongolia · Nepal · Laos · Kazakhstan …')]
KLEIN={'Liechtenstein':(9.55,47.16),'Andorra':(1.55,42.55),'San Marino':(12.45,43.94),'Vatican':(12.45,41.90),'Luxembourg':(6.1,49.8)}
def yl(la): return 1.25*np.degrees(np.log(np.tan(np.pi/4+.4*np.radians(la))))
def coast(k,st):
    T,_=v3.tex(); PX=30; ymax=yl(80.); hh=int(2*ymax*PX); Y=(np.arange(hh)/PX-ymax); la=-np.degrees((np.arctan(np.exp(np.radians(Y/1.25)))-np.pi/4)/.4); base=cv2.remap(T,np.tile(np.arange(10800,dtype='f4'),(hh,1)),np.tile(((90-la)*30-.5).astype('f4')[:,None],(1,10800)),cv2.INTER_LINEAR)
    base=np.clip(base.astype('f4')*.62,0,255).astype('u1'); half=cv2.resize(base,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    wo={n:[np.stack([x,-yl(np.clip(q[:,1],-79,79.5))],1) for q in r if len(q)>3 for x in v3.ring_x(q)] for n,r in v3.world().items() if n!='Antarctica'}
    T_=[]; t0=2.9
    for g in KO: T_.append(t0); t0+=2.0 if len(g[1])<3 else 3.2
    TD=t0; TE=TD+3.7; DUR=TE+3.0; total=sum(len(g[1]) for g in KO); assert total==44
    cams=[(0,(20,20),205)]+[(T_[i],g[2],g[3]) for i,g in enumerate(KO)]+[(TD,(9.55,47.15),2.4),(TD+1.75,(64,41.5),44),(TE,(20,20),205)]
    lit={n:T_[i]+.35+q*(2.0/max(8,len(g[1])) if len(g[1])>2 else .35) for i,g in enumerate(KO) for q,n in enumerate(g[1])}
    ev=[(0,'boom',.6)]+[(x-.3,'whoosh',.5) for x in T_+[TD,TD+1.75,TE]]+[(v,'pop',.55) for v in lit.values()]+[(TD+.4,'boom',.6),(TD+2.1,'boom',.5),(TE+.3,'ding',.9),(TE+.3,'boom',.7)]
    def cam(t):
        j=max(i for i,x in enumerate(cams) if x[0]<=t+.45); a=cams[max(0,j-1)]; b=cams[j]; e=max(0,min(1,(t-(b[0]-.45))/.85)); e=e*e*(3-2*e); ya,yb=-yl(a[1][1]),-yl(b[1][1]); dr=1-.04*min(1,max(0,t-b[0])/3)
        return a[1][0]+(b[1][0]-a[1][0])*e,ya+(yb-ya)*e,a[2]*(b[2]/a[2])**e*dr
    def frame(c,t):
        cx,cy,wd=cam(t); f=W/wd; B,p=(half,PX/4) if wd>150 else (base,PX); k_=f/p; M=np.float32([[k_,0,W/2-(cx+180)*f],[0,k_,900-(cy+ymax)*f]]); im=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_AREA if k_<.5 else cv2.INTER_LINEAR,borderValue=(46,28,10)); c.set_source_surface(surf(np.ascontiguousarray(im)),0,0); c.paint(); c.set_line_join(C.LINE_JOIN_ROUND)
        if wd>150: # weicher Rand der Weltkarte
            for yk,sg in ((900-(cy+ymax)*f,1),(900+(ymax-cy)*f,-1)):
                g=C.LinearGradient(0,yk-3*sg,0,yk+190*sg); g.add_color_stop_rgba(0,.04,.11,.18,1); g.add_color_stop_rgba(1,.04,.11,.18,0); c.set_source(g); c.rectangle(0,min(yk-3*sg,yk+190*sg),W,193); c.fill()
        scr=lambda z:np.stack([W/2+(z[:,0]-cx)*f,900+(z[:,1]-cy)*f],1); go=[]
        for n,rs in wo.items():
            Q=[]
            for z in rs:
                s=scr(z)
                if s[:,0].max()<0 or s[:,0].min()>W or s[:,1].max()<0 or s[:,1].min()>H: continue
                m=max(1,int(len(s)/max(40,1.3*(np.ptp(s[:,0])+np.ptp(s[:,1]))))); Q.append(s[::m])
            if not Q: continue
            a=max(0,min(1,(t-lit.get(n,99))/.3))
            if a>0: go.append((n,Q,a)); continue
            v3.allp(c,Q); c.set_source_rgba(1,1,1,.45); c.set_line_width(1.8); c.stroke()
        for n,Q,a in go:
            dbl=n in('Liechtenstein','Uzbekistan') and t>=TD and t<TE; c.save(); c.translate(3,7); v3.allp(c,Q); c.set_source_rgba(0,0,.04,.6*a); c.fill(); c.restore(); v3.allp(c,Q); u=t-lit[n]; fl=max(0,1-u/.7); col=(1,.42,.30) if dbl else tuple(GOLD[j]+(1-GOLD[j])*fl for j in range(3)); c.set_source_rgba(*col,.93*a); c.fill_preserve(); c.set_source_rgba(1,1,1,a); c.set_line_width(2.6 if not dbl else 6); c.stroke()
        if wd<100 and wd>15:
            for n,(lo,la_) in KLEIN.items():
                a=t-lit[n]
                if a>0: c.new_path(); c.arc(W/2+(lo-cx)*f,900+(-yl(la_)-cy)*f,13*back(a/.3),0,7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke()
        c.set_source(TOP); c.rectangle(0,0,W,520); c.fill(); g=C.LinearGradient(0,1250,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.45,.01,.02,.07,.82); g.add_color_stop_rgba(1,.01,.02,.07,.95); c.set_source(g); c.rectangle(0,1250,W,H-1250); c.fill()
        n_=sum(t>=v for v in lit.values()); cur=max([i for i,x in enumerate(T_) if x<=t],default=-1)
        if t<T_[0]: head(c,'NO beach at all?','How many countries have no coast?',GOLD); ring(c,W/2,1500,1-t/T_[0],max(1,min(3,int(math.ceil(T_[0]-t-.0001)))),r=92); pill(c,'Comment your guess!',W/2,1335,52,bg=GOLD,sc=back((t-.4)/.3))
        elif t<TD: head(c,KO[cur][0].title(),'These countries have NO coast',GOLD); soft(c,str(n_),W/2,1500,190,GOLD); soft(c,KO[cur][4],W/2,1590,46,WHITE,False,maxw=W-80)
        elif t<TE:
            A=t<TD+1.75; head(c,'DOUBLY landlocked!','All its neighbours have no coast either',(1,.5,.4)); p_=back((t-(TD+.45 if A else TD+2.1))/.3); pill(c,'Liechtenstein' if A else 'Uzbekistan',W/2,1440,80,flagcode='li' if A else 'uz',sc=p_); soft(c,'2 borders to the nearest sea',W/2,1570,50,WHITE,False)
        else: head(c,'44 countries, zero coast','Is yours one of them? Comment!',GOLD); soft(c,'44',W/2,1500,220*(1+.04*math.sin(t*6)),GOLD); mark(c,'ml',1600)
        if t>=T_[0]: text(c,'44 incl. Vatican City · Map: Natural Earth',W/2,1690,28,(.75,.8,.9),False)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,TE+.3,'4',k,st and [1.5,T_[0]+1.5,T_[1]+2.8,T_[2]+2.8,T_[3]+2.8,TD+1.3,TD+3.2,DUR-.7])
# ---------- Welche zwei?
P_=dict(caesar=('Caesar','100–44 BC'),cleopatra=('Cleopatra','69–30 BC'),napoleon=('Napoleon','1769–1821'),shakespeare=('Shakespeare','1564–1616'),elizabeth=('Elizabeth I','1533–1603'),davinci=('da Vinci','1452–1519'),mozart=('Mozart','1756–1791'),columbus=('Columbus','1451–1506'),genghis=('Genghis Khan','c. 1162–1227'),beethoven=('Beethoven','1770–1827'),vangogh=('Van Gogh','1853–1890'),
 wc=('Flush toilet','described 1596','🚽'),nin=('Nintendo','founded 1889','🎮'),bal=('Hot-air balloon','first flights 1783','ballon'),zug=('Steam locomotive','1804','🚂'),cola=('Coca-Cola','since 1886','🥤'))
PQ=dict(pair1=('lived',[(['caesar','napoleon','shakespeare','cleopatra'],(0,3),'25 years at the same time'),(['davinci','elizabeth','mozart','shakespeare'],(1,3),'39 years at the same time'),(['genghis','columbus','davinci','elizabeth'],(1,2),'Born only 1 year apart!')]),
 pair2=('existed',[(['genghis','mozart','beethoven','cleopatra'],(1,2),'21 years at the same time'),(['wc','davinci','elizabeth','columbus'],(0,2),'The Queen had one installed!'),(['napoleon','shakespeare','vangogh','nin'],(2,3),'Van Gogh died in 1890')]),
 pair3=('existed',[(['bal','columbus','shakespeare','napoleon'],(0,3),'Napoleon was a teenager'),(['mozart','zug','elizabeth','beethoven'],(1,3),'Mozart missed it by 13 years'),(['beethoven','vangogh','cola','napoleon'],(1,2),'Van Gogh was 33 years old')]))
_pt={}
# ---------- Zeitstrahl-Beweis (seit 30.12.2026)
LZ=dict(caesar=(-100,-44),cleopatra=(-69,-30),napoleon=(1769,1821),shakespeare=(1564,1616),elizabeth=(1533,1603),davinci=(1452,1519),mozart=(1756,1791),columbus=(1451,1506),genghis=(1162,1227),beethoven=(1770,1827),vangogh=(1853,1890))
AB=dict(wc=1596,nin=1889,bal=1783,zug=1804,cola=1886) # Dinge: ab diesem Jahr, bis heute
def jahre(a,b): return f'{-a}–{-b} BC' if a<0 else f'{a}–{b}'
def strahl(c,ids,win,v,t):
    """vier Lebenslinien auf einer Achse; Achse = die zwei Gesuchten, die anderen ggf. ausserhalb"""
    iv=[LZ.get(k,(AB.get(k),9999)) for k in ids]; a,b=[iv[q] for q in win]; o0,o1=max(a[0],b[0]),min(a[1],b[1]); assert o0<o1
    ende=[x[1] for x in (a,b) if x[1]<9999]; lo=min(a[0],b[0]); hi=max(ende+[a[0],b[0]]); pad=max(12,(hi-lo)*.14); lo-=pad; hi+=pad
    X0,X1=178,W-70; X=lambda y:X0+(X1-X0)*(min(hi,max(lo,y))-lo)/(hi-lo); Y0,RH=1010,104
    z=back(min(1,v/.3)); c.save(); c.translate(W/2,1195); c.scale(.9+.1*z,.9+.1*z); c.translate(-W/2,-1195)
    rr(c,40,925,W-80,500,40); c.set_source_rgba(.05,.02,.02,.90); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
    g_=ease((v-.15)/.75); band=ease((v-.95)/.3)
    if band>0: # gemeinsame Zeit leuchtet
        x0,x1=X(o0),X(o1); x1=max(x1,x0+12); m=(x0+x1)/2; hw=(x1-x0)/2*band; p=.5+.5*math.sin(t*7)
        for d,al in ((26,.10),(12,.16),(0,.30+.10*p)): c.rectangle(m-hw-d,Y0-42,2*hw+2*d,3*RH+84); c.set_source_rgba(1,.83,.32,al); c.fill()
        for x in (m-hw,m+hw): c.move_to(x,Y0-42); c.line_to(x,Y0+3*RH+42); c.set_source_rgba(1,.93,.65,band); c.set_line_width(4); c.stroke()
        lab=jahre(o0,o1); hw_=tw(c,lab,40)/2+30; pill(c,lab,min(max(m,hw_+56),W-hw_-56),Y0+3*RH+62,40,bg=GOLD,sc=back(band))
    for q,k in enumerate(ids):
        y=Y0+q*RH; w=q in win; s0,s1=iv[q]; col=GREEN if w else (.55,.47,.40)
        c.save(); c.new_path(); c.arc(112,y,44,0,7); c.clip_preserve(); c.set_source_rgb(.30,.18,.09); c.fill()
        if len(P_[k])==2: c.translate(112,y); c.scale(.21,.21); c.set_source_surface(bildchen(k),-260,-260); c.paint()
        elif P_[k][2]=='ballon': c.translate(112,y); c.scale(.29,.29); ballon(c,0,0)
        else: sprite(c,emoji(P_[k][2],250),112,y,.26)
        c.restore(); c.new_path(); c.arc(112,y,45,0,7); c.set_source_rgb(*col); c.set_line_width(6); c.stroke()
        c.move_to(X0,y); c.line_to(X1,y); c.set_source_rgba(1,1,1,.10); c.set_line_width(3); c.stroke()
        nm=P_[k][0]; e1=min(s1,hi)
        if s1<lo or s0>hi: # liegt ausserhalb: Pfeil mit Abstand
            frueh=s1<lo; n=int(o0-s1 if frueh else s0-o1); tx=f'{nm}: {n} years {"earlier" if frueh else "later"}'
            d=10*math.sin(t*5)*(-1 if frueh else 1); al=ease((v-.3)/.4); wt=tw(c,tx,36)
            c.push_group(); text(c,tx,(X0+42+wt/2 if frueh else X1-42-wt/2)+d,y+13,36,(.80,.73,.66))
            px,r_=(X0+d,1) if frueh else (X1+d,-1); c.move_to(px,y); c.line_to(px+24*r_,y-15); c.line_to(px+24*r_,y+15); c.close_path(); c.set_source_rgb(.80,.73,.66); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(al)
            continue
        x0=X(s0); x1=x0+max(14,X(e1)-x0)*g_
        if x1-x0<1: continue
        if w: rr(c,x0-6,y-30,x1-x0+12,60,30); c.set_source_rgba(.3,1,.6,.22); c.fill()
        rr(c,x0,y-23,x1-x0,46,min(23,(x1-x0)/2)); c.set_source_rgb(*col); c.fill()
        c.rectangle(x0+8,y-17,max(0,x1-x0-16),9); c.set_source_rgba(1,1,1,.28); c.fill()
        if s1>hi and g_>.9: c.move_to(x1-6,y-34); c.line_to(x1+32,y); c.line_to(x1-6,y+34); c.close_path(); c.set_source_rgb(*col); c.fill()
        if g_<1: c.new_path(); c.arc(x1,y,30,0,7); c.set_source_rgba(1,.95,.7,.55); c.fill()
        lb=f'{nm}  since {s0}' if s1==9999 else nm; z_=34; wl=tw(c,lb,z_)
        xl=max(X0+wl/2,min(X1-wl/2-40,(x0+X(e1))/2)); ly=y-33
        if g_>.5: soft(c,lb,xl,ly,z_,WHITE)
    c.restore()
def bildchen(k):
    if k not in _pt:
        a=cv2.imread(f'/home/claude/prod/bild/hr_{k}.png'); h,w=a.shape[:2]; m=int(w*.04); a=cv2.resize(a[m:h-m,m:w-m],(520,520),interpolation=cv2.INTER_AREA); _pt[k]=surf(np.ascontiguousarray(a))
    return _pt[k]
def ballon(c,x,y):
    c.save(); c.translate(x,y); c.set_line_width(4); c.set_source_rgb(.45,.28,.12)
    for s in (-1,1): c.move_to(s*44,70); c.line_to(s*24,128); c.stroke()
    rr(c,-28,126,56,40,8); c.set_source_rgb(.62,.38,.16); c.fill()
    for i in range(5):
        a,b=[128*math.sin(math.pi*(j/5-.5)) for j in (i,i+1)]
        c.move_to(a*.36,78); c.curve_to(a*.75,40,a,10,a,-34); c.curve_to(a,-100,a*.55,-150,0,-150); c.curve_to(b*.55,-150,b,-100,b,-34); c.curve_to(b,10,b*.75,40,b*.36,78); c.close_path(); c.set_source_rgb(*((.16,.36,.72) if i%2==0 else (.97,.78,.26))); c.fill()
    g=C.RadialGradient(-45,-80,10,0,-40,150); g.add_color_stop_rgba(0,1,1,1,.45); g.add_color_stop_rgba(.5,1,1,1,0); g.add_color_stop_rgba(1,0,0,0,.35); c.new_path(); c.arc(0,-34,126,math.pi,0); c.curve_to(128,30,70,50,46,78); c.line_to(-46,78); c.curve_to(-70,50,-128,30,-126,-34); c.set_source(g); c.fill(); c.restore()
def pair(k,st):
    vb,L=PQ[k]; T0=[0,7.6,15.2]; Q=4.4; DUR=23.4; AUF=.75; B=hbg(sum(map(ord,k)),.9); CW,CH=440,480; ev=[(0,'boom',.6)]
    for i in range(3): a=T0[i]+Q; ev+=[(T0[i],'whoosh',.7)]+[(T0[i]+.08*q,'pop',.4) for q in range(4)]+[(a-j,'tick',1) for j in (3,2,1)]+[(a,'ding',.9),(a,'boom',.7),(a+.75,'whoosh',.6),(a+1.9,'pop',.7)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; ids,win,why=L[i]; buehne(c,t,B); dust(c,t); c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); e=ease(rev/.35) if rev>0 else 0
        XY=[(W/2+(q%2-.5)*(CW+34),640+(q//2)*(CH+38)) for q in range(4)]
        m=ease((rev-AUF)/.45) if rev>AUF else 0 # Beweis: die zwei ruecken hoch, die anderen verschwinden
        if rev>0 and m<1: # goldenes Band zwischen den beiden
            (x1,y1),(x2,y2)=XY[win[0]],XY[win[1]]
            for lw,al in ((60,.18),(30,.35),(13,1)): c.move_to(x1,y1); c.line_to(x1+(x2-x1)*e,y1+(y2-y1)*e); c.set_source_rgba(1,.82,.35,al); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
        for q in [z for z in range(4) if z not in win]+list(win):
            x,y=XY[q]; id_=ids[q]; nm=P_[id_][0]; yr=P_[id_][1]; w=q in win; z=(back((u-q*.07+.12)/.35) if u<.8 else 1)*(1 if rev<=0 else (1+.03*e+.012*math.sin(t*6) if w else 1-.08*e))
            if m>0:
                if w: j=0 if q==win[0] else 1; x+=(W/2+(j-.5)*424-x)*m; y+=(652-y)*m; z*=1-.19*m
                else: z*=1-m; y+=500*m
            if z<=.02: continue
            c.save(); c.translate(x,y); c.rotate(.012*math.sin(t*1.8+q*2)); c.scale(z,z)
            for d,al in ((44,.12),(24,.18),(10,.24)): rr(c,-CW/2-d/2,-CH/2-d/2+16,CW+d,CH+d,44); c.set_source_rgba(0,0,0,al); c.fill()
            rr(c,-CW/2,-CH/2,CW,CH,36); c.save(); c.clip(); g=C.LinearGradient(0,-CH/2,0,CH/2); g.add_color_stop_rgb(0,.36,.22,.10); g.add_color_stop_rgb(1,.12,.06,.04); c.set_source(g); c.paint()
            if len(P_[id_])==2: s=bildchen(id_); zz=(CW/520)*(1.03+.03*math.sin(t*.9+q)); c.save(); c.translate(0,-28); c.scale(zz,zz); c.set_source_surface(s,-260,-260); c.paint(); c.restore()
            else: g=C.RadialGradient(0,-50,10,0,-50,260); g.add_color_stop_rgba(0,1,.85,.5,.75); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.paint(); ballon(c,0,-62+6*math.sin(t*2)) if P_[id_][2]=='ballon' else sprite(c,emoji(P_[id_][2],250),0,-55,1+.03*math.sin(t*4))
            g=C.LinearGradient(0,60,0,CH/2); g.add_color_stop_rgba(0,.06,.03,.02,0); g.add_color_stop_rgba(.45,.06,.03,.02,.88); g.add_color_stop_rgba(1,.06,.03,.02,.98); c.set_source(g); c.paint()
            if rev>0 and not w: c.set_source_rgba(.04,.02,.02,.60*e); c.paint()
            c.restore(); rr(c,-CW/2,-CH/2,CW,CH,36); c.set_source_rgb(*(GREEN if rev>0 and w else GOLD if rev<=0 else (.45,.36,.25))); c.set_line_width(14 if rev>0 and w else 8); c.stroke(); glanz(c,-CW/2,-CH/2,CW,CH,36,t,-q*.4)
            soft(c,nm,0,186 if rev<=0 else 152,56,WHITE,maxw=CW-40)
            if rev>0: soft(c,yr,0,208,40,GOLD if w else (.8,.74,.66),False,maxw=CW-40)
            c.restore()
        if rev>0:
            x,y=[(XY[win[0]][j]+XY[win[1]][j])/2 for j in (0,1)]; sparks(c,x,y,rev,i,70)
        if rev>AUF+.2: strahl(c,ids,win,rev-AUF-.2,t)
        end=i==2 and rev>2.9; head(c,'How many did you get?' if end else f'Which TWO {vb}',('0, 1, 2 or all 3? Comment!' if end else f'at the same time? ROUND {i+1} of 3'),GOLD if end else LC[i])
        if rev<=0: ring(c,W/2,900,1-u/Q,max(1,min(4,int(math.ceil(Q-u-.0001)))),r=80); 
        if rev<=0 and u>Q-1.15: pill(c,'Comment your answer!',W/2,1470,52,bg=GOLD,sc=back((u-Q+1.15)/.25))
        if rev>0: pill(c,why,W/2,1505,54 if len(why)<27 else 50,bg=GOLD,sc=back((rev-.25)/.3))
        if end: mark(c,'hr',1610)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q,'8',k,st and [Q+.6,Q+1.45,Q+2.6,T0[1]+Q+2.6,T0[2]+2,T0[2]+Q+1.1,T0[2]+Q+2.4,DUR-.3])
def run(k,s): (coast if k[0]=='l' else pair)(k,s)
