"""Serienformate im neuen Look. Aufruf: python3 v4.py k1 f1 fit_sa n4 s1 o4 t_picasso w1  (-s = nur Standbilder)
k Hauptstadt, f Flagge (Guessland) | fit_ passt hinein, n Himmelsrichtung, s wahre Groesse (Map Lies) | o aelter, t_ wahr/falsch, w Who am I (History Royale)"""
import sys,random; import cv2; from lib import *; import lib,geo,v2,v3,ml,hr
from v3 import *
OUT='/home/claude/prod/v4'
def ton(T,mk):
    """Musik, deren Akzent spaet genug kommt"""
    M=[(m,v2.music(m)[1]) for m in (mk+'A',mk+'B')]; return mk
def go(k,dur,frame,ev,T,mk,st,times): fin(f'{OUT}/{k}.mp4',dur,frame,ev,T,mk,k,st and times)
def rew(mk):
    def render(path,dur,draw,ev,seed,stills=None):
        T=max(t for t,n,_ in ev if n=='ding'); k=os.path.basename(path)[:-4]; fin(f'{OUT}/{k}.mp4',dur,draw,ev,T,mk,k,stills)
    return render
# ---------- Guessland: Hauptstadt
CAP={'Australia':('Canberra',-35.28,149.13,'Sydney',-33.87,151.21),'Turkey':('Ankara',39.93,32.86,'Istanbul',41.01,28.98),'Kazakhstan':('Astana',51.17,71.43,'Almaty',43.24,76.89),
'Canada':('Ottawa',45.42,-75.70,'Toronto',43.65,-79.38),'Brazil':('Brasília',-15.79,-47.88,'Rio de Janeiro',-22.91,-43.17),'Myanmar':('Naypyidaw',19.76,96.08,'Yangon',16.84,96.17),
'United States of America':('Washington, D.C.',38.91,-77.04,'New York',40.71,-74.01),'Switzerland':('Bern',46.95,7.45,'Zurich',47.38,8.54),'Nigeria':('Abuja',9.07,7.40,'Lagos',6.52,3.38),
'China':('Beijing',39.90,116.40,'Shanghai',31.23,121.47),'Cameroon':('Yaoundé',3.87,11.52,'Douala',4.05,9.70),'Tanzania':('Dodoma',-6.16,35.75,'Dar es Salaam',-6.79,39.21),
'Spain':('Madrid',40.42,-3.70,'Barcelona',41.39,2.17),'New Zealand':('Wellington',-41.29,174.78,'Auckland',-36.85,174.76),"Côte d'Ivoire":('Yamoussoukro',6.83,-5.29,'Abidjan',5.36,-4.01),
'Poland':('Warsaw',52.23,21.01,'Kraków',50.06,19.94),'Vietnam':('Hanoi',21.03,105.85,'Ho Chi Minh City',10.82,106.63),'Belize':('Belmopan',17.25,-88.76,'Belize City',17.50,-88.20),
'Italy':('Rome',41.90,12.50,'Milan',45.46,9.19),'Ecuador':('Quito',-.18,-78.47,'Guayaquil',-2.19,-79.89),'Libya':('Tripoli',32.89,13.19,'Benghazi',32.12,20.07),
'Germany':('Berlin',52.52,13.40,'Munich',48.14,11.58),'United Arab Emirates':('Abu Dhabi',24.45,54.38,'Dubai',25.20,55.27),'Malawi':('Lilongwe',-13.96,33.79,'Blantyre',-15.79,35.01),
'Morocco':('Rabat',34.02,-6.84,'Casablanca',33.57,-7.59),'India':('New Delhi',28.61,77.21,'Mumbai',19.08,72.88),'Pakistan':('Islamabad',33.69,73.05,'Karachi',24.86,67.01),'Bolivia':('Sucre',-19.04,-65.26,'La Paz',-16.50,-68.15),'Sweden':('Stockholm',59.33,18.07,'Gothenburg',57.71,11.97),'Colombia':('Bogotá',4.71,-74.07,'Medellín',6.24,-75.58)}
KQ=dict(k1=['Australia','Turkey','Kazakhstan'],k2=['Canada','Brazil','Myanmar'],k3=['United States of America','Switzerland','Nigeria'],k4=['China','Cameroon','Tanzania'],k5=['Spain','New Zealand',"Côte d'Ivoire"],k6=['Poland','Vietnam','Belize'],k7=['Italy','Ecuador','Libya'],k8=['Germany','United Arab Emirates','Malawi'],k9=['Sweden','Colombia','Bolivia'])
def opts(c,A,B,u,rev,w):
    for q,s in enumerate((A,B)):
        p=back((u-.1-q*.12)/.35); x=W/2+(-1,1)[q]*262; y=1330; z=max(.01,p)*(1.05 if rev>0 and q==w else 1); c.save(); c.translate(x,y); c.scale(z,z)
        col=(1,1,1) if rev<=0 else (GREEN if q==w else (.42,.46,.55)); fg=(.04,.08,.18) if rev<=0 else (WHITE if q==w else (.75,.78,.84))
        for d,a in ((22,.10),(12,.18)): rr(c,-245-d/2,-66-d/2+10,490+d,132+d,44); c.set_source_rgba(0,0,.04,a); c.fill()
        rr(c,-245,-66,490,132,40); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
        c.new_path(); c.arc(-190,0,34,0,7); c.set_source_rgb(*((.04,.08,.18) if rev<=0 else (1,1,1))); c.fill(); text(c,'AB'[q],-190,15,42,GOLD if rev<=0 else col,False)
        z=56
        while tw(c,s,z)>345: z-=2
        text(c,s,33,z*.35,z,fg); c.restore()
def capital(k,st):
    names=KQ[k]; S=[View(n,1.55,1.2,300 if n in('Spain','Ecuador') else 700) for n in names]; codes=[FN[n] for n in names]; rnd=random.Random(k); w_=[rnd.randrange(2) for _ in names]
    if len(set(w_))==1: w_[2]^=1
    ev=[(0,'boom',.5)]
    for i in range(3):
        a=T0[i]+Q_[i]; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8),(a,'boom',.6)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_[i]; s=S[i]; C_=CAP[names[i]]; win=w_[i]; w=s.need*(1.45-.12*min(1,u/Q_[i])); ctr=s.ctr; f=W/w; cy=800
        A,B=s.bg(w,(ctr[0],ctr[1]+0),s.ctr); d=cy-CY; ctr2=(ctr[0],ctr[1]-d/f); A,B=s.bg(w,ctr2,s.ctr); c.set_source_surface(surf(grade(A,.8)),0,0); c.paint(); rel=relsurf(micro(B,w,ctr2),1.5); QQ=[]
        for m,ps in s.L:
            Q=[q for q in (pts(z,ctr,f,cy) for z in ps) if q is not None and len(q)>2]
            if not Q: continue
            if m==s.n: QQ=Q; continue
            allp(c,Q); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,1,1,.55); c.set_line_width(2.2); c.stroke()
        raised(c,QQ,codes[i],rel,.55,t,GOLD,.9,(u-.3)/1.2 if rev<=0 else (rev-.2)/.8)
        P=[geo.laea(np.array([[C_[j+2],C_[j+1]]],'f8'),*s.c0)[0] for j in (0,3)]; P=[(W/2+(p[0]-ctr[0])*f,cy+(p[1]-ctr[1])*f-7) for p in P]; up=0 if P[0][1]<P[1][1] else 1
        for j in (0,1):
            x,y=P[j]; ok=j==0; p=back((u-.35-j*.1)/.35)
            if p<=0: continue
            col=GOLD if rev<=0 else (GREEN if ok else RED); r=17*(1+(.12*math.sin(u*6) if rev<=0 else (.45 if ok else -.1)))
            if rev>0 and ok:
                for q in (0,.5): e=((rev+q)%1.0); c.new_path(); c.arc(x,y,20+80*e,0,7); c.set_source_rgba(1,1,1,.8*(1-e)); c.set_line_width(5); c.stroke()
            c.new_path(); c.arc(x,y,(r+7)*p,0,7); c.set_source_rgb(.02,.05,.13); c.fill(); c.new_path(); c.arc(x,y,(r+3)*p,0,7); c.set_source_rgb(1,1,1); c.fill(); c.new_path(); c.arc(x,y,r*p*.82,0,7); c.set_source_rgb(*col); c.fill()
            nm=C_[0] if ok else C_[3]; size=44; hw=(tw(c,nm,size)+size*1.1)/2; xx=min(max(x,hw+24),W-hw-24); yy=y-72 if j==up else y+76; yy=yy if yy>505 else y+76
            pill(c,nm,xx,yy,size,WHITE if rev<=0 else (GREEN if ok else (.5,.53,.6)),(.04,.08,.18) if rev<=0 else WHITE,sc=p)
        if rev>0: sparks(c,*P[0],rev,i)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); g=C.LinearGradient(0,1150,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.5,.01,.02,.07,.85); g.add_color_stop_rgba(1,.01,.02,.07,.95); c.set_source(g); c.rectangle(0,1150,W,H-1150); c.fill()
        end=i==2 and rev>1.25; nm={'United States of America':'the USA','United Arab Emirates':'the UAE'}.get(names[i],SHOW.get(names[i],names[i])); head(c,'How many did you get?' if end else f'Capital of {nm}?','0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',GOLD if end else LC[i],end); dots(c,codes,i+(rev>0),i)
        opts(c,*((C_[0],C_[3]) if win==0 else (C_[3],C_[0])),u,rev,win)
        if rev<=0: ring(c,W/2,1520,1-u/Q_[i],max(1,min(4,int(math.ceil(Q_[i]-u-.0001)))),r=84)
        if end: v2.brand(c,1560)
        if 0<rev<.16: c.set_source_rgba(1,.97,.85,.45*(1-rev/.16)); c.paint()
    go(k,DUR,frame,ev,T0[2]+Q_[2],'1',st,[2.2,5.2,9,11,16,DUR-.6])
