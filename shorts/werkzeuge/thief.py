"""1.1.2027: Guessland "The country thief" (Ersatz fuer "What if"). python3 thief.py th1 th2 [-s]   Ergebnis: /home/claude/prod/thief
Eine Karte, drei Diebstaehle im Dunkeln, jede Luecke kleiner; am Ende fliegen alle drei Laender aus dem Sack zurueck. Neue Folgen: in TH ergaenzen."""
import sys,cv2; from lib import *; import geo,v2,v3
from v2 import FN,fin,brand,SHOW
from v3 import soft,sparks,surf,ring,TOP,pts,allp,shadow,raised,relsurf,micro,grade,cover,mult
from v9 import shock
OUT='/home/claude/prod/thief'; LC=[GREEN,GOLD,(1,.45,.36)]; LV=['EASY','MEDIUM','HARD']; CY=880
# Region, Kartenmitte, Kameras je Runde (Laenge, Breite, Bildbreite km), Laender, Schlusskamera, Namensschilder im Schlussbild (dx,dy), Titel
TH={'th1':dict(mus='1A',c0=(18,3),cams=[(17,7,9300),(14,8,5000),(32.3,-3.6,1950)],land=['Algeria','Cameroon','Rwanda'],end=(17,6,9000),lab=[(-175,70),(-170,95),(165,105)],hook=['He just STOLE a country','He took ANOTHER one','One more. It is TINY']),
    'th2':dict(mus='8A',c0=(95,32),cams=[(96,33,8200),(101,21,4700),(85,24.5,3100)],land=['Mongolia','Myanmar','Nepal'],end=(97,30,7800),lab=[(0,125),(170,60),(-170,40)],hook=['He just STOLE a country','He took ANOTHER one','One more. Look closer'])}
MERGE={'Somaliland':'Somalia','N. Cyprus':'Cyprus'}   # ohne eigene Flagge saehen sie wie eine Luecke aus
HIDE=.75; SEEK=4.35; RD=HIDE+SEEK; E0=3*RD; LAND=[E0+.65,E0+1.75,E0+2.85]; DUR=E0+6.3
import lib
BASIS={'Nepal':(.86,.08,.24)}   # Flagge ohne Rechteck: Rest in Flaggenfarbe statt durchsichtig
def _np(d):
    im=Image.open(io.BytesIO(cairosvg.svg2png(url='node_modules/flag-icons/flags/1x1/np.svg',output_width=d*2,output_height=d*2))).convert('RGBA'); o=Image.new('RGBA',im.size,(255,255,255,255)); o.alpha_composite(im); m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((6,6,d*2-6,d*2-6),fill=255); q=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(q).ellipse((0,0,d*2-1,d*2-1),fill=(255,255,255,255)); q.paste(o,(0,0),m); lib._fl[('np',d)]=pil2surf(q.resize((d,d),Image.LANCZOS))
def sm(u): u=max(0,min(1,u)); return u*u*(3-2*u)
class Karte:
    def __init__(s,D):
        s.c0=D['c0']; s.cams=[(*geo.laea(np.array([[a,b]],'f8'),*s.c0)[0],w) for a,b,w in D['cams']+[D['end']]]; w=v3.world(); s.L={}; W1=max(c[2] for c in s.cams)
        for m,r in w.items():
            if m=='Antarctica': continue
            for q in r:
                la,lo=math.radians(q[:,1].mean()),math.radians(q[:,0].mean()-s.c0[0]); f0=math.radians(s.c0[1])
                if math.sin(f0)*math.sin(la)+math.cos(f0)*math.cos(la)*math.cos(lo)<-.1: continue
                z=geo.laea(q,*s.c0)
                if np.abs(np.diff(z,axis=0)).max()>4000 or abs(z[:,0]).min()>W1*.75 and np.sign(z[0,0])==np.sign(z[-1,0]) and abs(z[:,0]).min()>W1*.75: continue
                s.L.setdefault(MERGE.get(m,m),[]).append(z)
        print('ohne Flagge:',[(m,round(sum(np.ptp(z[:,0])*np.ptp(z[:,1]) for z in Z)**.5)) for m,Z in s.L.items() if not FN.get(m)])
        s.R=[]
        for x,y,w_ in s.cams: rw=w_*1.16; ow=1700; oh=int(ow*1.86); yc=y+(H/2-CY)*w_/W; s.R.append((rw,(x,yc),ow,oh,*v3.raster(s.c0,(x,yc),rw,ow,oh)))
        s.mid={n:(lambda p:p.representative_point().coords[0])(max((geo.Polygon(z).buffer(0) for z in s.L[n]),key=lambda p:p.area)) for n in D['land']}
        s.ar={n:sum(geo.Polygon(z).buffer(0).area for z in s.L[n]) for n in D['land']}; print({n:round(a/1e3) for n,a in s.ar.items()})
    def bg(s,x,y,w):
        best=None
        for r in sorted(s.R,key=lambda r:r[0]):
            rw,rc,ow,oh,A,B=r; k=rw/ow; best=r
            if abs(x-rc[0])+w/2<=rw/2 and y-CY/W*w>=rc[1]-k*oh/2 and y+(H-CY)/W*w<=rc[1]+k*oh/2: break
        rw,rc,ow,oh,A,B=best; k=(rw/ow)*(W/w); M=np.float32([[k,0,W/2+(rc[0]-x)*W/w-k*ow/2],[0,k,CY+(rc[1]-y)*W/w-k*oh/2]])
        return [cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for q in (A,B)]
