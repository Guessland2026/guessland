"""Tests 22.12.: h = 'drei groesste Laender weg' (Guessland), l = Linksverkehr-Karte (Map Lies). python3 v5.py h1 l1 [-s]"""
import sys; from lib import *; import geo,v2
from v2 import FN,fflag,fillflag,path,fin,ring,brand,shade
from shapely.geometry import Polygon
OUT='/home/claude/prod/v5'; G=geo.load('50m'); SEA=(.035,.075,.15)
def bgr(c):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.02,.05,.12); g.add_color_stop_rgb(.45,.06,.14,.27); g.add_color_stop_rgb(1,.02,.04,.10); c.set_source(g); c.paint()
def allp(c,Q):
    c.new_path()
    for z in Q: path(c,z)
def bbox(Q):
    m=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); return (m[:,0].min(),m[:,1].min(),m[:,0].max(),m[:,1].max())
def head(c,title,sub,col):
    text(c,title,W/2,235,84,WHITE,maxw=W-80,outline=10); w=tw(c,sub,42,False)+64; rr(c,W/2-w/2,276,w,72,36); c.set_source_rgba(.02,.05,.13,.85); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(3); c.stroke(); text(c,sub,W/2,327,42,col,False)
# ---------- drei groesste weg
AF="Algeria|Angola|Benin|Botswana|Burkina Faso|Burundi|Cameroon|Central African Rep.|Chad|Congo|Dem. Rep. Congo|Djibouti|Egypt|Eq. Guinea|Eritrea|eSwatini|Ethiopia|Gabon|Gambia|Ghana|Guinea|Guinea-Bissau|Côte d'Ivoire|Kenya|Lesotho|Liberia|Libya|Madagascar|Malawi|Mali|Mauritania|Morocco|W. Sahara|Mozambique|Namibia|Niger|Nigeria|Rwanda|Senegal|Sierra Leone|Somalia|Somaliland|South Africa|S. Sudan|Sudan|Tanzania|Togo|Tunisia|Uganda|Zambia|Zimbabwe".split('|')
SA="Argentina|Bolivia|Brazil|Chile|Colombia|Ecuador|Guyana|Paraguay|Peru|Suriname|Uruguay|Venezuela|France".split('|')
NA="Canada|United States of America|Mexico|Greenland|Guatemala|Belize|Honduras|El Salvador|Nicaragua|Costa Rica|Panama|Cuba|Haiti|Dominican Rep.|Jamaica|Bahamas|Puerto Rico".split('|')
LVS=[('AFRICA',AF,['Algeria','Dem. Rep. Congo','Sudan'],(18,3),lambda x,y:-30<x<60 and -40<y<40),
     ('SOUTH AMERICA',SA,['Brazil','Argentina','Peru'],(-60,-22),lambda x,y:-85<x<-33 and -57<y<14),
     ('NORTH AMERICA',NA,['Canada','United States of America','Mexico'],(-95,48),lambda x,y:-175<x<-10 and y>6 and not(x<-150 and y<30))]