# ---------- Guessland: welche Flagge
FQ=dict(f1=[('Italy','Ireland'),('Indonesia','Poland'),('Romania','Chad')],f2=[('Netherlands','Luxembourg'),('Venezuela','Colombia'),('Slovenia','Slovakia')],f3=[('Australia','New Zealand'),('Norway','Iceland'),('Mali','Guinea')],
 f4=[('Belgium','Germany'),('Senegal','Cameroon'),('Honduras','El Salvador')],f5=[('Turkey','Tunisia'),('Paraguay','Luxembourg'),('Malaysia','Liberia')],f6=[('Japan','Bangladesh'),('Qatar','Bahrain'),('Costa Rica','Thailand')],
 f7=[('China','Vietnam'),('Argentina','Honduras'),('Nicaragua','El Salvador')],f8=[('Ivory Coast','Ireland'),('Cuba','Puerto Rico'),('Latvia','Austria')])
_fa={}
def fcode(n): return {'Ivory Coast':'ci','Puerto Rico':'pr'}.get(n) or FN[n]
def waving(n,wd,t,amp=16):
    if (n,wd) not in _fa: _fa[(n,wd)]=np.array(Image.open(io.BytesIO(cairosvg.svg2png(url=f'node_modules/flag-icons/flags/4x3/{fcode(n)}.svg',output_width=wd))).convert('RGB'))[...,::-1].astype('f4')
    a=_fa[(n,wd)]; h,w=a.shape[:2]; m=40; X,Y=np.meshgrid(np.arange(w+2*m,dtype='f4')-m,np.arange(h+2*m,dtype='f4')-m); ph=X/w*7.5-t*4.2; e=.35+.65*np.clip(X/w,0,1); mx=X+4*np.cos(ph); my=Y-amp*e*np.sin(ph); r=cv2.remap(a,mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sh=1+.22*e*np.cos(ph+.6); r=np.clip(r*sh[...,None],0,255); d=np.minimum(np.minimum(mx+.5,w-.5-mx),np.minimum(my+.5,h-.5-my)); al=np.clip(d+.5,0,1); b=np.dstack([r*al[...,None],al*255]).astype('u1'); b=np.ascontiguousarray(b); return C.ImageSurface(C.FORMAT_ARGB32,b.shape[1],b.shape[0],data=bytearray(b.tobytes()),stride=b.shape[1]*4)
def flagquiz(k,st):
    Q=FQ[k]; T,_=tex(); rnd=random.Random(k); w_=[rnd.randrange(2) for _ in Q]
    if len(set(w_))==1: w_[2]^=1
    x0=rnd.randrange(0,8000); bgi=cv2.GaussianBlur(cv2.resize(T[1300:3700,x0:x0+1500],(1200,1920)),(0,0),9)
    ev=[(0,'boom',.5)]
    for i in range(3):
        a=T0[i]+Q_[i]; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8),(a,'boom',.6)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_[i]; a,b=Q[i]; win=w_[i]; o=int(60+50*math.sin(t*.4)); c.set_source_surface(surf(np.ascontiguousarray(grade(bgi[:H,o:o+W],.72))),0,0); c.paint()
        e=ease((rev-.35)/.5) if rev>.35 else 0; p=back(u/.45); z=max(.01,p)*(1-.30*e); y=800-125*e; s=waving(a,780,t); hw,hh=s.get_width()/2,s.get_height()/2
        for d,al in ((60,.10),(36,.16),(16,.22)): rr(c,W/2-(hw-40)*z-d/2,y-(hh-40)*z-d/2+26,(2*hw-80)*z+d,(2*hh-80)*z+d,30); c.set_source_rgba(0,0,.04,al); c.fill()
        sprite(c,s,W/2,y,z)
        if e>0:
            c.save(); c.translate(0,(1-e)*60); s2=waving(b,330,t+1,8); sprite(c,s2,W/2-215,1085,e); soft(c,'This one is',W/2+190,1066,42,(.85,.9,1),False); soft(c,b,W/2+190,1130,60,WHITE,maxw=460); c.restore(); soft(c,a,W/2,920+0,58,GOLD) if False else None
        if rev>0: sparks(c,W/2,y,rev,i)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); end=i==2 and rev>1.45
        head(c,'How many did you get?' if end else 'Whose flag is this?','0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',GOLD if end else LC[i],end); dots(c,[fcode(q[0]) for q in Q],i+(rev>0),i); opts(c,*((a,b) if win==0 else (b,a)),u,rev,win)
        if rev<=0: ring(c,W/2,1520,1-u/Q_[i],max(1,min(4,int(math.ceil(Q_[i]-u-.0001)))),r=84)
        if end: v2.brand(c,1560)
        if 0<rev<.16: c.set_source_rgba(1,.97,.85,.45*(1-rev/.16)); c.paint()
    go(k,DUR,frame,ev,T0[2]+Q_[2],'8',st,[2.2,5.6,9,11,16,DUR-.6])
# ---------- Map Lies: passt hinein
E1=['France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Greece','Portugal','Austria','Ireland']; KL=['Croatia','Czechia','Switzerland','Netherlands','Belgium','Denmark']
FIT=dict(sa=('Saudi Arabia','Saudi Arabia','sa',E1),ir=('Iran','Iran','ir',E1+KL),ly=('Libya','Libya','ly',E1+KL),mn=('Mongolia','Mongolia','mn',E1+KL),pe=('Peru','Peru','pe',E1+KL),za=('South Africa','South Africa','za',E1[2:]+KL),ng=('Nigeria','Nigeria','ng',E1[2:]+KL),tr=('Turkey','Turkey','tr',E1[4:]+KL),et=('Ethiopia','Ethiopia','et',E1[2:]+KL),co=('Colombia','Colombia','co',E1[2:]+KL),aq=('Antarctica','Antarctica','aq',['Iran','Egypt','Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Romania','Greece','Portugal','Austria','Ireland','Croatia']))
def teil(nm,g):
    """Land als dickes 3D-Puzzleteil: Seitenkante, Flagge, heller Rand; dazu weicher Schatten und Maske fuer den Glanz"""
    P=[np.array(p.exterior.coords) for p in geo.polys(g)]; a,b,c_,d=g.bounds; mw,mh=int(c_-a)+80,int(d-b)+90; P=[z-[a-40,b-35] for z in P]
    big=max(P,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); bb=(big[:,0].min(),big[:,1].min(),big[:,0].max(),big[:,1].max())
    def neu(): s=C.ImageSurface(C.FORMAT_ARGB32,mw,mh); return s,C.Context(s)
    def flagge(cc,dy,dunkel):
        cc.save(); cc.translate(0,dy); allp(cc,P); cc.clip(); v2.fillflag(cc,ml.CC[nm],bb)
        if dunkel: cc.set_source_rgba(.02,.03,.12,dunkel); cc.paint()
        else:
            gr=C.LinearGradient(*bb); gr.add_color_stop_rgba(0,1,1,1,.38); gr.add_color_stop_rgba(.45,1,1,1,0); gr.add_color_stop_rgba(1,0,0,.08,.34); cc.set_source(gr); cc.paint()
        cc.restore()
    s,cc=neu(); cc.set_line_join(C.LINE_JOIN_ROUND)
    cc.save(); cc.translate(0,17); allp(cc,P); cc.set_source_rgb(.03,.05,.14); cc.set_line_width(6); cc.stroke(); cc.restore()
    for dy in range(16,0,-2): flagge(cc,dy,.62-.014*(16-dy))
    flagge(cc,0,0); allp(cc,P); cc.set_source_rgb(1,1,1); cc.set_line_width(4); cc.stroke(); s.flush()
    sh,cs=neu(); allp(cs,P); cs.set_source_rgba(0,0,.04,1); cs.fill(); sh.flush()
    al=np.frombuffer(bytes(sh.get_data()),np.uint8).reshape(mh,-1,4)[...,3]; al=(cv2.GaussianBlur(al,(0,0),9)*.72).astype(np.uint8)
    rgba=np.zeros((mh,mw,4),np.uint8); rgba[...,3]=al[:,:mw]; sh=pil2surf(Image.fromarray(rgba,'RGBA'))
    gl,cg=neu(); allp(cg,P); cg.set_source_rgb(1,1,1); cg.fill(); gl.flush()
    return nm,s,a-40+mw/2,b-35+mh/2,sh,gl