def bbox(Q): m=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); return (m[:,0].min(),m[:,1].min(),m[:,0].max(),m[:,1].max())
_st=np.random.default_rng(4).uniform(0,1,(260,3))
def loch(c,Q,t,hint):
    """Loch in der Karte: Wand mit Tiefe, darunter Sternenhimmel"""
    b=bbox(Q); d=max(9,min(30,(b[3]-b[1])*.12)); c.save(); allp(c,Q); c.clip(); c.set_source_rgb(.42,.29,.15); c.paint()
    for j in range(5): c.save(); c.translate(0,d*(j+1)/5); allp(c,Q); u=j/4; c.set_source_rgb(.34-.30*u,.23-.20*u,.13-.06*u); c.fill(); c.restore()
    c.save(); c.translate(0,d); allp(c,Q); c.clip(); g=C.RadialGradient((b[0]+b[2])/2,(b[1]+b[3])/2,4,(b[0]+b[2])/2,(b[1]+b[3])/2,max(b[2]-b[0],b[3]-b[1])*.6); g.add_color_stop_rgb(0,.10,.10,.27); g.add_color_stop_rgb(1,.012,.016,.05); c.set_source(g); c.paint()
    for x,y,r in _st:
        X=b[0]+x*(b[2]-b[0]); Y=b[1]+y*(b[3]-b[1]); c.new_path(); c.arc(X,Y,.8+1.7*r,0,7); c.set_source_rgba(.85,.92,1,.35+.45*abs(math.sin(t*2+r*20))) if r>.35 or b[2]-b[0]>200 else c.set_source_rgba(0,0,0,0); c.fill()
    c.restore(); c.restore()
    c.set_line_join(C.LINE_JOIN_ROUND)
    if hint>0:
        pu=.6+.4*math.sin(t*11)
        for lw,a in ((34,.13),(20,.24),(9,1)): allp(c,Q); c.set_source_rgba(*GOLD,a*hint*(pu if lw>9 else 1)); c.set_line_width(lw if lw>9 else 7); c.stroke()
    else: allp(c,Q); c.set_source_rgba(1,.94,.80,.55); c.set_line_width(2.6); c.stroke()