SHOW={'United States of America':'USA','Dem. Rep. Congo':'DR Congo'}
def holes(k,st):
    S=[]
    for title,lst,rem,c0,flt in LVS:
        P={}
        for n in lst:
            ps=[geo.laea(q,*c0) for q in G.get(n,[]) if len(q)>3 and flt(q[:,0].mean(),q[:,1].mean())]
            if ps: P[n]=ps
        assert all(r in P for r in rem),(title,[r for r in rem if r not in P])
        a=np.concatenate([z for v in P.values() for z in v]); x0,y0=a.min(0); x1,y1=a.max(0); s=min(1000/(x1-x0),800/(y1-y0))
        S.append((title,{n:[np.stack([W/2+(z[:,0]-(x0+x1)/2)*s,875+(z[:,1]-(y0+y1)/2)*s],1) for z in v] for n,v in P.items()},rem))
    T0=[0,6.3,12.6]; Q_=4.2; DUR=19.6
    ev=[(0,'boom',.6)]
    for i in range(3):
        a=T0[i]+Q_; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8)]+[(a+.1+q*.2,'pop',.8) for q in range(3)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_; title,P,rem=S[i]; bgr(c)
        c.save(); z=.97+.03*ease(u/.5); c.translate(W/2,875); c.scale(z,z); c.translate(-W/2,-875); c.set_line_join(C.LINE_JOIN_ROUND)
        for n,Q in P.items():
            if n in rem: continue
            allp(c,Q); c.set_source_rgb(.80,.72,.55); c.fill_preserve(); c.set_source_rgb(.25,.20,.14); c.set_line_width(2.2); c.stroke()
        for q,n in enumerate(rem):
            Q=P[n]; allp(c,Q); c.set_source_rgba(0,0,.03,.92); c.fill_preserve(); c.set_source_rgba(*GOLD,.75+.25*math.sin(u*6)); c.set_line_width(5); c.set_dash([16,11],-u*30); c.stroke(); c.set_dash([])
        for q,n in enumerate(rem):
            p=(rev-.1-q*.2)/.4
            if p<=0: continue
            Q=P[n]; bb=bbox(Q); c.save(); c.translate(0,-(1-ease(p))*420)
            allp(c,Q); c.save(); c.clip(); fillflag(c,FN[n],bb,min(1,p*2)); c.restore(); allp(c,Q); c.set_source_rgb(1,1,1); c.set_line_width(4); c.stroke(); c.restore()
        for q,n in enumerate(rem):
            p=(rev-.45-q*.2)/.3
            if p<=0: continue
            m=max(P[n],key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); r=Polygon(m).buffer(0).representative_point(); pill(c,SHOW.get(n,n),min(max(r.x,190),W-190),r.y,38,sc=back(p))
        c.restore(); shade(c); end=i==2 and rev>1.5
        head(c,'How many did you get?' if end else (title+'!' if rev>0 else '3 biggest countries GONE'),'0, 1, 2 or all 3? Comment!' if end else (f'LEVEL {i+1}: '+['EASY','MEDIUM','HARD'][i] if rev<=0 else 'These 3 were missing'),GOLD if end else [GREEN,GOLD,(1,.45,.36)][i])
        if rev<=0: text(c,'Which continent is this?',W/2,1400,62,outline=8); ring(c,W/2,1540,1-u/Q_,max(1,min(4,int(math.ceil(Q_-u-.0001)))),r=84)
        else: pill(c,title.title(),W/2,1420,70,bg=GOLD,sc=back(rev/.35))
        if end: brand(c,1570)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q_,'6',k,st and [1.0,3.9,5.8,12.0,17.0,19.4])
# ---------- Linksverkehr
GROUPS=[('EUROPE',['United Kingdom','Ireland','Cyprus','Malta','N. Cyprus'],(5,52),62),
 ('AFRICA',['South Africa','Namibia','Botswana','Zimbabwe','Zambia','Mozambique','Malawi','Tanzania','Kenya','Uganda','Lesotho','eSwatini','Mauritius','Seychelles'],(30,-14),80),
 ('SOUTH ASIA',['India','Pakistan','Bangladesh','Sri Lanka','Nepal','Bhutan','Maldives'],(80,19),66),
 ('SOUTHEAST ASIA',['Thailand','Malaysia','Singapore','Indonesia','Brunei','Timor-Leste','Japan'],(118,14),86),
 ('OCEANIA',['Australia','New Zealand','Papua New Guinea','Fiji','Solomon Is.','Samoa','Tonga','Kiribati'],(160,-22),110),
 ('CARIBBEAN',['Jamaica','Bahamas','Barbados','Trinidad and Tobago','Antigua and Barb.','Dominica','Grenada','Saint Lucia','St. Vin. and Gren.','St. Kitts and Nevis'],(-70,19),44),
 ('SOUTH AMERICA?!',['Guyana','Suriname'],(-57,3),44)]