def fit(k,st):
    key,name,code,lst=FIT[k]; ml.V[k]=(key,name,code,lst,1); name,code,q,pl,_=ml.build(k); n=len(pl); print(k,n,[p[0] for p in pl],flush=True); assert n>=3
    g0,c0=geo.shape(ml.G[key],400); x0,y0,x1,y1=g0.bounds; S=min(1010/(x1-x0),930/(y1-y0)); ox=W/2-(x0+x1)/2*S; oy=900-(y0+y1)/2*S; ctr=((W/2-ox)/S,(H/2-oy)/S); A,B=raster(c0,ctr,W/S,W,H); w=W/S
    base=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(base); c.set_source_surface(surf(grade(cv2.GaussianBlur(A,(0,0),2.5),.42)),0,0); c.paint(); QQ=[np.array(p.exterior.coords) for p in geo.polys(q)]; shadow(QQ,0,0,34,.9,c,(1,.8,.3)); c.save(); allp(c,QQ); c.clip(); c.set_source_surface(surf(np.clip(A.astype('f4')*1.02,0,255).astype('u1')),0,0); c.paint(); c.set_source_rgba(.03,.10,.2,.28); c.paint(); c.restore(); allp(c,QQ); c.set_source_rgb(*GOLD); c.set_line_width(5); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    items=[teil(nm,g) for nm,g in pl] # 3D-Puzzleteile (1.1.2027)
    voll=[sum(g.area for _,g in pl[:j])/q.area for j in range(n+1)] # Fuellstand (28.12.2026)
    T_=.25; step=min(1.3,12.5/n); Te=T_+n*step+.4; dur=Te+3.4; ev=[(0,'whoosh',.7)]+[(T_+i*step+.22,'pop',.8) for i in range(n)]+[(Te,'boom',.7),(Te+.05,'ding',.8)] # erstes Land faellt sofort
    def frame(c,t):
        cnt=0; cur=None; c.save()
        zm=1+.06*ease(t/dur*1.2); c.translate(W/2,900); c.scale(zm,zm); c.translate(-W/2,-900) # langsame Kamerafahrt
        j_=int((t-T_)/step) if t>T_ else -1; q_=(t-T_-j_*step-.24)/.3 if j_>=0 else 9
        if 0<q_<1 and j_<n: c.translate(5*math.sin(q_*22)*(1-q_),7*math.sin(q_*17)*(1-q_)) # Aufprall wackelt
        c.set_source_surface(base,0,0); c.paint()
        for i,it in enumerate(items):
            nm,s,x,y,sh,gl=it; p=(t-T_-i*step)/.42
            if p<=0: break
            z_=(t-T_-i*step-.24)/.5
            if 0<z_<1: # Druckwelle und Staub unter dem gelandeten Land
                R_=max(s.get_width(),s.get_height())*(.35+.55*ease(z_)); c.new_path(); c.arc(x,y,R_,0,7); c.set_source_rgba(1,.86,.45,.85*(1-z_)); c.set_line_width(16*(1-z_)+2); c.stroke()
            cur=i; cnt+=p>.6; e=back(p); h=1-ease(p); al=min(1,p*3); sc=1+h*.6
            sprite(c,sh,x+10+h*150,y+16+h*60,1+h*.35,al*(1-.6*h)) # Schatten wandert beim Landen unter das Teil
            yy=y-h*520; sprite(c,s,x,yy,sc,al)
            g_=(t-T_-i*step-.45)/.7
            if t>Te: g_=(t-Te-.15-i*.12)/.8
            if 0<g_<1: # Glanzstreifen ueber das Teil
                w_,h_=gl.get_width(),gl.get_height(); gx=x-w_+2*w_*g_; G_=C.LinearGradient(gx-70,yy-40,gx+70,yy+40); G_.add_color_stop_rgba(0,1,1,1,0); G_.add_color_stop_rgba(.5,1,1,1,.8); G_.add_color_stop_rgba(1,1,1,1,0); c.set_source(G_); c.mask_surface(gl,x-w_/2,yy-h_/2)
        c.restore()
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); short=name
        if t<T_+step*1.8: ttl,sub,sc=f'Inside {short}?','How many countries fit? GUESS!',GOLD
        elif t<Te: ttl,sub,sc=f'Inside {short}?','True size, no stretching',GOLD
        else: ttl,sub,sc=f'{n} countries fit inside!','And there is still space left',GREEN
        head(c,ttl,sub,sc,False)
        if t<T_+.3: pill(c,f'{short} at true size',W/2,1470,50,flagcode=code,sc=back((t+.25)/.4))
        else:
            if t<Te:
                f_=voll[max(0,cnt-1)]+(voll[cnt]-voll[max(0,cnt-1)])*ease((t-T_-max(0,cnt-1)*step-.25)/.4) if cnt else 0
                rr(c,190,1575,700,34,17); c.set_source_rgba(.02,.05,.13,.85); c.fill_preserve(); c.set_source_rgba(1,1,1,.6); c.set_line_width(3); c.stroke(); rr(c,194,1579,max(26,692*f_),26,13); c.set_source_rgb(*GOLD); c.fill(); soft(c,f'{round(f_*100)}% full',W/2,1660,40,WHITE,False)
            soft(c,str(cnt),W/2-(150 if cnt<10 else 215) if t<Te else W/2,1535,170 if t<Te else 200*(1+.05*math.sin(t*6)),GOLD)
            if t<Te and cur is not None: pill(c,'+ '+items[cur][0],W/2-75+(tw(c,'+ '+items[cur][0],52)+52*2.45)/2,1480,52,flagcode=ml.CC[items[cur][0]])
        if t>Te: sparks(c,W/2,900,t-Te,3,60)
        if t>Te+.9: endcard(c,'ml',t-Te-.9,1690) if False else mark(c,'ml',1620)
    go('fit_'+k,dur,frame,ev,Te,'4',st,[.45,T_+step*3.3,Te-.1,dur-.8])
def mark(c,ch,y):
    b=BR[ch]; gap=12; wa=tw(c,b['a'],46); wb=tw(c,b['b'],46); x=W/2-(wa+wb+gap)/2; text(c,b['a'],x,y,46,align=-1,outline=7); text(c,b['b'],x+wa+gap,y,46,b['c'],align=-1,outline=7)
# ---------- Map Lies: Himmelsrichtung
CT=dict(nice=('Nice','fr',43.70,7.27),boston=('Boston','us',42.36,-71.06),vienna=('Vienna','at',48.21,16.37),quebec=('Quebec City','ca',46.81,-71.21),istanbul=('Istanbul','tr',41.01,28.98),ny=('New York','us',40.71,-74.01),seoul=('Seoul','kr',37.57,126.98),vegas=('Las Vegas','us',36.17,-115.14),athens=('Athens','gr',37.98,23.73),dc=('Washington, D.C.','us',38.91,-77.04),marrakesh=('Marrakesh','ma',31.63,-7.99),dallas=('Dallas','us',32.78,-96.80),
 stockholm=('Stockholm','se',59.33,18.07),anchorage=('Anchorage','us',61.22,-149.90),oslo=('Oslo','no',59.91,10.75),juneau=('Juneau','us',58.30,-134.42),reyk=('Reykjavik','is',64.15,-21.94),fair=('Fairbanks','us',64.84,-147.72),cape=('Cape Town','za',-33.92,18.42),ba=('Buenos Aires','ar',-34.60,-58.38),sydney=('Sydney','au',-33.87,151.21),santiago=('Santiago','cl',-33.45,-70.67),melb=('Melbourne','au',-37.81,144.96),auck=('Auckland','nz',-36.85,174.76),
 rio=('Rio de Janeiro','br',-22.91,-43.17),joburg=('Johannesburg','za',-26.20,28.05),perth=('Perth','au',-31.95,115.86),durban=('Durban','za',-29.86,31.02),lima=('Lima','pe',-12.05,-77.04),darwin=('Darwin','au',-12.46,130.84),quito=('Quito','ec',-.18,-78.47),sing=('Singapore','sg',1.35,103.82),bangkok=('Bangkok','th',13.76,100.50),dakar=('Dakar','sn',14.72,-17.47),hono=('Honolulu','us',21.31,-157.86),mexico=('Mexico City','mx',19.43,-99.13),
 edin=('Edinburgh','gb',55.95,-3.19),bristol=('Bristol','gb',51.45,-2.59),miami=('Miami','us',25.76,-80.19),atl=('Atlanta','us',33.75,-84.39),detroit=('Detroit','us',42.33,-83.05),berlin=('Berlin','de',52.52,13.40),naples=('Naples','it',40.85,14.27),vanc=('Vancouver','ca',49.28,-123.12),sf=('San Francisco','us',37.77,-122.42),halifax=('Halifax','ca',44.65,-63.58),caracas=('Caracas','ve',10.48,-66.90),tampa=('Tampa','us',27.95,-82.46),panama=('Panama City','pa',8.98,-79.52),munich=('Munich','de',48.14,11.58),budapest=('Budapest','hu',47.50,19.04),helsinki=('Helsinki','fi',60.17,24.94),tunis=('Tunis','tn',36.81,10.18),rome=('Rome','it',41.90,12.50))
NQ=dict(n4=('north',[('boston','nice'),('vienna','quebec'),('ny','istanbul')]),n5=('north',[('seoul','vegas'),('athens','dc'),('marrakesh','dallas')]),n6=('north',[('stockholm','anchorage'),('oslo','juneau'),('reyk','fair')]),n7=('south',[('cape','ba'),('sydney','santiago'),('auck','melb')]),n8=('south',[('rio','joburg'),('perth','durban'),('lima','darwin')]),n9=('north',[('quito','sing'),('dakar','bangkok'),('mexico','hono')]),
 e1=('west',[('santiago','ny'),('edin','bristol'),('lima','miami')]),e2=('west',[('atl','detroit'),('oslo','munich'),('naples','berlin')]),e3=('west',[('sf','vanc'),('halifax','caracas'),('panama','tampa')]),e4=('west',[('budapest','stockholm'),('rome','tunis'),('helsinki','athens')]))