def dieb(c,x,y,k,t,ri=1,lauf=1,n='?',blick=0,heb=0):
    """der Dieb, ein Waschbaer: Fuesse bei (x,y), Hoehe etwa 400*k; lauf=1 rennt, 0 steht"""
    ph=t*15 if lauf else 0; hop=abs(math.sin(ph))*22*lauf+(5*math.sin(t*4) if not lauf else 0); c.save(); c.translate(x,y); c.scale(k*ri,k); rim=(.05,.07,.15); dk=(.36,.43,.58)
    c.save(); c.scale(1,.16); c.new_path(); c.arc(-20,0,170,0,7); c.restore(); c.set_source_rgba(0,0,.03,.5); c.fill()
    c.translate(0,-hop); c.rotate(.13*lauf)
    for s_ in (0,1): # Beine
        a=math.sin(ph+math.pi*s_)*.85*lauf+(.16*(1 if s_ else -1))*(1-lauf); X=18*(1 if s_ else -1); fx=X+math.sin(a)*92; fy=-96+math.cos(a)*88; c.new_path(); c.move_to(X,-110); c.line_to(fx,fy); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*rim); c.set_line_width(42); c.stroke_preserve(); c.set_source_rgb(*dk); c.set_line_width(34); c.stroke()
        c.new_path(); c.move_to(fx-4,fy+4); c.line_to(fx+28,fy+4); c.set_source_rgb(*rim); c.set_line_width(36); c.stroke_preserve(); c.set_source_rgb(.13,.16,.28); c.set_line_width(28); c.stroke()
    # Ringelschwanz
    fl=12*math.sin(t*(9 if lauf else 2.6)); sw=lambda q:(-50-q*150,-120+q*58-math.sin(q*3.1)*54+fl*q*1.6)
    for lw,cc in ((58,(.05,.07,.15)),(47,(.52,.60,.76))): c.new_path(); c.move_to(*sw(0)); [c.line_to(*sw(q/12)) for q in range(1,13)]; c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*cc); c.set_line_width(lw); c.stroke()
    c.set_line_cap(C.LINE_CAP_BUTT)
    for q in (.28,.58,.88): c.new_path(); c.move_to(*sw(q)); c.line_to(*sw(q+.14)); c.set_source_rgb(.10,.13,.24); c.set_line_width(47); c.stroke()
    c.set_line_cap(C.LINE_CAP_ROUND)
    # Sack
    w=.05*math.sin(ph*1 if lauf else t*3); c.save(); c.translate(-128,-262-heb*26); c.rotate(-.35+w); S=1+heb*.10; c.scale(S,S)
    c.new_path(); c.move_to(18,-86); c.curve_to(-70,-92,-150,-10,-128,70); c.curve_to(-108,140,70,146,98,74); c.curve_to(122,0,70,-72,18,-86); c.close_path(); g=C.RadialGradient(-50,-30,10,-10,20,170); g.add_color_stop_rgb(0,.96,.78,.48); g.add_color_stop_rgb(.6,.76,.54,.28); g.add_color_stop_rgb(1,.44,.28,.13); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.24,.14,.06); c.set_line_width(6); c.stroke()
    for a_ in (-60,-14,34): c.new_path(); c.move_to(18+a_*.2,-76); c.curve_to(a_*.9,-40,a_*1.25,0,a_*1.2,44); c.set_source_rgba(.30,.18,.08,.35); c.set_line_width(4); c.stroke()
    c.new_path(); c.move_to(2,-88); c.line_to(-16,-124); c.line_to(50,-122); c.line_to(36,-86); c.close_path(); c.set_source_rgb(.84,.62,.34); c.fill_preserve(); c.set_source_rgb(.24,.14,.06); c.set_line_width(5); c.stroke(); c.new_path(); c.move_to(-4,-88); c.line_to(42,-86); c.set_source_rgb(*GOLD); c.set_line_width(12); c.stroke()
    c.save(); c.translate(-30,24); c.scale(ri,1); c.rotate(.35*ri); c.new_path(); c.arc(0,0,58,0,7); c.set_source_rgba(.20,.11,.04,.88); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); text(c,str(n),0,30,84,GOLD); c.restore(); c.restore()
    def form(col,lw=6,ed=(.05,.07,.15)): c.set_source_rgb(*col) if isinstance(col,tuple) else c.set_source(col); c.fill_preserve(); c.set_source_rgb(*ed); c.set_line_width(lw); c.stroke()
    def oval(X,Y,rx,ry,rot=0): c.save(); c.translate(X,Y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore()
    fell=C.LinearGradient(-80,-400,90,-90); fell.add_color_stop_rgb(0,.66,.74,.88); fell.add_color_stop_rgb(.5,.42,.50,.66); fell.add_color_stop_rgb(1,.25,.31,.46); hell=(.93,.95,1); dun=(.10,.13,.24)
    # Koerper mit hellem Bauch
    oval(6,-160,80,92); form(fell); oval(22,-146,50,66); c.set_source_rgb(*hell); c.fill()
    # Ohren, Kopf
    for X,r_ in ((-38,-.35),(66,.35)): oval(X,-372,28,36,r_); form(fell); oval(X+2,-368,15,21,r_); c.set_source_rgb(.95,.62,.62); c.fill()
    c.new_path(); c.move_to(14,-384); c.curve_to(92,-384,122,-320,124,-286); c.curve_to(118,-236,60,-214,14,-214); c.curve_to(-32,-214,-88,-236,-96,-286); c.curve_to(-94,-320,-64,-384,14,-384); c.close_path(); form(fell)
    c.save(); c.new_path(); c.move_to(14,-384); c.curve_to(92,-384,122,-320,124,-286); c.curve_to(118,-236,60,-214,14,-214); c.curve_to(-32,-214,-88,-236,-96,-286); c.curve_to(-94,-320,-64,-384,14,-384); c.close_path(); c.clip()
    oval(20,-306,122,40); c.set_source_rgb(*hell); c.fill(); oval(-28,-294,58,31,-.28); c.set_source_rgb(*dun); c.fill(); oval(72,-294,58,31,.28); c.fill(); oval(24,-250,44,34); c.set_source_rgb(*hell); c.fill(); c.new_path(); c.move_to(10,-384); c.line_to(38,-384); c.line_to(27,-286); c.close_path(); c.set_source_rgb(*dun); c.fill(); c.restore()
    zu=1 if ((t+.9)%2.3)>.13 else .12
    for X in (-16,66):
        c.save(); c.translate(X,-298); c.scale(1,zu); c.new_path(); c.arc(0,0,30,0,7); c.set_source_rgba(*GOLD,.25); c.fill(); c.new_path(); c.arc(0,0,20,0,7); c.set_source_rgb(1,.90,.48); c.fill(); c.new_path(); c.arc(4+blick*6,1,9,0,7); c.set_source_rgb(.05,.04,.06); c.fill(); c.new_path(); c.arc(1+blick*6,-4,3.4,0,7); c.set_source_rgb(1,1,1); c.fill(); c.restore()
    oval(28,-266,14,10); c.set_source_rgb(.06,.06,.12); c.fill(); c.new_path(); c.arc(28,-256,22,.25,math.pi-.6); c.set_source_rgb(.06,.06,.12); c.set_line_width(5); c.stroke()
    # Halstuch
    c.new_path(); c.move_to(-58,-226); c.curve_to(-10,-196,50,-196,88,-226); c.curve_to(80,-196,50,-176,18,-146); c.curve_to(-14,-176,-50,-196,-58,-226); c.close_path(); form((.93,.30,.24),5,(.45,.08,.08))
    # Arm zum Sack
    c.new_path(); c.move_to(-46,-190); c.curve_to(-96,-196,-112,-250,-62-heb*6,-338-heb*24); c.set_source_rgb(.05,.07,.15); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(.44,.52,.68); c.set_line_width(29); c.stroke(); oval(-62-heb*6,-342-heb*24,21,19); form(dun,4)
    c.new_path(); c.move_to(70,-186); c.curve_to(112,-176,120,-150,112+20*math.sin(ph),-128); c.set_source_rgb(.05,.07,.15); c.set_line_width(36); c.stroke_preserve(); c.set_source_rgb(.44,.52,.68); c.set_line_width(25); c.stroke(); c.restore()
def blase(c,s,x,y,q):
    """Sprechblase, Spitze nach links unten"""
    c.save(); c.translate(x,y); k=max(.01,back(q)); c.scale(k,k); w=tw(c,s,46)+56; rr(c,0,-96,w,84,32); c.set_source_rgb(1,1,1); c.fill(); c.move_to(20,-30); c.line_to(-26,14); c.line_to(62,-14); c.close_path(); c.fill(); text(c,s,28,-38,46,(.05,.08,.18),align=-1); c.restore()
def run(k,st):
    [_np(d) for d in (82,int(74*1.15),int(44*1.15))]; D=TH[k]; K=Karte(D); N=D['land']; A=[K.ar[n] for n in N]; assert A[0]>A[1]>A[2]; rnd=random.Random(k) if 'random' in globals() else None
    ev=[(0,'whoosh',.9),(HIDE,'pop',.9)]
    for i in range(3):
        a=i*RD
        if i: ev+=[(a,'whoosh',.9),(a+.02,'wrong',.35),(a+HIDE,'pop',.9)]
        ev+=[(a+RD-j,'tick',.9) for j in (3,2,1)]
    for j,l in enumerate(LAND): ev+=[(l-.45,'whoosh',.7),(l,'boom' if j==2 else 'pop',.8),(l,'ding',.8)]+([(l,'impact',.28)] if j<2 else [])
    SAY=['Find the gap!','Too slow!','Never!']
    def cam(t):
        C_=K.cams; key=[(0,0),(RD,1),(2*RD,2)]
        def mix(a,b,q): w=a[2]*(b[2]/a[2])**q; r=(w-a[2])/(b[2]-a[2]) if abs(b[2]-a[2])>1 else q; return (a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r,w)
        if t<E0:
            i=min(2,int(t/RD)); u=t-i*RD; c_=C_[i]; z=1-.05*sm((u-HIDE)/SEEK); cur=(c_[0],c_[1],c_[2]*z)
            if i and u<HIDE: p=C_[i-1]; return mix((p[0],p[1],p[2]*.95),(c_[0],c_[1],c_[2]),sm(u/(HIDE*.9)))
            return cur
        S=[(C_[2][0],C_[2][1],C_[2][2]*.95),C_[0],C_[1],C_[2],C_[3]]; T_=[E0,LAND[0]+.55,LAND[1]+.55,LAND[2]+.75]; cur=S[0]
        for j,a in enumerate(T_): cur=mix(cur,S[j+1],sm((t-a)/.5)) if t>a else cur
        return cur
    def frame(c,t):
        i=min(2,int(t/RD)); u=t-i*RD; fin_=t>=E0; x,y,w=cam(t); f=W/w; B_=K.bg(x,y,w); c.set_source_surface(surf(grade(B_[0])),0,0); c.paint(); rel=relsurf(micro(B_[1],w,(x,y)),1.5)
        weg=[] if t<HIDE*.45 else N[:i+1] if u>=HIDE*.45 or fin_ else N[:i]; weg=weg or N[:1]
        if fin_: weg=[n for j,n in enumerate(N) if t<LAND[j]]
        P={}
        for m,Z in K.L.items():
            Q=[q for q in (pts(z,(x,y),f,CY) for z in Z) if q is not None and len(q)>2]
            if Q: P[m]=Q
        al=[q for m,Q in P.items() for q in Q if max(np.ptp(q[:,0]),np.ptp(q[:,1]))>6]; shadow(al,7,16,12,.65,c)
        for d in (9,6,3): c.save(); c.translate(0,d); allp(c,al); c.set_source_rgb(.30,.20,.10); c.fill(); c.restore()
        c.set_line_join(C.LINE_JOIN_ROUND)
        for m,Q in P.items():
            if m in weg: continue
            code=FN.get(m); c.save(); allp(c,Q); c.clip()
            if m in BASIS: c.set_source_rgb(*BASIS[m]); c.paint()
            if code: cover(c,code,bbox(Q),.93); mult(c,rel,.85); c.set_source_rgba(.02,.04,.12,.10 if not fin_ else .46); c.paint()
            c.restore(); allp(c,Q); c.set_source_rgba(0,0,.05,.35); c.set_line_width(5.5); c.stroke_preserve(); c.set_source_rgba(1,1,1,.75); c.set_line_width(2); c.stroke()
        for j,n in enumerate(N):
            if n in weg and n in P: loch(c,P[n],t,sm((u-(RD-1.5))/.3) if (not fin_ and j==i) else 0)
        if fin_: # gelandete Laender
            for j,n in enumerate(N):
                if t>=LAND[j] and n in P: raised(c,P[n],FN[n],rel,.55+.45*math.exp(-5*(t-LAND[j])),t,BASIS.get(n),1,(t-LAND[j]-.1)/.8)
        # Licht aus: Dunkelheit mit Lichtkegel auf dem Dieb
        if not fin_:
            dk=(1 if (i==0 or u>.10) else u/.10)*(1-sm((u-HIDE+.10)/.16)); 
            if dk>0:
                q=u/HIDE; ri=1 if i%2==0 else -1; X=(W*.40+q*W*.62) if i==0 else (-140+q*(W+280)); X=X if ri>0 else W-X; Y=1190-60*math.sin(math.pi*q)
                g=C.RadialGradient(X,Y-250,90,X,Y-250,520); g.add_color_stop_rgba(0,.02,.03,.10,.20*dk); g.add_color_stop_rgba(.55,.01,.02,.07,.62*dk); g.add_color_stop_rgba(1,.005,.01,.04,.955*dk); c.set_source(g); c.paint(); g=C.RadialGradient(X,Y-250,10,X,Y-250,470); g.add_color_stop_rgba(0,1,.86,.5,.24*dk); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); c.paint()
                for s_ in range(5): c.new_path(); yy=Y-80-s_*75; c.move_to(X-ri*(190+s_*16),yy); c.line_to(X-ri*(330+60*((s_*7)%3)),yy); c.set_source_rgba(.7,.82,1,.35*dk); c.set_line_width(7); c.stroke()
                if u<HIDE-.02: dieb(c,X,Y,1.45,t+.06,ri,1,'?' if i==0 else i)
            if 0<u-HIDE+.05<.22: c.set_source_rgba(1,.96,.85,.5*(1-(u-HIDE+.05)/.22)); c.paint()
        # Rueckgabe: Laender fliegen aus dem Sack
        TX,TY=205,1560
        g=C.LinearGradient(0,1230,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.45,.01,.02,.07,.72); g.add_color_stop_rgba(1,.01,.02,.07,.94); c.set_source(g); c.rectangle(0,1230,W,H-1230); c.fill()
        if fin_:
            p=next((j for j in range(3) if LAND[j]-.45<t<LAND[j]),None); ins=sm((t-E0)/.25); rest=sum(t<l-.45 for l in LAND); dieb(c,TX-(1-ins)*0,TY,.72,t,1,0,rest,1,1 if p is not None else 0)
            if p is not None and N[p] in P:
                q=(t-LAND[p]+.45)/.45; Q=P[N[p]]; b=bbox(Q); mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; e=q*q*(3-2*q); sx,sy=TX-70,TY-190; X=sx+(mx-sx)*e; Y=sy+(my-sy)*e-330*math.sin(math.pi*e); z0=min(.8,120/max(b[2]-b[0],b[3]-b[1])); z=z0+(1-z0)*e+.45*math.sin(math.pi*e); c.save(); c.translate(X,Y); c.rotate((1-e)*-2.6); c.scale(z,z); c.translate(-mx,-my); raised(c,Q,FN[N[p]],None,.9,t,BASIS.get(N[p],(.6,.5,.2)),1); c.restore()
            for j,n in enumerate(N):
                r=t-LAND[j]
                if r<0 or n not in P: continue
                X,Y=W/2+(K.mid[n][0]-x)*f,CY+(K.mid[n][1]-y)*f; b=bbox(P[n])
                if r<1: shock(c,X,Y,r,GOLD,380); sparks(c,X,Y,r,j,60)
                raus=sm((t-LAND[2]-.75)/.5); solo=min(1,max(0,1-(t-LAND[j]-.55)/.12)) if j<2 else 1-raus; dy=min(260,b[3]-Y+85)
                if r>.05 and solo>0: pill(c,SHOW.get(n,n),X,Y+dy,74,flagcode=FN[n],sc=back((r-.05)/.25)*solo)
                if raus>0: ox,oy=D['lab'][j]; (c.new_path(),c.move_to(X,Y),c.line_to(X+ox,Y+oy),c.set_source_rgb(1,1,1),c.set_line_width(5),c.stroke()) if ox or oy else None; pill(c,SHOW.get(n,n),X+ox,Y+oy,44,flagcode=FN[n],sc=back(raus))
        elif u>=HIDE-.02:
            s_=u-HIDE; dieb(c,TX,TY+(1-back(s_/.3))*420,.72,t,1,0,i+1,1 if math.sin(t*1.7)>-.2 else -1); 
            if .35<s_<1.95: blase(c,SAY[i],TX+105,TY-250,min((s_-.35)/.25,(1.95-s_)/.15))
            left=RD-u; ring(c,840,1450,left/SEEK,max(1,int(math.ceil(left-.0001))),r=92)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); end=t>LAND[2]+1.0
        if fin_: ti,su,co=('How many did you find?','0, 1, 2 or all 3? Comment!',GOLD) if end else ('He brings them BACK!','Did you get them all?',GREEN)
        else: ti=D['hook'][i] if u<HIDE+1.5 or i==0 and u<HIDE+.9 else 'Which country is GONE?'; su=f'LEVEL {i+1}: {LV[i]}'; co=LC[i]
        v3.head(c,ti,su,co,end); v3.dots(c,[FN[n] for n in N],sum(t>=l for l in LAND) if fin_ else 0,2 if fin_ else i)
        if end: brand(c,1640)
    m0=v2.music; v2.music=lambda _:m0(D['mus'])   # feste Variante: 8B endet zu frueh (Stille am Schluss)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,LAND[2],'8',k,st and [0,.45,HIDE+.5,3,RD-.5,RD+.3,RD+2,2*RD-.4,2*RD+.35,2*RD+2,E0-.5,LAND[0]-.2,LAND[0]+.3,LAND[1]-.15,LAND[1]+.35,LAND[2]-.2,LAND[2]+.45,DUR-1.2])
if __name__=='__main__':
    import random; s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: run(k,s)