TINY={'Malta':(14.4,35.9),'Mauritius':(57.5,-20.3),'Seychelles':(55.5,-4.7),'Maldives':(73.5,3.2),'Singapore':(103.8,1.35),'Barbados':(-59.55,13.15),'Trinidad and Tobago':(-61.2,10.5),'Antigua and Barb.':(-61.8,17.1),'Dominica':(-61.35,15.4),'Grenada':(-61.7,12.1),'Saint Lucia':(-60.97,13.9),'St. Vin. and Gren.':(-61.2,13.25),'St. Kitts and Nevis':(-62.75,17.3),'Jamaica':(-77.3,18.1),'Samoa':(-172.1,-13.7),'Tonga':(-175.2,-21.2),'Kiribati':(173,1.4),'Brunei':(114.7,4.5)}
def yl(lat): return 1.25*np.degrees(np.log(np.tan(np.pi/4+.4*np.radians(lat))))
def left(k,st):
    W_={n:[np.stack([q[:,0],-yl(q[:,1])],1) for q in r if len(q)>3 and np.ptp(q[:,0])<300] for n,r in G.items() if n!='Antarctica'}
    T=[2.4+i*1.9 for i in range(len(GROUPS))]; Te=T[-1]+2.6; DUR=Te+3.6
    cams=[(0,(47,8),275)]+[(T[i],GROUPS[i][2],GROUPS[i][3]) for i in range(len(GROUPS))]+[(Te,(47,8),275)]
    ev=[(0,'boom',.6)]+[(x-.3,'whoosh',.5) for x in T]+[(x+.3,'pop',.8) for x in T]+[(T[-1]+.35,'boom',.7),(Te+.4,'ding',.8)]
    def cam(t):
        j=max(i for i,x in enumerate(cams) if x[0]<=t+.45); a=cams[max(0,j-1)]; b=cams[j]; e=max(0,min(1,(t-(b[0]-.45))/.8)); e=e*e*(3-2*e)
        ya,yb=-yl(a[1][1]),-yl(b[1][1]); return a[1][0]+(b[1][0]-a[1][0])*e,ya+(yb-ya)*e,a[2]*(b[2]/a[2])**e
    def frame(c,t):
        bgr(c); cx,cy,wd=cam(t); f=W/wd; lit={}
        for i,g in enumerate(GROUPS):
            for q,n in enumerate(g[1]):
                p=(t-T[i]-.15-q*.06)/.35
                if p>0: lit[n]=min(1,p)
        def scr(z): return np.stack([W/2+(z[:,0]-cx)*f,900+(z[:,1]-cy)*f],1)
        c.set_line_join(C.LINE_JOIN_ROUND)
        for n,rs in W_.items():
            Q=[s for s in (scr(z) for z in rs) if s[:,0].max()>0 and s[:,0].min()<W and s[:,1].max()>0 and s[:,1].min()<H]
            if not Q: continue
            a=lit.get(n,0); allp(c,Q); col=np.array((.30,.36,.47))*(1-a)+np.array(GOLD)*a; c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(.02,.05,.12,.9); c.set_line_width(1.6); c.stroke()
        for n,(lo,la) in TINY.items():
            a=lit.get(n,0)
            if a<=0: continue
            x=W/2+(lo-cx)*f; y=900+(-yl(la)-cy)*f
            if wd>200 and n not in('Mauritius',): continue
            c.new_path(); c.arc(x,y,13*back(a),0,7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(3); c.stroke()
        shade(c); cur=max([i for i,x in enumerate(T) if x<=t],default=-1); end=t>=Te
        if t<T[0]: head(c,'Who drives on the LEFT?','Guess the countries!',GOLD)
        elif not end:
            head(c,GROUPS[cur][0],'drives on the left',(1,.45,.36) if cur==6 else GOLD)
            names={'EUROPE':'UK · Ireland · Cyprus · Malta','AFRICA':'South Africa · Kenya · Tanzania …','SOUTH ASIA':'India · Pakistan · Bangladesh …','SOUTHEAST ASIA':'Thailand · Indonesia · Japan …','OCEANIA':'Australia · New Zealand …','CARIBBEAN':'Jamaica · Bahamas · Barbados …','SOUTH AMERICA?!':'Guyana and Suriname'}[GROUPS[cur][0]]
            text(c,names,W/2,1420,50,maxw=W-90,outline=8)
        else:
            head(c,'About 1 in 3 people','drive on the left',GOLD); text(c,'Which side do you drive on?',W/2,1420,60,maxw=W-90,outline=8); text(c,'Comment LEFT or RIGHT!',W/2,1500,48,GOLD,False,maxw=W-90,outline=8)
        if t>T[-1]+1.2 or end: text(c,'Map data: Natural Earth',W/2,1640,28,(.7,.76,.86),False)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T[-1]+.35,'8',k,st and [1.0,3.6,5.6,9.4,13.0,T[-1]+1.3,DUR-1])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: (holes if k[0]=='h' else left)(k,s)