def richtung(k,st):
    mode,Q=NQ[k]; T,_=tex(); R=[]; hh=960; oy=430
    for a,b in Q:
        A,B=CT[a],CT[b]; la,lb=A[3],B[3]
        if lb-la>180: lb-=360
        if la-lb>180: lb+=360
        mid=(la+lb)/2; lat=(A[2]+B[2])/2; F=1.35; span=max(22,abs(la-lb)*1.42,abs(A[2]-B[2])*F*1080/hh*1.75); S=W/span; hl=hh/2/(S*F); lat=max(-84+hl,min(84-hl,lat)) if hl<84 else 0
        X,Y=np.meshgrid(mid+(np.arange(W)-W/2)/S,lat-(np.arange(H)-(oy+hh/2))/(S*F)); im=cv2.remap(T,(((X+180)%360)*30-.5).astype('f4'),((90-np.clip(Y,-89.9,89.9))*30-.5).astype('f4'),cv2.INTER_CUBIC); im=np.clip(im.astype('f4')*.92,0,255).astype('u1'); s=surf(im); c=C.Context(s); P=lambda x,y:(W/2+(x-mid)*S,oy+hh/2-(y-lat)*S*F)
        for n,rs in world().items():
            for r in rs:
                ux=np.degrees(np.unwrap(np.radians(r[:,0])))
                if n=='Antarctica' or np.ptp(ux)>200: continue
                for sh in (0,360,-360):
                    if ux.max()+sh<mid-span/2 or ux.min()+sh>mid+span/2: continue
                    x=W/2+(ux+sh-mid)*S; y=oy+hh/2-(r[:,1]-lat)*S*F; m=max(1,int(len(x)/max(40,np.ptp(x)+np.ptp(y)))); path(c,np.stack([x[::m],y[::m]],1))
        c.set_source_rgba(1,1,1,.55); c.set_line_width(2); c.stroke(); v=(A[3],B[3]) if mode=='west' else (A[2],B[2])
        if mode=='west': win=0 if la<lb else 1
        else: win=int((v[1]>v[0])==(mode=='north'))
        R.append((s,P(la,A[2]),P(lb,B[2]),A,B,win))
    TQ,TA=4.4,2.2; dur=3*(TQ+TA)+.9; ev=[(0,'boom',.6)]
    for i in range(3):
        t=i*(TQ+TA); ev+=[(t,'whoosh',.7)]+[(t+TQ-j,'tick',1) for j in (3,2,1)]+[(t+TQ,'ding',.9),(t+TQ,'boom',.5)]
    def frame(c,t):
        i=min(2,int(t/(TQ+TA))); u=t-i*(TQ+TA); rev=u-TQ; s,pa,pb,A,B,w=R[i]; c.set_source_surface(s,0,0); c.paint(); win=(A,B)[w]
        if rev>0:
            p=ease(rev/.8); x,y=(pa,pb)[w]; 
            for lw,al,cl in ((26,.25,GOLD),(9,1,GOLD)):
                c.set_line_width(lw); c.set_source_rgba(*cl,al); c.new_path()
                if mode=='west': c.move_to(x,y); c.line_to(x,y+(1330-y)*p if (pa,pb)[1-w][1]>y else y-(y-430)*p)
                else: c.move_to(x,y); c.line_to(x+((0 if x>W/2 else W)-x)*p,y)
                c.stroke()
        up=0 if pa[1]<pb[1] else 1
        for q,(pt,ct) in enumerate(((pa,A),(pb,B))):
            pp=back((u-.1-q*.12)/.35); r=21*pp*(1+(.12*math.sin(u*6) if rev<=0 else .3*(q==w))); col=GOLD if rev<=0 else (GREEN if q==w else RED); c.new_path(); c.arc(*pt,r+11,0,7); c.set_source_rgb(.02,.05,.13); c.fill(); c.new_path(); c.arc(*pt,r+6,0,7); c.set_source_rgb(1,1,1); c.fill(); c.new_path(); c.arc(*pt,max(1,r),0,7); c.set_source_rgb(*col); c.fill()
            size=46; hw=(tw(c,ct[0],size)+size*2.45)/2; xx=min(max(pt[0],hw+20),W-hw-20); yy=pt[1]-86 if q==up else pt[1]+88; pill(c,ct[0],xx,yy,size,WHITE if rev<=0 else (GREEN if q==w else (.5,.53,.6)),(.04,.08,.18) if rev<=0 else WHITE,flagcode=ct[1],sc=max(.01,pp))
            if rev>.3:
                v=ct[3] if mode=='west' else ct[2]; h=('E' if v>=0 else 'W') if mode=='west' else ('N' if v>=0 else 'S'); soft(c,f'{abs(v):.1f}° {h}',xx,yy+(-62 if q==up else 82),48,GOLD if q==w else WHITE,False)
        if rev>0: sparks(c,*(pa,pb)[w],rev,i,36)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); g=C.LinearGradient(0,1300,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.5,.01,.02,.07,.85); g.add_color_stop_rgba(1,.01,.02,.07,.95); c.set_source(g); c.rectangle(0,1300,W,H-1300); c.fill()
        end=i==2 and rev>1.3; head(c,'How many did you get?' if end else f'Farther {mode.upper()}?','0, 1, 2 or all 3? Comment!' if end else ((f'ROUND {i+1} of 3' if i<2 else 'ROUND 3: THE TRAP') if rev<=0 else f'{win[0]}!'),GOLD if rev<=0 or end else GREEN,end)
        if rev<=0: ring(c,W/2,1500,1-u/TQ,max(1,min(4,int(math.ceil(TQ-u-.0001)))),r=92)
        elif end: mark(c,'ml',1560)
    go(k,dur,frame,ev,2*(TQ+TA)+TQ,'6',st,[2,TQ+1,TQ+TA+2,2*TQ+TA+1,2*(TQ+TA)+2,2*(TQ+TA)+TQ+1])
# ---------- Map Lies: wahre Groesse, Land wandert auf der Mercator-Karte
AFR=['Algeria','Angola','Benin','Botswana','Burkina Faso','Burundi','Cameroon','Central African Rep.','Chad','Congo','Dem. Rep. Congo',"Côte d'Ivoire",'Djibouti','Egypt','Eq. Guinea','Eritrea','Ethiopia','Gabon','Gambia','Ghana','Guinea','Guinea-Bissau','Kenya','Lesotho','Liberia','Libya','Madagascar','Malawi','Mali','Mauritania','Morocco','Mozambique','Namibia','Niger','Nigeria','Rwanda','Senegal','Sierra Leone','Somalia','Somaliland','South Africa','S. Sudan','Sudan','Tanzania','Togo','Tunisia','Uganda','W. Sahara','Zambia','Zimbabwe','eSwatini']
SQ=dict(s1=('Alaska','Brazil'),s2=('Russia','Africa'),s3=('Greenland','Argentina'),s4=('Iceland','Madagascar'),s5=('Germany','Botswana'),s6=('United Kingdom','Nigeria'),s7=('Finland','Zambia'),s8=('Norway','Kenya'),s9=('Canada','Africa'),s10=('Sweden','Ethiopia'),s11=('United Kingdom','Madagascar'))
def rings(n):
    w=ml.G
    if n=='Alaska': return [r for r in w['United States of America'] if r[:,1].mean()>51 and r[:,0].mean()<-129]
    if n=='Svalbard': return [r for r in w['Norway'] if r[:,1].mean()>75 and r[:,0].mean()>5]
    if n=='Africa': return [r for a in AFR if a in w for r in w[a]]
    return w[n]
def merc(la): return np.degrees(np.log(np.tan(np.pi/4+np.radians(np.clip(la,-84.9,84.9))/2)))
def unproj(z,c):
    X,Y=z[:,0],-z[:,1]; rho=np.hypot(X,Y)+1e-9; cc=2*np.arcsin(np.clip(rho/2/6371,0,1)); f0=math.radians(c[1]); la=np.arcsin(np.clip(np.cos(cc)*math.sin(f0)+Y*np.sin(cc)*math.cos(f0)/rho,-1,1)); lo=np.arctan2(X*np.sin(cc),rho*math.cos(f0)*np.cos(cc)-Y*math.sin(f0)*np.sin(cc)); return c[0]+np.degrees(lo),np.degrees(la)
