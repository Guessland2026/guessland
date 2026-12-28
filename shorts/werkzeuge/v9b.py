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
    vb,L=PQ[k]; T0=[0,6.8,13.6]; Q=4.7; DUR=21.2; B=hbg(sum(map(ord,k)),.9); CW,CH=440,480; ev=[(0,'boom',.6)]
    for i in range(3): a=T0[i]+Q; ev+=[(T0[i],'whoosh',.7)]+[(T0[i]+.08*q,'pop',.4) for q in range(4)]+[(a-j,'tick',1) for j in (3,2,1)]+[(a,'ding',.9),(a,'boom',.7)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; ids,win,why=L[i]; buehne(c,t,B); dust(c,t); c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); e=ease(rev/.35) if rev>0 else 0
        XY=[(W/2+(q%2-.5)*(CW+34),640+(q//2)*(CH+38)) for q in range(4)]
        if rev>0: # goldenes Band zwischen den beiden
            (x1,y1),(x2,y2)=XY[win[0]],XY[win[1]]
            for lw,al in ((60,.18),(30,.35),(13,1)): c.move_to(x1,y1); c.line_to(x1+(x2-x1)*e,y1+(y2-y1)*e); c.set_source_rgba(1,.82,.35,al); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
        for q in [z for z in range(4) if z not in win]+list(win):
            x,y=XY[q]; id_=ids[q]; nm=P_[id_][0]; yr=P_[id_][1]; w=q in win; z=(back((u-q*.07+.12)/.35) if u<.8 else 1)*(1 if rev<=0 else (1+.03*e+.012*math.sin(t*6) if w else 1-.08*e)); c.save(); c.translate(x,y); c.rotate(.012*math.sin(t*1.8+q*2)); c.scale(max(z,.01),max(z,.01))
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
        end=i==2 and rev>1.6; head(c,'How many did you get?' if end else f'Which TWO {vb}',('0, 1, 2 or all 3? Comment!' if end else f'at the same time? ROUND {i+1} of 3'),GOLD if end else LC[i])
        if rev<=0: ring(c,W/2,900,1-u/Q,max(1,min(4,int(math.ceil(Q-u-.0001)))),r=80); 
        if rev<=0 and u>Q-1.15: pill(c,'Comment your answer!',W/2,1470,52,bg=GOLD,sc=back((u-Q+1.15)/.25))
        if rev>0: pill(c,why,W/2,1470,54 if len(why)<27 else 50,bg=GOLD,sc=back((rev-.25)/.3))
        if end: mark(c,'hr',1575)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q,'8',k,st and [.4,Q-.5,Q+1.3,T0[1]+2,T0[1]+Q+1.3,T0[2]+2,T0[2]+Q+1.2,DUR-.5])
def run(k,s): (coast if k[0]=='l' else pair)(k,s)
