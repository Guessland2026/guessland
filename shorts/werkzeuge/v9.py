"""28.12.2026: bessere Fassungen der Gewinner und neue Tests. python3 v9.py f2 h2 c3 t1 l2 pair1 [-s]   Ergebnis: /home/claude/prod/v9
f = eine Flagge ist falsch (wehender Stoff, Lupe) | h = drei groesste Laender weg | c = eine Farbe tauschen | t = Flagge drehen (Guessland)
l = Laender ohne Kueste (Map Lies) | pair = welche zwei lebten zur gleichen Zeit? (History Royale). Groessenvergleiche: gross.py"""
import sys,cv2; from lib import *; import lib,geo,v2,v3
from v2 import FN,fin,brand
from v3 import soft,sparks,TOP,surf,ring,head as khead
OUT='/home/claude/prod/v9'; LC=[GREEN,GOLD,(1,.45,.36)]; LV=['EASY','MEDIUM','HARD']
def np_flag(code,w=640): return np.array(Image.open(io.BytesIO(cairosvg.svg2png(url=f'node_modules/flag-icons/flags/4x3/{code}.svg',output_width=w,output_height=w*3//4))).convert('RGB'))[...,::-1].astype('f4')
def hexc(h): return np.array([int(h[j:j+2],16) for j in (4,2,0)],'f4')
def cloth(a,t,amp=11,ph0=0):
    """wehender Stoff, fuellt den ganzen Rahmen"""
    h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4')); ph=X/w*8+Y/h*1.1-t*4+ph0; mx=X+3*np.cos(ph); my=(Y-h/2)*.955+h/2+amp*.5*np.sin(ph)
    r=cv2.remap(a,mx,my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return surf(np.ascontiguousarray(np.clip(r*(1+.17*np.cos(ph+.6))[...,None],0,255).astype('u1')))
_x0=[(np.random.default_rng(i).uniform(0,W),np.random.default_rng(i+50).uniform(0,H),np.random.default_rng(i+90).uniform(2,6)) for i in range(46)]
def bg(c,t,a=(.07,.16,.30)):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.02,.05,.12); g.add_color_stop_rgb(.45,*a); g.add_color_stop_rgb(1,.02,.04,.10); c.set_source(g); c.paint()
    c.save(); c.set_operator(C.OPERATOR_ADD); c.translate(W/2,880); c.rotate(t*.09)
    for i in range(12):
        q=i*math.pi/6; g=C.RadialGradient(0,0,80,0,0,1250); g.add_color_stop_rgba(0,.35,.6,1,.13); g.add_color_stop_rgba(1,.2,.4,1,0); c.set_source(g); c.move_to(0,0); c.arc(0,0,1250,q-.11,q+.11); c.close_path(); c.fill()
    c.restore()
    for i,(x,y,r) in enumerate(_x0): c.new_path(); c.arc((x+20*math.sin(t*.6+i))%W,(y-26*t)%H,r,0,7); c.set_source_rgba(.75,.88,1,.16+.12*math.sin(t*2+i)); c.fill()
def head(c,title,sub,col): soft(c,title,W/2,226,92,WHITE,maxw=W-80); w=min(W-60,tw(c,sub,44,False)+64); rr(c,W/2-w/2,264,w,74,37); c.set_source_rgba(.02,.05,.13,.88); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(3); c.stroke(); text(c,sub,W/2,316,44,col,False,maxw=w-40)
def uhr(c,u,Q,y=1515):
    """Countdown; in der letzten Sekunde Aufruf zum Kommentieren (Regel vom 26.12.)"""
    ring(c,W/2,y,1-u/Q,max(1,min(4,int(math.ceil(Q-u-.0001)))),r=84)
    if u>Q-1.15: p=back((u-Q+1.15)/.25); pill(c,'Comment your answer!',W/2,y-165,50,bg=GOLD,sc=p*(1+.02*math.sin(u*18)))
def shock(c,x,y,u,col=GOLD,R=430):
    if 0<u<.6: q=u/.6; c.new_path(); c.arc(x,y,60+R*ease(q),0,7); c.set_source_rgba(*col,1-q); c.set_line_width(22*(1-q)+3); c.stroke()
# ================= f: eine Flagge ist falsch
def swap(code,a,b):
    """zwei Farben vertauschen (weich an den Kanten)"""
    m=np_flag(code); A,B=hexc(a),hexc(b); d=B-A; k=((m-A)@d)/(d@d); near=np.linalg.norm(m-(A+np.clip(k,0,1)[...,None]*d),axis=2)<60; o=m.copy(); kk=np.clip(k,0,1)[...,None]; o[near]=(B+(A-B)*kk)[near]; return o
def usa():
    m=np_flag('us',640); s=C.ImageSurface(C.FORMAT_ARGB32,640,480); c=C.Context(s); n=11
    for i in range(n): c.set_source_rgb(*((.70,.13,.20) if i%2==0 else (1,1,1))); c.rectangle(0,i*480/n,640,480/n+1); c.fill()
    o=np.frombuffer(bytes(s.get_data()),'u1').reshape(480,640,4)[...,:3].astype('f4').copy(); blue=(m[...,0]>m[...,2]+20); xs=np.where(blue[60])[0].max()+1; ys=np.where(blue[:,5])[0].max()+1; o[:round(480*6/11),:xs]=cv2.resize(m[:ys,:xs],(int(xs),round(480*6/11))); return o
def ca():
    m=np_flag('ca'); o=m.copy(); red=np.clip((255-m[...,1])/255,0,1)[...,None]; mid=slice(165,475); o[:,mid]=(255*(1-red)+np.array([170,70,10],'f4')*red)[:,mid]; return o
def nz():
    m=np_flag('nz'); o=m.copy(); q=np.clip((m[...,2]-m[...,0])/120,0,1)[...,None]; q[:, :300]=0; o=m*(1-q)+255*q; return o
FF={'f2':[(1,['ca','se','in','gb'],lambda:swap('se','006aa7','fecc00'),'Sweden: a YELLOW cross on blue'),
          (2,['tr','za','kr','pt'],lambda:swap('kr','cd2e3a','0047a0'),'South Korea: RED goes on top'),
          (3,['br','au','mx','us'],usa,'The USA has 13 stripes, not 11')],
    'f3':[(2,['fr','jp','in','ch'],lambda:swap('in','ff9933','128807'),'India: ORANGE goes on top'),
          (0,['es','de','gr','za'],lambda:swap('es','aa151b','f1bf00'),'Spain: RED, yellow, red'),
          (3,['gb','br','kr','nz'],nz,'New Zealand: the stars are RED')],
    'f4':[(0,['ca','it','jp','se'],ca,'Canada: the leaf is RED'),
          (2,['de','co','ke','no'],lambda:np_flag('ke')[::-1].copy(),'Kenya: BLACK goes on top'),
          (1,['vn','tr','gr','us'],lambda:np_flag('tr')[:,::-1].copy(),'Turkey: the moon opens RIGHT')],
    'f5':[(1,['fr','br','jp','de'],lambda:swap('br','229e45','f8e509'),'Brazil: a YELLOW diamond on green'),
          (3,['za','in','pt','cz'],lambda:np_flag('cz')[:,::-1].copy(),'Czechia: the triangle is on the LEFT'),
          (0,['no','au','kr','us'],lambda:swap('no','00205b','ffffff'),'Norway: a BLUE cross, white edges')]}
CW,CH=480,360
def fake(k,st):
    L=FF[k]; T0=[0,6.6,13.2]; Q=4.4; DUR=20.6; D=[([np_flag(x) for x in codes],fk()) for _,codes,fk,_ in L]
    ev=[(0,'boom',.6)]
    for i in range(3): a=T0[i]+Q; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'wrong',.7),(a,'boom',.5),(a+.95,'ding',.9)]
    def card(c,s,x,y,sc,edge,dim=0,rot=0):
        c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(sc,.01),max(sc,.01))
        for d,al in ((46,.10),(26,.16),(10,.24)): rr(c,-CW/2-d/2,-CH/2-d/2+16,CW+d,CH+d,40); c.set_source_rgba(0,0,.03,al); c.fill()
        rr(c,-CW/2,-CH/2,CW,CH,30); c.save(); c.clip(); c.scale(CW/s.get_width(),CH/s.get_height()); c.set_source_surface(s,-s.get_width()/2,-s.get_height()/2); c.paint()
        if dim: c.set_source_rgba(.02,.05,.13,dim); c.paint()
        c.restore(); rr(c,-CW/2,-CH/2,CW,CH,30); c.set_source_rgb(*(edge or (.9,.95,1))); c.set_line_width(13 if edge else 5); c.stroke(); c.restore()
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; pos,codes,_,why=L[i]; real,fk=D[i]; bg(c,t); fix=rev>.95
        e=ease(rev/.35)*(1 if rev<1.75 else 1); XY=[(W/2+(q%2-.5)*(CW+36),640+(q//2)*(CH+96)) for q in range(4)]
        for q in [z for z in range(4) if z!=pos]+[pos]:
            x,y=XY[q]; wrong=q==pos; sc=back((u-q*.06+.12)/.3) if u<.7 else 1
            if rev<=0: card(c,cloth(fk if wrong else real[q],t,ph0=q*1.7),x,y,sc*(1+.012*math.sin(u*4+q)),None); 
            elif not wrong: card(c,cloth(real[q],t,ph0=q*1.7),x,y,1-.06*e,None,.66*e)
            else: # falsche Flagge kommt gross in die Mitte, faerbt sich richtig
                X=x+(W/2-x)*e; Y=y+(868-y)*e; m=min(1,max(0,(rev-.95)/.3)); im=fk*(1-m)+real[q]*m; card(c,cloth(im,t,ph0=q*1.7),X,Y,1+.82*e,GREEN if fix else RED,0,.03*math.sin(rev*24)*max(0,1-rev/.6)); shock(c,X,Y,rev-.95,GREEN,620); sparks(c,X,Y,rev-.95,i,70)
                pill(c,'REAL' if fix else 'FAKE!',W/2,868+CH*.91+60,84,bg=GREEN if fix else RED,fg=WHITE,sc=back((rev-(.95 if fix else .1))/.3))
            if rev<=0: pill(c,'ABCD'[q],x+CW/2-46,y+CH/2-46,48,bg=GOLD,sc=min(1,sc))
        end=i==2 and rev>2.0; head(c,'How many did you spot?' if end else ('One flag is WRONG' if rev<=0 else 'It was '+'ABCD'[pos]+'!'),'0, 1, 2 or all 3? Comment!' if end else (why if rev>.5 else f'LEVEL {i+1}: {LV[i]}'),GOLD if end or rev>.5 else LC[i])
        if rev<=0: uhr(c,u,Q,1545)
        if end: brand(c,1560)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q+.95,'6',k,st and [.3,3.8,Q+.6,Q+1.6,T0[1]+3,T0[1]+Q+.6,T0[1]+Q+1.6,T0[2]+3,T0[2]+Q+.6,T0[2]+Q+1.6,DUR-.5])
# ================= h: drei groesste Laender weg
EU="Austria|Belgium|Bulgaria|Croatia|Cyprus|Czechia|Denmark|Estonia|Finland|France|Germany|Greece|Hungary|Ireland|Italy|Latvia|Lithuania|Luxembourg|Malta|Netherlands|Poland|Portugal|Romania|Slovakia|Slovenia|Spain|Sweden".split('|')
EUR=EU[:4]+EU[5:]+"United Kingdom|Norway|Iceland|Switzerland|Ukraine|Belarus|Russia|Moldova|Serbia|Montenegro|Bosnia and Herz.|Macedonia|Albania|Kosovo|Liechtenstein|Andorra|Monaco|San Marino|Vatican".split('|')
SEA_="Indonesia|Myanmar|Thailand|Vietnam|Malaysia|Philippines|Laos|Cambodia|Timor-Leste|Brunei|Singapore".split('|')
OC="Australia|Papua New Guinea|New Zealand|Solomon Is.|Fiji|Vanuatu|New Caledonia".split('|')
AR="Saudi Arabia|Yemen|Oman|United Arab Emirates|Qatar|Kuwait|Bahrain".split('|'); CA_="Guatemala|Belize|Honduras|El Salvador|Nicaragua|Costa Rica|Panama".split('|')
HL={'h2':[('EUROPE',EUR,['Russia','Ukraine','France'],(20,54),lambda x,y:-26<x<61 and 34<y<72,'Which continent is this?'),('SOUTHEAST ASIA',SEA_,['Myanmar','Indonesia','Thailand'],(115,5),lambda x,y:90<x<142 and -12<y<29,'Which region is this?'),('OCEANIA',OC,['Australia','Papua New Guinea','New Zealand'],(150,-24),lambda x,y:110<x<180 and -48<y<2,'Which continent is this?')],
    'h3':[('ARABIAN PENINSULA',AR,['Saudi Arabia','Yemen','Oman'],(48,22),lambda x,y:30<x<62 and 11<y<34,'Which region is this?'),('CENTRAL AMERICA',CA_,['Nicaragua','Honduras','Guatemala'],(-85,13),lambda x,y:-93<x<-76 and 6<y<19,'Which region is this?'),('EUROPEAN UNION',EU,['France','Spain','Sweden'],(12,52),lambda x,y:-12<x<35 and 34<y<72,'Which club of countries?')]}
def holes(k,st):
    from shapely.geometry import box,Polygon
    G=v3.world(); S=[]
    for title,lst,rem,c0,flt,q_ in HL[k]:
        P={}
        for n in lst:
            rs=[]
            for q in G.get(n,[]):
                if len(q)<4: continue
                if n=='Russia': # nur der europaeische Teil (bis etwa Ural)
                    q=np.stack([np.where(q[:,0]<0,q[:,0]+360,q[:,0]),q[:,1]],1)
                    if q[:,0].min()>60: continue
                    z=Polygon(q).buffer(0).intersection(box(19,40,60,69.8)); rs+=[np.array(p.exterior.coords) for p in geo.polys(z)] if not z.is_empty else []
                elif flt(q[:,0].mean(),q[:,1].mean()): rs.append(q)
            ps=[geo.laea(q,*c0) for q in rs]
            if ps: P[n]=ps
        assert all(r in P for r in rem),(title,rem); print(title,'fehlt in Karte:',[n for n in lst if n not in P])
        a=np.concatenate([z for v in P.values() for z in v]); x0,y0=a.min(0); x1,y1=a.max(0); s=min(1000/(x1-x0),860/(y1-y0)); S.append((title,{n:[(lambda z:z[::max(1,len(z)//700)])(np.stack([W/2+(z[:,0]-(x0+x1)/2)*s,870+(z[:,1]-(y0+y1)/2)*s],1)) for z in v if max(np.ptp(z[:,0]),np.ptp(z[:,1]))*s>1.2] for n,v in P.items()},rem,q_))
    T0=[0,6.5,13.0]; Q_=4.4; DUR=20.4; ev=[(0,'boom',.6)]
    for i in range(3): a=T0[i]+Q_; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8)]+[(a+.4+q*.22,'boom',.45) for q in range(3)]
    def bb(Q): m=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); return (m[:,0].min(),m[:,1].min(),m[:,0].max(),m[:,1].max())
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_; title,P,rem,qu=S[i]; bg(c,t,(.05,.18,.30)); c.save()
        hit=sum(math.exp(-9*(rev-.4-q*.22))*math.sin(60*(rev-.4-q*.22)) for q in range(3) if rev>.4+q*.22); z=.96+.04*ease(u/.5)+.03*min(1,u/Q_); c.translate(W/2,870+9*hit); c.scale(z,z); c.translate(-W/2,-870); c.set_line_join(C.LINE_JOIN_ROUND)
        al=[q for n,Q in P.items() if n not in rem for q in Q]; v3.shadow(al,10,22,20,.8,c)
        for d in (12,8,4): c.save(); c.translate(0,d); v3.allp(c,al); c.set_source_rgb(.36,.26,.14); c.fill(); c.restore()
        for n,Q in P.items():
            if n in rem: continue
            v3.allp(c,Q); g=C.LinearGradient(0,430,0,1300); g.add_color_stop_rgb(0,.95,.86,.66); g.add_color_stop_rgb(1,.74,.62,.42); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.30,.22,.13); c.set_line_width(2.2); c.stroke()
        for q,n in enumerate(rem):
            Q=P[n]; v3.allp(c,Q); c.set_source_rgba(0,0,.03,.92); c.fill_preserve(); c.set_source_rgba(*GOLD,.75+.25*math.sin(u*6)); c.set_line_width(5); c.set_dash([16,11],-u*34); c.stroke(); c.set_dash([])
            if rev<=0: b=bb(Q); soft(c,'?',(b[0]+b[2])/2,(b[1]+b[3])/2+28,max(56,min(130,(b[3]-b[1])*.5))*(1+.08*math.sin(u*6+q)),GOLD)
        for q,n in enumerate(rem):
            p=(rev-.05-q*.22)/.35
            if p<=0: continue
            Q=P[n]; b=bb(Q); e=ease(p); c.save(); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; c.translate(mx,my-(1-e)*520); sc=1+(1-e)*.5; c.scale(sc,sc); c.translate(-mx,-my); v3.raised(c,Q,FN[n],None,.45,t,(.5,.5,.5),1,(rev-.6-q*.15)/.7); c.restore(); sparks(c,mx,my,rev-.4-q*.22,q,26)
        lab=[]
        for q,n in enumerate(rem):
            p=(rev-.45-q*.22)/.3; b=bb(P[n]); nm={'United States of America':'USA'}.get(n,n); hw=(tw(c,nm,40)+44)/2; x=min(max((b[0]+b[2])/2,hw+50),W-hw-50); y=(b[1]+b[3])/2
            for X,Y,HW in lab:
                if abs(Y-y)<78 and abs(X-x)<HW+hw: y=Y+78 if y>=Y else Y-78
            lab.append((x,y,hw))
            if p>0: pill(c,nm,x,y,40,sc=back(p))
        c.restore(); c.set_source(TOP); c.rectangle(0,0,W,420); c.fill(); end=i==2 and rev>1.8
        head(c,'How many did you get?' if end else (title.title()+'!' if rev>0 else '3 biggest countries GONE'),'0, 1, 2 or all 3? Comment!' if end else (f'LEVEL {i+1}: '+LV[i] if rev<=0 else 'These 3 were missing'),GOLD if end or rev>0 else LC[i])
        if rev<=0: soft(c,qu,W/2,1395 if u<Q_-1.15 else 1395,60) if u<Q_-1.15 else None; uhr(c,u,Q_,1560)
        else: pill(c,title.title(),W/2,1430,70,bg=GOLD,sc=back(rev/.35))
        if end: brand(c,1570)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q_,'6',k,st and [1.0,3.9,Q_+.3,6.2,8,T0[1]+Q_+1.7,14.5,T0[2]+Q_+1.6,DUR-.5])
# ================= c: eine Farbe tauschen / t: Flagge drehen
R_,W_,G_,B_,O_,Y_=(.80,.08,.14),(1,1,1),(.0,.52,.28),(.0,.24,.62),(1,.53,.20),(.99,.82,.09)
def streif(cs,v,neu=None,p=0):
    s=C.ImageSurface(C.FORMAT_ARGB32,900,600); c=C.Context(s)
    for i,k in enumerate(cs):
        x=(i*300,0,301,600) if v else (0,i*200,900,201); c.rectangle(*x); c.set_source_rgb(*k); c.fill()
        if neu and i==neu[0] and p>0: c.save(); c.rectangle(*x); c.clip(); c.set_source_rgb(*neu[1]); L=1000; c.new_path(); c.arc(x[0]+x[2]/2,x[1]+x[3]/2,L*p*.52,0,7); c.fill(); c.restore()
    return np.frombuffer(bytes(s.get_data()),'u1').reshape(600,900,4)[...,:3].astype('f4').copy()
CQ={'c3':[('Netherlands',[R_,W_,B_],False,(2,G_),'Hungary','blue','green',B_),('Bulgaria',[W_,G_,R_],False,(1,B_),'Russia','green','blue',G_),('Gabon',[G_,Y_,B_],False,(1,W_),'Sierra Leone','yellow','white',Y_)]}
TQ_={'t1':[('Poland',[W_,R_],180,['Indonesia','Monaco'],'Turn it UPSIDE DOWN'),('Ireland',[G_,W_,O_],'flip',['Ivory Coast'],'MIRROR it'),('Netherlands',[R_,W_,B_],90,['France'],'Turn it 90° to the RIGHT')]}
the=lambda n:'the '+n if n=='Netherlands' else n
FN2=dict(FN); FN2['Ivory Coast']='ci'
def wechsel(k,st):
    dreh=k in TQ_; L=(TQ_ if dreh else CQ)[k]; T0=[0,7.0,14.0]; Q=5.0; DUR=21.8; TW=1.0; ev=[(0,'boom',.6)]
    for i in range(3): a=T0[i]+Q; ev+=[(T0[i],'whoosh',.6),(T0[i]+TW,'whoosh',.8)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.9),(a,'boom',.6)]
    def tuch(c,a,t,y,rot=0,sx=1,z=1,edge=WHITE):
        s=cloth(a,t,16); w,h=s.get_width(),s.get_height(); c.save(); c.translate(W/2,y); c.scale(z,z); c.rotate(rot); c.scale(sx if abs(sx)>.02 else .02,1)
        for d,al in ((60,.10),(34,.16),(14,.24)): rr(c,-w/2-d/2,-h/2-d/2+20,w+d,h+d,40); c.set_source_rgba(0,0,.03,al); c.fill()
        rr(c,-w/2,-h/2,w,h,26); c.save(); c.clip(); c.set_source_surface(s,-w/2,-h/2); c.paint(); c.restore(); rr(c,-w/2,-h/2,w,h,26); c.set_source_rgb(*edge); c.set_line_width(9); c.stroke(); c.restore()
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; q=L[i]; bg(c,t); p=max(0,min(1,(u-TW)/.8)); e=p*p*(3-2*p); y=790; z=back((u+.1)/.35)*(1+.012*math.sin(t*4))*(.94+(.06*ease(rev/.3) if rev>0 else 0)); edge=GREEN if rev>0 else WHITE
        if dreh:
            n,cs,rot,ans,how=q; v=len(cs)==3 and rot=='flip'
            if len(cs)==2:
                a=np.zeros((600,900,3),'f4'); a[:300]=np.array(cs[0])[::-1]*255; a[300:]=np.array(cs[1])[::-1]*255
            else: a=streif(cs,v)
            if rot=='flip': tuch(c,a,t,y,0,math.cos(math.pi*e),z,edge)
            else: tuch(c,a,t,y,math.radians(rot)*e,1,z*(1-(.10*math.sin(math.pi*e)) if rot==180 else 1-.12*e),edge)
            sub=how
        else:
            n,cs,v,neu,ans1,fa,fb,_=q; ans=[ans1]; a=streif(cs,v,neu,e); tuch(c,a,t,y,0,1,z,edge); sub=f'{fa.upper()} becomes {fb.upper()}'
        c.set_source(TOP); c.rectangle(0,0,W,420); c.fill(); end=i==2 and rev>1.4; shock(c,W/2,y,rev,GREEN,640); sparks(c,W/2,y,rev,i,80)
        head(c,'How many did you get?' if end else (('TURN the flag' if dreh else 'Change ONE color') if rev<=0 else 'It is '+' or '.join(ans)+'!'),'0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',GOLD if end else LC[i])
        yy=1262 if not(dreh and q[2]==90) else 1290
        if u<TW: pill(c,f'This is {the(n)}',W/2,yy,64,flagcode=FN2[n],sc=back((u+.1)/.3))
        elif rev<=0: pill(c,sub,W/2,yy,60,bg=GOLD,sc=back((u-TW)/.3)); (soft(c,'Which country is it NOW?',W/2,yy+118,58) if u<Q-1.15 else None); uhr(c,u,Q,1560)
        elif len(ans)==1: pill(c,ans[0],W/2,yy,88,flagcode=FN2[ans[0]],sc=back(rev/.3)); soft(c,f'It was {the(n)}',W/2,yy+140,50,(.85,.9,1),False)
        else: [pill(c,s,W/2,yy+j*125,66,flagcode=FN2[s],sc=back((rev-j*.15)/.3)) for j,s in enumerate(ans)]
        text(c,'Shades and proportions of real flags differ slightly',W/2,1690,30,(.75,.82,.92),False)
        if end: brand(c,1585)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q,'8',k,st and [.5,1.45,3,Q-.4,Q+1.2,T0[1]+.5,T0[1]+1.35,T0[1]+3,T0[1]+Q+1,T0[2]+1.4,T0[2]+3.5,T0[2]+Q+.9,DUR-.5])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']:
        if k in FF: fake(k,s)
        elif k in HL: holes(k,s)
        elif k in CQ or k in TQ_: wechsel(k,s)
        else: import v9b; v9b.run(k,s)