def slide(k,st):
    a,b=SQ[k]; T,_=tex(); ga,ca=geo.shape(rings(a),400 if a in('Norway','Sweden','Finland') else 1500); gb,cb=geo.shape(rings(b),1500 if b!="Africa" else 99999); PA=[np.array(p.exterior.coords) for p in geo.polys(ga) if p.area>ga.area*.0004]; PB=[np.array(p.exterior.coords) for p in geo.polys(gb) if p.area>gb.area*.002]; ra=gb.area/ga.area; print(k,a,round(ga.area/1e3),b,round(gb.area/1e3),round(ra,2),flush=True); fa={'Alaska':'us','Svalbard':'no'}.get(a) or FN.get(a); fb=FN.get(b)
    def m(P,c):
        o=[]
        for z in P: lo,la=unproj(z,c); o.append(np.stack([lo,-merc(la)],1))
        return o
    d=ca[0]-cb[0]; ca0=(ca[0]-360 if d>180 else ca[0]+360 if d<-180 else ca[0],ca[1]); qa=np.concatenate(m(PA,ca0)); qb=np.concatenate(m(PB,cb)); al=np.concatenate([qa,qb]); lo,hi=al.min(0),al.max(0); lo[1]=max(lo[1],-merc(np.array(82.))); w=max((hi[0]-lo[0])*1.10,(hi[1]-lo[1])*W/820*1.04); S=W/w; cx,cym=(lo+hi)/2; cy=965; TX=lambda z:np.stack([W/2+(z[:,0]-cx)*S,cy+(z[:,1]-cym)*S],1)
    X=cx+(np.arange(2*W)/2-W/2)/S; Y=-(cym+(np.arange(2*H)/2-cy)/S); la=np.degrees(2*np.arctan(np.exp(np.radians(Y)))-np.pi/2); im=cv2.remap(T,np.tile((((X+180)%360)*30-.5).astype('f4'),(2*H,1)),np.tile(((90-la)*30-.5).astype('f4')[:,None],(1,2*W)),cv2.INTER_CUBIC); s0=surf(np.clip(im.astype('f4')*.78,0,255).astype('u1')); c=C.Context(s0); c.scale(2,2)
    for n,rs in world().items():
        if n=='Antarctica': continue
        for r in rs:
            ux=np.degrees(np.unwrap(np.radians(r[:,0])))
            if np.ptp(ux)>200: continue
            for sh in (0,360,-360):
                if ux.max()+sh<X[0] or ux.min()+sh>X[-1]: continue
                z=TX(np.stack([ux+sh,-merc(r[:,1])],1)); q=max(1,int(len(z)/max(30,np.ptp(z[:,0])+np.ptp(z[:,1])))); path(c,z[::q])
    c.set_source_rgba(1,1,1,.38); c.set_line_width(1.8); c.stroke(); QB0=[TX(z) for z in m(PB,cb)]; zz=np.concatenate(QB0); fx,fy=(zz.min(0)+zz.max(0))/2; ZM=max(1,min(5.0,900/max(np.ptp(zz[:,0]),1),720/max(np.ptp(zz[:,1]),1)))
    TQ,TS=4.2,2.6; TR=TQ+TS; dur=TR+3.4; ev=[(0,'boom',.6)]+[(TQ-j,'tick',1) for j in (3,2,1)]+[(TQ,'whoosh',.9),(TQ+1.2,'whoosh',.6),(TR,'boom',.7),(TR+.05,'ding',.9)]; big=b if ra>1 else a; rr_=max(ra,1/ra)
    def lab(c,s,code,Q,dy,p=1):
        z=np.concatenate(Q); x=(z[:,0].min()+z[:,0].max())/2; y=(z[:,1].min()-62 if dy<0 else z[:,1].max()+62); hw=(tw(c,s,46)+46*2.45)/2; pill(c,s,min(max(x,hw+16),W-hw-16),min(max(y,480),1370),46,flagcode=code,sc=p)
    def frame(c,t):
        p=max(0,min(1,(t-TQ)/TS)); e=p*p*(3-2*p); ctr=(ca0[0]+(cb[0]-ca0[0])*e,ca0[1]+(cb[1]-ca0[1])*e); q_=max(0,min(1,(t-TQ-TS*.45)/(TS*.6))); q_=q_*q_*(3-2*q_); Z_=ZM**q_; ex=fx+(W/2-fx)*q_; ey=fy+(900-fy)*q_; ex=min(max(ex,W-(W-fx)*Z_),fx*Z_); ey=min(max(ey,H-(H-fy)*Z_),fy*Z_); V=lambda z:(z-[fx,fy])*Z_+[ex,ey]
        c.save(); c.set_source_rgb(.02,.06,.14); c.paint(); c.translate(ex-fx*Z_,ey-fy*Z_); c.scale(Z_/2,Z_/2); c.set_source_surface(s0,0,0); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint(); c.restore(); QB=[V(z) for z in QB0]; QA=[V(TX(z)) for z in m(PA,ctr)]; lift=.35+.65*math.sin(math.pi*p)
        raised(c,QB,fb,None,.35,t,(.20,.62,.42) if not fb else (.5,.5,.5),1); raised(c,QA,fa,None,lift,t,GOLD,.96,(t-.3)/1.2 if t<TQ else (t-TR)/.8)
        if t<TQ: lab(c,b,fb,QB,1,max(.01,back((t-.3)/.4))); lab(c,a,fa,QA,-1,max(.01,back((t-.15)/.4)))
        elif t<TR and a: lab(c,a,fa,QA,-1)
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); g=C.LinearGradient(0,1300,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.5,.01,.02,.07,.85); g.add_color_stop_rgba(1,.01,.02,.07,.95); c.set_source(g); c.rectangle(0,1300,W,H-1300); c.fill()
        if t<TQ: head(c,'Which is BIGGER?',f'{a} or {b}? GUESS!',GOLD,False); ring(c,W/2,1500,1-t/TQ,max(1,min(4,int(math.ceil(TQ-t-.0001)))),r=92)
        elif t<TR: head(c,'Watch the TRUE size',f'Moving {a}...',GOLD,False)
        else:
            head(c,f'{big} is bigger!','Your map was lying',GREEN,False); q=back((t-TR-.15)/.35); pill(c,f'{rr_:.1f}x the size' if rr_>=1.25 else f'{round((rr_-1)*100)}% bigger',W/2,1440,84,bg=GOLD,sc=max(.01,q)); f_=lambda v:f'{v/1e6:.1f}M km²' if v>=1e6 else f'{round(v/1e3):.0f}k km²'; soft(c,f'{a} {f_(ga.area)}  ·  {b} {f_(gb.area)}',W/2,1570,40,WHITE,False,maxw=W-80); sparks(c,W/2,1440,t-TR,2,50)
            if t>TR+1.2: mark(c,'ml',1650)
    go(k,dur,frame,ev,TR,'7',st,[1.5,TQ+1.3,TR+.7,dur-.6])
# ---------- History Royale
def hbg(j,dark=.95):
    a=cv2.imread(f'/home/claude/prod/bild/{j%4}.jpg'); h,w=a.shape[:2]; s=max(W/w,H/h); a=cv2.resize(a,None,fx=s*1.02,fy=s*1.02,interpolation=cv2.INTER_CUBIC); x=(a.shape[1]-W)//2; a=a[:H,x:x+W]; return surf(np.ascontiguousarray(np.clip(a.astype('f4')*VIG*dark,0,255).astype('u1')))
_D=[(random.Random(i).uniform(0,W),random.Random(i+99).uniform(0,H),random.Random(i+7).uniform(1.5,4.5),random.Random(i+3).uniform(14,46)) for i in range(70)]
def dust(c,t):
    for i,(x,y,r,v) in enumerate(_D): c.new_path(); c.arc((x+18*math.sin(t*.7+i))%W,(y-v*t)%H,r,0,7); c.set_source_rgba(1,.82,.4,.25+.25*math.sin(t*2+i)); c.fill()
# ---------- History Royale: lebendige Buehne (24.12.2026): Lichtstrahlen, Samtvorhaenge, Kerzenleuchter, Parkettboden
def _vorhang(wd=190):
    """Samt mit Falten, Goldkante, unten zur Raffung eingezogen"""
    y=np.arange(H,dtype='f4')[:,None]; x=np.arange(wd,dtype='f4')[None,:]
    raff=np.exp(-((y-1180)/300.)**2); edge=(wd-18)*(1-.55*raff-.10*np.clip((y-1180)/600,0,1))+9*np.sin(y/150.)
    u=np.clip(x/np.maximum(edge,1),0,1); f=.5+.5*np.sin(u*3.6*2*math.pi+.9*np.sin(y/260.)); sh=(.26+.74*f**1.6)*(1.05-.45*np.clip(y/H,0,1))
    rgb=np.stack([150*sh,16*sh+4,26*sh+6],2)+np.stack([70*f**6,18*f**6,14*f**6],2)*(1-.6*np.clip(y/H,0,1))[...,None]
    gold=np.clip(1-np.abs(x-(edge-7))/8,0,1)[...,None]; rgb=rgb*(1-gold)+np.array([255,196,72],'f4')*gold*(.75+.25*np.sin(y/23.))[...,None]
    a=np.clip(edge-x+1,0,1); out=np.dstack([np.clip(rgb,0,255),a*255]).astype('u1'); return pil2surf(Image.fromarray(out))
_V=None
def _leuchter(c,x,y,t,ph):
    fl=1+.10*math.sin(t*11+ph)+.06*math.sin(t*23+ph*2)
    c.save(); c.set_operator(C.OPERATOR_ADD); g=C.RadialGradient(x,y-150,10,x,y-150,330*fl); g.add_color_stop_rgba(0,1,.62,.18,.42); g.add_color_stop_rgba(.35,1,.45,.10,.14); g.add_color_stop_rgba(1,1,.3,0,0); c.set_source(g); c.arc(x,y-150,330*fl,0,7); c.fill(); c.restore()
    gold=C.LinearGradient(x-60,0,x+60,0); gold.add_color_stop_rgb(0,.45,.28,.06); gold.add_color_stop_rgb(.45,1,.83,.38); gold.add_color_stop_rgb(1,.38,.22,.05)
    c.set_source(gold); c.rectangle(x-9,y,18,230); c.fill(); c.set_line_width(12); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(x-62,y-4); c.curve_to(x-58,y+66,x+58,y+66,x+62,y-4); c.stroke()
    for dx,dy in ((-62,-4),(0,-34),(62,-4)):
        c.set_source(gold); c.save(); c.translate(x+dx,y+dy); c.scale(1,.35); c.new_path(); c.arc(0,0,24,0,7); c.restore(); c.fill()
        c.set_source_rgb(.96,.90,.76); c.rectangle(x+dx-9,y+dy-66,18,66); c.fill()
        h=(46+9*math.sin(t*13+ph+dx))*fl; sx=4*math.sin(t*7+ph+dx*.1); by=y+dy-68
        for k,col in ((1,(1,.45,.06)),(.62,(1,.80,.22)),(.32,(1,.98,.82))):
            c.new_path(); c.move_to(x+dx+sx,by-h*k); c.curve_to(x+dx+17*k,by-h*k*.35,x+dx+14*k,by+4,x+dx,by+4); c.curve_to(x+dx-14*k,by+4,x+dx-17*k,by-h*k*.35,x+dx+sx,by-h*k); c.set_source_rgb(*col); c.fill()
def buehne(c,t,bg):
    """alles hinter den Karten; bg = gemalter Hintergrund, faehrt langsam"""
    global _V
    if _V is None: _V=_vorhang()
    z=1.04+.035*math.sin(t*.33-1.2); c.save(); c.translate(W/2,H*.45); c.scale(z,z); c.translate(-W/2+14*math.sin(t*.21),-H*.45); c.set_source_surface(bg,0,0); c.paint(); c.restore()
    c.save(); c.set_operator(C.OPERATOR_ADD)
    for i in range(7):
        a=math.pi/2+(i-3)*.27+.07*math.sin(t*.5+i*1.7); wd=.055+.02*math.sin(t*.9+i*2.3); al=.15+.07*math.sin(t*1.3+i)
        g=C.RadialGradient(W/2,-260,120,W/2,-260,1900); g.add_color_stop_rgba(0,1,.78,.36,al); g.add_color_stop_rgba(1,1,.70,.25,0); c.set_source(g); c.move_to(W/2,-260); c.arc(W/2,-260,2100,a-wd,a+wd); c.close_path(); c.fill()
    c.restore()
    hz=1560; g=C.LinearGradient(0,hz-60,0,H); g.add_color_stop_rgba(0,.10,.045,.02,0); g.add_color_stop_rgba(.2,.17,.08,.035,.95); g.add_color_stop_rgba(1,.34,.18,.07,1); c.set_source(g); c.rectangle(0,hz-60,W,H-hz+60); c.fill()
    c.set_line_width(3); c.set_source_rgba(1,.76,.32,.30)
    for i in range(-9,10): c.move_to(W/2+i*62,hz); c.line_to(W/2+i*250,H)
    c.stroke()
    for k in range(6): yy=hz+360*((k+1)/6.)**1.7; c.move_to(0,yy); c.line_to(W,yy)
    c.stroke()
    op=ease(t/.55); off=(1-op)*120
    for side in (0,1):
        c.save()
        if side: c.translate(W,0); c.scale(-1,1)
        c.translate(off,0); c.scale(1+(1-op)*.6,1); c.set_source_surface(_V,-6,0); c.paint(); c.restore()
    _leuchter(c,118,1640,t,0); _leuchter(c,W-118,1640,t,2.6)
def glanz(c,x,y,w,h,r,t,ph=0):
    """Lichtstreif, der ueber eine Karte laeuft"""
    u=((t+ph)%2.6)/.8
    if u>=1: return
    X=x-200+(w+400)*u; c.save(); rr(c,x,y,w,h,r); c.clip(); g=C.LinearGradient(X-110,0,X+110,0); g.add_color_stop_rgba(0,1,1,1,0); g.add_color_stop_rgba(.5,1,1,1,.55); g.add_color_stop_rgba(1,1,1,1,0); c.set_source(g)
    c.move_to(X-110,y); c.line_to(X+60,y); c.line_to(X+110,y+h); c.line_to(X-60,y+h); c.close_path(); c.fill(); c.restore()
OQ=dict(o4=[(('Basketball','1891','🏀',1891),('Volleyball','1895','🏐',1895)),(('Light bulb','Edison, 1879','💡',1879),('Telephone','1876','☎️',1876)),(('First cell phone call','1973','📱',1973),("Rubik's Cube",'1974','🧩',1974))],
 o5=[(('Titanic sinks','1912','🚢',1912),('First airplane','1903','✈️',1903)),(('Big Ben','1859','🕰️',1859),('Eiffel Tower','1889','🗼',1889)),(('Can opener','1855','🔧',1855),('Canned food','1810','🥫',1810))],
 o6=[(('YouTube','2005','▶️',2005),('iPhone','2007','📱',2007)),(('Wikipedia','2001','📚',2001),('Google','1998','🔎',1998)),(('Network email','1971','📧',1971),('Moon landing','1969','🌕',1969))],
 o7=[(('Colosseum','80 AD','🏛️',80),('Mona Lisa','about 1503','🎨',1503)),(('Taj Mahal','begun about 1632','🕌',1632),("St. Basil's, Moscow",'1561','⛪',1561)),(('Notre-Dame','begun 1163','⛪',1163),('Angkor Wat','early 1100s','🛕',1115))],
 o8=[(('Lego','company, 1932','🧱',1932),('Barbie','1959','👱‍♀️' if False else '👗',1959)),(('Scrabble','named 1948','🔤',1948),('Monopoly','1935','🎩',1935)),(("Rubik's Cube",'1974','🧩',1974),('Pong','1972','🕹️',1972))],
 o9=[(('Hot-air balloon','1783','🎈',1783),('Bicycle','1817','🚲',1817)),(('Airplane','1903','✈️',1903),('Benz car','1886','🚗',1886)),(('Steam train','1804','🚂',1804),('Submarine','1620','⚓',1620))],
 o10=[(('Dynamite','1867','🧨',1867),('Penicillin','1928','💊',1928)),(('Telephone','1876','☎️',1876),('Photography','about 1826','📷',1826)),(('Stethoscope','1816','🩺',1816),('First vaccine','1796','💉',1796))],
 o11=[(('Modern Olympics','1896','🏅',1896),('Football World Cup','1930','⚽',1930)),(('Super Bowl','1967','🏈',1967),('Tour de France','1903','🚴',1903)),(('Wimbledon','1877','🎾',1877),('FA Cup','1871','🏆',1871))],
 o12=[(('Empire State','1931','🏙️',1931),('Golden Gate','1937','🌉',1937)),(('Mount Rushmore','done in 1941','🗿',1941),('Hollywood Sign','1923','🎬',1923)),(('White House','in use from 1800','🏠',1800),('Louvre museum','1793','🖼️',1793))])
def older(k,st):
    Q=OQ[k]; bg=hbg(int(k[1:])); TQ,TA=4.2,2.2; dur=3*(TQ+TA)+.9; ev=[(0,'boom',.6)]
    for i in range(3):
        t=i*(TQ+TA); ev+=[(t,'whoosh',.7)]+[(t+TQ-j,'tick',1) for j in (3,2,1)]+[(t+TQ,'ding',.9),(t+TQ,'boom',.5)]
    def frame(c,t):
        i=min(2,int(t/(TQ+TA))); u=t-i*(TQ+TA); rev=u-TQ; a=Q[i]; w=0 if a[0][3]<a[1][3] else 1; buehne(c,t,bg); dust(c,t); c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); end=i==2 and rev>1.3
        head(c,'How many did you get?' if end else 'Which is OLDER?','0, 1, 2 or all 3? Comment!' if end else (f'ROUND {i+1} of 3' if i<2 else 'ROUND 3: THE TRAP') if rev<=0 else a[w][0]+'!',GOLD if rev<=0 or end else GREEN,end)
        for q in (0,1):
            y=655 if q==0 else 1175; p=back((u-q*.12)/.4); z=(1.03 if q==w else .93) if rev>0 else 1; c.save(); c.translate(W/2+(1-p)*(-900 if q==0 else 900),y); c.scale(z,z)
            for d,al in ((50,.10),(28,.16),(12,.22)): rr(c,-470-d/2,-205-d/2+18,940+d,410+d,60); c.set_source_rgba(0,0,0,al); c.fill()
            rr(c,-470,-205,940,410,48); g=C.LinearGradient(0,-205,0,205); cs=((.99,.95,.85),(.90,.80,.62)) if rev<=0 else (((.33,.86,.53),(.14,.58,.33)) if q==w else ((.47,.43,.40),(.30,.27,.26))); g.add_color_stop_rgb(0,*cs[0]); g.add_color_stop_rgb(1,*cs[1]); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(8); c.stroke(); rr(c,-452,-187,904,374,36); c.set_source_rgba(1,1,1,.35); c.set_line_width(2); c.stroke()
            if rev<=0 or q==w: glanz(c,-470,-205,940,410,48,t,-q*.5)
            e=emoji(a[q][2],260); c.save(); c.translate(-292,8); c.scale(1,.25); c.restore(); sprite(c,e,-292,-2,1+.03*math.sin(t*5+q)); fg=(.16,.09,.04) if rev<=0 else WHITE; words=a[q][0]; text(c,words,150,24 if rev<=0 else -20,80,fg,maxw=560)
            if rev>0: text(c,a[q][1],150,72,62,GOLD if q!=w else WHITE,False,maxw=560)
            c.restore()
        if rev>0: sparks(c,W/2,655 if w==0 else 1175,rev,i)
        if rev<=0: ring(c,W/2,915,1-u/TQ,max(1,min(4,int(math.ceil(TQ-u-.0001)))),r=92)
        if end: mark(c,'hr',1545)
    go(k,dur,frame,ev,2*(TQ+TA)+TQ,'8',st,[2,TQ+1,2*TQ+TA+1,2*(TQ+TA)+2,2*(TQ+TA)+TQ+1,dur-.4])
hr.V.update(
 orville=(['Orville Wright lived to','see a plane fly faster','than sound'],True,[(1903,'1903','The Wrights fly first','✈️'),(1947,'1947','Sound barrier is broken','💥'),(1948,'1948','Orville Wright dies','🕯️')],[(0,1,'Only 44 years later',GREEN)],'He lived to see it!','From 12 seconds to supersonic'),
 picasso=(['Picasso was alive','when humans walked','on the Moon'],True,[(1881,'1881','Picasso is born','🎨'),(1969,'1969','First Moon landing','🌕'),(1973,'1973','Picasso dies','🕯️')],[(0,2,'His lifetime',GREEN)],'He lived to see it!','Picasso was 87 years old'),
 ottoman=(['The Ottoman Empire','was still there when','the Titanic sank'],True,[(1299,'About 1299','Ottoman state begins','🌙'),(1912,'1912','The Titanic sinks','🚢'),(1922,'1922','The sultanate ends','👑')],[(1,2,'10 more years',GREEN)],'It outlived the Titanic!','By a whole decade'),
 napfoto=(['There is a real','photograph of','Napoleon Bonaparte'],False,[(1769,'1769','Napoleon is born','👶'),(1821,'1821','Napoleon dies','🕯️'),(1826,'About 1826','Oldest surviving photo','📷')],[(1,2,'About 5 years too late',RED)],'No photo of him exists!','Only paintings and sketches'),
 mozart=(['Mozart was alive when','the USA declared','independence'],True,[(1756,'1756','Mozart is born','🎼'),(1776,'1776','USA declares independence','📜'),(1791,'1791','Mozart dies','🕯️')],[(0,2,'His lifetime',GREEN)],'Mozart was 20 years old!','And already famous'),
 olymp=(['The Olympic Games','are older than','the city of Rome'],True,[(-776,'776 BC','First recorded Olympics','🏅'),(-753,'753 BC','Legendary founding of Rome','🐺'),(-509,'509 BC','Roman Republic begins','🏛️')],[(0,1,'23 years earlier',GREEN)],'The Olympics came first!','By the traditional dates'),
 bread=(['The Empire State','Building is older than','sliced bread'],False,[(1903,'1903','First airplane flight','✈️'),(1928,'1928','First sliced bread sold','🍞'),(1931,'1931','Empire State Building opens','🏙️')],[(1,2,'3 years apart',RED)],'Sliced bread was first!','But only by 3 years'),
 caesar=(['Julius Caesar was','the first Roman','emperor'],False,[(-49,'49 BC','Caesar becomes dictator','⚔️'),(-44,'44 BC','Caesar is assassinated','🗡️'),(-27,'27 BC','Augustus, first emperor','👑')],[(1,2,'17 years later',RED)],'He was never emperor!','Augustus was the first'),
 pocah=(['Pocahontas and','Shakespeare lived','at the same time'],True,[(1564,'1564','Shakespeare is born','🎭'),(1596,'About 1596','Pocahontas is born','🪶'),(1616,'1616','Shakespeare dies','🕯️')],[(1,2,'About 20 years together',GREEN)],'They shared the same era!','She reached England weeks after he died'))
def tf(k,st):
    b=hbg(sum(map(ord,k)),.85); hr.BG=lambda c,t:(buehne(c,t,b),dust(c,t)); hr.GLANZ=glanz; hr.render=rew('1'); o=hr.header; hr.make(k,st); hr.header=o
# ---------- History Royale "Who am I" (26.12.2026): gemaltes Portraet im Goldrahmen, wird mit jedem Hinweis klarer
BILD={'Ludwig van Beethoven':'beethoven','Genghis Khan':'genghis','Cleopatra':'cleopatra','Julius Caesar':'caesar','Christopher Columbus':'columbus'}
_PB={}
def _portraet(n):
    """3 Rate-Stufen (grosse Mosaiksteine, dunkel, warm) und das volle Bild"""
    if n not in _PB:
        a=cv2.imread(f'/home/claude/prod/bild/hr_{n}.png'); h,w=a.shape[:2]; m=int(w*.035); a=cv2.resize(a[m:h-m,m:w-m],(480,480),interpolation=cv2.INTER_LANCZOS4)
        st=[]
        for tiles,hell in ((6,.46),(10,.62),(16,.80)):
            k=cv2.resize(cv2.resize(a,(tiles,tiles),interpolation=cv2.INTER_AREA),(480,480),interpolation=cv2.INTER_NEAREST).astype('f4')
            g=k@np.array([.11,.59,.30],'f4'); k=(g[...,None]*np.array([.42,.74,1.12],'f4')*.55+k*.45)*hell
            fx=np.minimum((np.arange(480)*tiles/480.)%1,1); kante=np.where(fx<tiles/480*2.5,.55,1.0).astype('f4'); k=k*kante[None,:,None]*kante[:,None,None]
            st.append(surf(np.ascontiguousarray(np.clip(k,0,255).astype('u1'))))
        st.append(surf(np.ascontiguousarray(a))); _PB[n]=st
    return _PB[n]
def _strahlen(c,x,y,r,t,al):
    c.save(); c.translate(x,y); c.rotate(t*.22); c.set_operator(C.OPERATOR_ADD)
    for i in range(18):
        a=i*math.pi/9; g=C.RadialGradient(0,0,r*.8,0,0,r*2.2); g.add_color_stop_rgba(0,1,.80,.35,al); g.add_color_stop_rgba(1,1,.65,.2,0); c.set_source(g); c.move_to(0,0); c.arc(0,0,r*2.2,a-.07,a+.07); c.close_path(); c.fill()
    c.restore()
def _rahmen(c,x,y,r,t):
    g=C.LinearGradient(x-r,y-r,x+r,y+r)
    for o,col in ((0,(.55,.34,.07)),(.22,(1,.90,.52)),(.45,(.78,.52,.12)),(.68,(1,.95,.68)),(1,(.45,.27,.05))): g.add_color_stop_rgb(o,*col)
    c.new_path(); c.arc(x,y,r+17,0,2*math.pi); c.set_source(g); c.set_line_width(34); c.stroke()
    for rr_,al in ((r,.8),(r+34,.8)): c.new_path(); c.arc(x,y,rr_,0,2*math.pi); c.set_source_rgba(.22,.12,.02,al); c.set_line_width(5); c.stroke()
    for i in range(40):
        a=i*math.pi/20; X=x+math.cos(a)*(r+17); Y=y+math.sin(a)*(r+17); c.new_path(); c.arc(X,Y,7,0,7); c.set_source_rgb(.50,.31,.06); c.fill(); c.new_path(); c.arc(X-2,Y-2,4,0,7); c.set_source_rgb(1,.95,.70); c.fill()
    a=t*1.9; c.new_path(); c.arc(x,y,r+17,a,a+.55); c.set_source_rgba(1,1,1,.55); c.set_line_width(16); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def medaillon(c,t,rev,S_,nm,x,y,r):
    st=_portraet(BILD[nm]); u=max(0,t-.15); i=min(2,int(u/S_)); q=u-i*S_
    _strahlen(c,x,y,r,t,.10 if rev<=0 else .10+.30*ease(rev/.3))
    for d,al in ((80,.10),(52,.16),(30,.24)): c.new_path(); c.arc(x,y+20,r+34+d/2,0,7); c.set_source_rgba(0,0,0,al); c.fill()
    punch=1 if rev<=0 else 1+.09*math.sin(math.pi*min(1,rev/.35))
    c.save(); c.translate(x,y); c.scale(punch,punch); c.translate(-x,-y)
    def bild(s,al=1,z=1.0):
        c.save(); c.new_path(); c.arc(x,y,r,0,7); c.clip(); k=2*r/480*z; c.translate(x,y); c.scale(k,k); c.set_source_surface(s,-240,-240); c.paint_with_alpha(al); c.restore()
    if rev<=0:
        bild(st[i])
        if i and q<.45:  # alte Stufe zerfaellt von oben nach unten
            c.save(); c.rectangle(x-r,y-r+2*r*ease(q/.45),2*r,2*r); c.clip(); bild(st[i-1]); c.restore()
            yy=y-r+2*r*ease(q/.45); c.save(); c.new_path(); c.arc(x,y,r,0,7); c.clip(); g=C.LinearGradient(0,yy-40,0,yy+12); g.add_color_stop_rgba(0,1,.8,.3,0); g.add_color_stop_rgba(.8,1,.92,.6,.9); g.add_color_stop_rgba(1,1,.8,.3,0); c.set_source(g); c.rectangle(x-r,yy-40,2*r,52); c.fill(); c.restore()
        soft(c,'?',x,y+62,(230,180,130)[i]*(1+.07*math.sin(t*6)),GOLD)
    else:
        bild(st[3],z=1.02+.05*min(1,rev/3.6))
        if rev<.4: c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(1,.96,.85,1-rev/.4); c.fill()
    glanz(c,x-r,y-r,2*r,2*r,r,t,.9)
    _rahmen(c,x,y,r,t)
    c.restore()
    if 0<rev<.7: c.new_path(); c.arc(x,y,r+34+420*ease(rev/.7),0,7); c.set_source_rgba(1,.88,.5,1-rev/.7); c.set_line_width(16*(1-rev/.7)+2); c.stroke()
WQ=dict(w1=('Cleopatra','👑',['My family was Greek, not Egyptian','I spoke many languages','I was the last active ruler','of my dynasty in Egypt']),w2=('Julius Caesar','🏛️',['Pirates once kidnapped me','A month is named after me','I was killed on the Ides of March']),w3=('Isaac Newton','🍎',['I ran the Royal Mint','A plague sent me home from Cambridge','An apple made me famous']),w4=('Marie Curie','🧪',['I won Nobel Prizes in 2 sciences','My notebooks are still radioactive','I helped discover radium']),
 w5=('Christopher Columbus','⛵',['I crossed the Atlantic 4 times','I never set foot in today’s mainland USA','My first trip was in 1492']),w6=('Ludwig van Beethoven','🎹',['I reportedly counted 60 beans per coffee','I kept composing while going deaf','I wrote the Ninth Symphony']),w7=('Genghis Khan','🏹',['My birth name was Temüjin','Nobody has ever found my tomb','I founded the Mongol Empire']),w8=('Alexander the Great','⚔️',['Aristotle was my teacher','I reportedly named a city after my horse','I conquered Persia and died at 32']))
WQ['w1']=('Cleopatra','👑',['My family was Greek, not Egyptian','I spoke many languages','I was Egypt’s last active pharaoh'])
def band(c,nm,t):
    """rotes Samtband mit Goldkante fuer den Namen"""
    w=min(900,tw(c,nm,88)+110); h=124
    for side in (-1,1):
        X=side*(w/2-20); c.move_to(X,-h/2+26); c.line_to(X+side*78,-h/2+26); c.line_to(X+side*48,26); c.line_to(X+side*78,h/2+26); c.line_to(X,h/2+26); c.close_path(); c.set_source_rgb(.38,.04,.07); c.fill()
    rr(c,-w/2,-h/2+10,w,h,22); c.set_source_rgba(0,0,0,.4); c.fill()
    rr(c,-w/2,-h/2,w,h,22); g=C.LinearGradient(0,-h/2,0,h/2); g.add_color_stop_rgb(0,.80,.13,.16); g.add_color_stop_rgb(1,.48,.05,.08); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke(); glanz(c,-w/2,-h/2,w,h,22,t,.5)
    soft(c,nm,0,31,88,WHITE,maxw=w-70)
def who(k,st):
    nm,ic,cl=WQ[k]; bg=hbg(int(k[1:])+1,.9); S_=2.6; TQ=3*S_+3.2; dur=TQ+3.6; ev=[(0,'boom',.6)]+[(.15+i*S_,'whoosh',.8) for i in range(3)]+[(TQ-j,'tick',1) for j in (3,2,1)]+[(TQ,'ding',.9),(TQ,'boom',.7)]
    def frame(c,t):
        rev=t-TQ; buehne(c,t,bg); dust(c,t); c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); x,y=W/2,640; r=205*(1+.015*math.sin(t*4)); end=rev>1.5
        head(c,'WHO AM I?' if rev<=0 else 'Did you get it?',f'Clue {min(3,1+int(max(0,t-.15)/S_))} of 3' if rev<=0 else 'At which clue? 1, 2 or 3? Comment!',GOLD,False)
        if nm in BILD: medaillon(c,t,rev,S_,nm,x,665,226); sparks(c,x,665,rev,3,90)
        else:
            for d,al in ((70,.10),(40,.16),(18,.22)): c.new_path(); c.arc(x,y+16,r+d/2,0,7); c.set_source_rgba(0,0,0,al); c.fill()
            c.new_path(); c.arc(x,y,r,0,7); g=C.RadialGradient(x,y-60,20,x,y,r); g.add_color_stop_rgb(0,.30,.20,.10) if rev<=0 else g.add_color_stop_rgb(0,.98,.85,.5); g.add_color_stop_rgb(1,.07,.04,.03) if rev<=0 else g.add_color_stop_rgb(1,.72,.45,.12); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(14); c.stroke(); c.new_path(); c.arc(x,y,r+18,0,7); c.set_source_rgba(1,.85,.5,.45); c.set_line_width(4); c.stroke()
            if rev<=0:
                c.save(); c.new_path(); c.arc(x,y,r-7,0,7); c.clip(); c.set_source_rgb(.015,.01,.01); c.new_path(); c.arc(x,y-25,72,0,7); c.fill(); c.save(); c.translate(x,y+190); c.scale(1,.95); c.new_path(); c.arc(0,0,140,0,7); c.fill(); c.restore(); c.restore(); soft(c,'?',x,y+45,150*(1+.08*math.sin(t*6)),GOLD)
            else: sprite(c,emoji(ic,250),x,y,back(rev/.4)); sparks(c,x,y,rev,3,70)
        for i,s in enumerate(cl):
            p=back((t-.15-i*S_)/.4)
            if t<.15+i*S_: continue
            yy=1010+i*150 if rev<=0 else 1140+i*126; c.save(); c.translate(W/2+(1-p)*900,yy); zz=1 if rev<=0 else .86; c.scale(zz,zz); rr(c,-480,-62,960,124,34); c.set_source_rgba(0,0,0,.35); c.fill(); rr(c,-480,-68,960,124,34); g=C.LinearGradient(0,-68,0,56); g.add_color_stop_rgb(0,.99,.95,.85); g.add_color_stop_rgb(1,.90,.80,.62); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke(); glanz(c,-480,-68,960,124,34,t,-i*.4); c.new_path(); c.arc(-412,-6,38,0,7); c.set_source_rgb(.16,.09,.04); c.fill(); text(c,str(i+1),-412,11,48,GOLD); text(c,s,45,10,46,(.16,.09,.04),False,maxw=810); c.restore()
        if rev<=0 and t>3*S_: ring(c,W/2,1520,(TQ-t)/3.2,max(1,min(3,int(math.ceil(TQ-t-.0001)))),r=84)
        if rev>0: q=back(rev/.35); c.save(); c.translate(W/2,995); c.scale(max(.01,q),max(.01,q)); band(c,nm,t); c.restore()
        if end: mark(c,'hr',1545)
    go(k,dur,frame,ev,TQ,'6',st,[1,S_+1,3*S_+1.2,TQ+.8,dur-.5])
# ---------- neue Laendersaetze fuer v3
v3.Z.update(z10=['Italy','Ukraine','Cambodia'],z11=['Cuba','Ethiopia','Bulgaria'],z12=['Portugal','Iraq','Namibia'],z13=['Australia','Venezuela','Tanzania'],z14=['Norway','Algeria','Honduras'],z15=['Brazil','Finland','Zimbabwe'],z16=['South Africa','Myanmar','Belarus'],z17=['United Kingdom','Madagascar','Guatemala'],z18=['Japan','New Zealand','Senegal'])
v3.MI.update(m9=['France','Thailand','Malawi'],m10=['Norway','Bolivia','Burundi'],m11=['Turkey','Ecuador','Moldova'],m12=['Portugal','Cambodia','Guinea'],m13=['Greece','Paraguay','Tajikistan'],m14=['Ukraine','Venezuela','Togo'],m15=['Argentina','Switzerland','Eritrea'],m16=['Brazil','Romania','Lesotho'])
v3.BI.update(g7=[('Portugal','Guatemala'),('Romania','Burkina Faso'),('Turkey','Nigeria')],g8=[('Ireland','Iceland'),('Finland','Paraguay'),('Iran','Sudan')],g9=[('Greece','Tunisia'),('Germany','Cameroon'),('Mongolia','Algeria')],g10=[('Austria','Ireland'),('Sweden','Botswana'),('Dem. Rep. Congo','Kazakhstan')],g11=[('Hungary','Iceland'),('United Kingdom','Guyana'),('Ethiopia','Peru')],g12=[('Denmark','Sri Lanka'),('Ukraine','Thailand'),('Mexico','Iran')],g13=[('Bulgaria','Nepal'),('Japan','Botswana'),('Egypt','Angola')],g14=[('Czechia','Georgia'),('Italy','Iraq'),('Greenland','Argentina')],g15=[('Switzerland','Togo'),('Germany','Somalia'),('Spain','Afghanistan')],g16=[('Austria','Senegal'),('United Kingdom',"Côte d'Ivoire"),('France','Turkmenistan')])
# 2.1.2027 (Lauf "Einfach gegen aufwendig"): Nachschub fuer die zwei staerksten Formate; Hook bei m ab Folge 17 als Ereignis (PLAN.md, 29.12.)
v3.MI.update(m17=['United Kingdom','Tanzania','Uruguay'],m18=['Finland','Angola','Guatemala'])
v3.Z.update(z19=['Iceland','Kazakhstan','Ghana'])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for a in [x for x in sys.argv[1:] if x!='-s']:
        if a in KQ: capital(a,s)
        elif a in FQ: flagquiz(a,s)
        elif a.startswith('fit_'): fit(a[4:],s)
        elif a in NQ: richtung(a,s)
        elif a in SQ: slide(a,s)
        elif a in OQ: older(a,s)
        elif a.startswith('t_'): tf(a[2:],s)
        elif a in WQ: who(a,s)
        else:
            ss=s and [2.2,5.2,9.6,16.9]
            if a[0]=='z': mapquiz(a,v3.Z[a],'zoom','Name it before it zooms out!',OUT,ss)
            elif a[0]=='m': mapquiz(a,v3.MI[a],'miss','One country VANISHED' if int(a[1:])>=17 else 'Which country is MISSING?',OUT,ss)
            else: bigger(a,v3.BI[a],OUT,ss)
