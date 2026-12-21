import sys; from lib import *; import geo
import ml
s_=('-s' in sys.argv) or None
# ---- 1 Map Lies: neue Behaelter
SA=['Brazil','Argentina','Chile','Peru','Bolivia','Paraguay','Uruguay','Colombia','Venezuela','Ecuador','Guyana','Suriname']
ml.G['SouthAm']=[r for n in SA for r in ml.G[n] if r[:,0].mean()>-85]
L=['Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Greece','Portugal','Austria','Ireland']
ml.V.update(sam=('SouthAm','South America',None,['India','Mexico','Iran','Egypt','South Africa']+L[:10],11),
 ind=('India','India','in',['France','Germany','Poland','Italy','Greece','Portugal','Austria','Ireland','Croatia','Czechia','Switzerland','Netherlands','Belgium','Denmark'],12),
 kaz=('Kazakhstan','Kazakhstan','kz',['France','Spain','Poland','Romania','Portugal','Austria','Ireland','Croatia','Czechia','Switzerland','Netherlands','Belgium','Denmark'],13),
 mex=('Mexico','Mexico','mx',L[1:]+['Switzerland','Netherlands','Belgium'],14))
# ---- 2 Map Lies: weiter noerdlich?
CITY=dict(rome=('Rome','it',41.90,12.50),ny=('New York','us',40.71,-74.01),london=('London','gb',51.51,-.13),calgary=('Calgary','ca',51.05,-114.07),venice=('Venice','it',45.44,12.33),montreal=('Montreal','ca',45.50,-73.57),
 madrid=('Madrid','es',40.42,-3.70),beijing=('Beijing','cn',39.90,116.40),paris=('Paris','fr',48.86,2.35),seattle=('Seattle','us',47.61,-122.33),tokyo=('Tokyo','jp',35.68,139.69),la=('Los Angeles','us',34.05,-118.24),
 miami=('Miami','us',25.76,-80.19),cairo=('Cairo','eg',30.04,31.24),lisbon=('Lisbon','pt',38.72,-9.14),chicago=('Chicago','us',41.88,-87.63),berlin=('Berlin','de',52.52,13.40),vancouver=('Vancouver','ca',49.28,-123.12))
NQ=dict(n1=[('ny','rome'),('chicago','paris'),('calgary','london')],n2=[('miami','cairo'),('seattle','paris'),('lisbon','ny')],n3=[('la','tokyo'),('vancouver','berlin'),('beijing','madrid')])
def north(k):
    Q=NQ[k]; bg=bg_flat((8,36,66),(6,24,48)); TQ,TA=4.2,2.8; dur=len(Q)*(TQ+TA)+3.2; ev=[(0,'boom',.6)]; land=[]
    maps=[]
    for a,b in Q:
        A,B=CITY[a],CITY[b]; lo0,lo1=min(A[3],B[3]),max(A[3],B[3]); mid=(lo0+lo1)/2; span=max(60,(lo1-lo0)*1.28); lat=(A[2]+B[2])/2; S=W/span
        s=C.ImageSurface(C.FORMAT_ARGB32,W,900); c=C.Context(s); P=lambda x,y:(W/2+(x-mid)*S,450-(y-lat)*S*1.35)
        c.set_source_rgb(.07,.20,.34); c.paint()
        for n,rs in ml.G.items():
            if n=='SouthAm': continue
            for r in rs:
                ux=np.degrees(np.unwrap(np.radians(r[:,0])))
                if n=='Antarctica' or np.ptp(ux)>200: continue
                for sh in (0,360,-360):
                    for q in range(len(ux)): (c.line_to if q else c.move_to)(*P(ux[q]+sh,r[q,1]))
                    c.close_path()
                c.set_source_rgb(.23,.42,.52); c.fill_preserve(); c.set_source_rgba(.75,.9,.95,.6); c.set_line_width(1.5); c.stroke()
        maps.append((s,P(A[3],A[2]),P(B[3],B[2])))
    for i in range(len(Q)):
        t=i*(TQ+TA); ev+=[(t,'whoosh',.7)]+[(t+1.2+j,'tick',1.2) for j in range(3)]+[(t+TQ,'ding',.9),(t+TQ,'boom',.5)]
    def draw(c,t):
        i=min(len(Q)-1,int(t/(TQ+TA))); u=t-i*(TQ+TA); s,pa,pb=maps[i]; A,B=[CITY[x] for x in Q[i]]; w=0 if A[2]>B[2] else 1; rev=u>=TQ
        c.set_source_surface(bg,0,0); c.paint(); oy=470
        c.save(); c.rectangle(0,oy,W,900); c.clip(); c.set_source_surface(s,0,oy); c.paint()
        if rev:
            p=ease((u-TQ)/.8); y=(pa,pb)[w][1]+oy; x0=(pa,pb)[w][0]; y2=(pa,pb)[1-w][1]+oy
            c.set_line_width(9); c.set_dash([26,16]); c.set_source_rgb(*GOLD); c.move_to(x0,y); c.line_to(x0+((0 if x0>W/2 else W)-x0)*p,y); c.stroke(); c.set_dash([])
        for q,(pt,ct) in enumerate(((pa,A),(pb,B))):
            r=19 if not(rev and q==w) else 27; c.arc(pt[0],pt[1]+oy,r+7,0,7); c.set_source_rgb(1,1,1); c.fill(); c.arc(pt[0],pt[1]+oy,r,0,7); c.set_source_rgb(*((GREEN if q==w else RED) if rev else GOLD)); c.fill()
        c.restore()
        header(c,'ml','Which is farther north?',f'Round {i+1} of {len(Q)}'+(' · the hard one' if i==len(Q)-1 else '') if not rev else (A,B)[w][0]+' is farther north!',GOLD if not rev else TEAL)
        for q,ct in enumerate((A,B)):
            pop=back((u-.15-q*.15)/.4); col=WHITE; fg=(.04,.08,.18)
            if rev: col,fg=(GREEN,WHITE) if q==w else ((.55,.60,.68),(.12,.16,.25))
            pill(c,ct[0],285 if q==0 else 795,1475,54 if len(ct[0])<10 else 46,col,fg,flagcode=ct[1],sc=pop*(1.08 if rev and q==w else 1))
            if rev: text(c,f'{ct[2]:.1f}° N',285 if q==0 else 795,1600,46,GOLD if q==w else WHITE,False,outline=8)
        if 1.2<=u<TQ: n=3-int(u-1.2); f=(u-1.2)%1; text(c,str(max(1,n)),W/2,1010,230*(1.2-.2*ease(f*3)),GOLD,outline=16)
        if t>dur-3: endcard(c,'ml',t-dur+3,1745)
    render(f'/home/claude/prod/out/{k}.mp4',dur,draw,ev,{'n1':411,'n2':418,'n3':427}[k],s_ and [2.5,TQ+1.2,(TQ+TA)*2+TQ+1,dur-1]); print(k,dur)
# ---- 3 History Royale: was ist aelter?
OQ=dict(o1=[(('Coca-Cola','1886','🥤',1886),('Eiffel Tower','1889','🗼',1889)),(('Matches','1826','🔥',1826),('The lighter','1823','💡',1823)),(('Trees','385 million years','🌳',-385),('Sharks','450 million years','🦈',-450))],
 o2=[(('Telephone','1876','☎️',1876),('Fax machine','1843','📠',1843)),(('Great Pyramid','2560 BC','pyramid',-2560),('Stonehenge','3000 BC','🪨',-3000)),(('Machu Picchu','1450','⛰️',1450),('Notre-Dame','1163','⛪',1163))],
 o3=[(('Nintendo','1889','🎮',1889),('The airplane','1903','✈️',1903)),(('Statue of Liberty','1886','🗽',1886),('London subway','1863','🚇',1863)),(('Machu Picchu','1450','⛰️',1450),('Oxford University','1096','🎓',1096))])
def older(k):
    Q=OQ[k]; bg=bg_img('/tmp/wk/img/wikinger.jpg',.38,blur=4); TQ,TA=4.0,2.6; dur=len(Q)*(TQ+TA)+3; ev=[(0,'boom',.6)]
    for i in range(len(Q)):
        t=i*(TQ+TA); ev+=[(t,'whoosh',.7)]+[(t+1+j,'tick',1.2) for j in range(3)]+[(t+TQ,'ding',.9),(t+TQ,'boom',.5)]
    def draw(c,t):
        i=min(len(Q)-1,int(t/(TQ+TA))); u=t-i*(TQ+TA); rev=u>=TQ; a=Q[i]; w=0 if a[0][3]<a[1][3] else 1
        c.set_source_surface(bg,0,0); c.paint(); header(c,'hr','Which is older?',('Number 3 is a trap' if i<2 else 'This one is the trap') if not rev else a[w][0]+' came first!',GOLD if not rev else GREEN)
        for q in (0,1):
            y=690 if q==0 else 1240; p=back((u-q*.15)/.45); z=(1.04 if q==w else .94) if rev else 1; c.save(); c.translate(W/2+(1-p)*(-900 if q==0 else 900),y); c.scale(z,z); rr(c,-470,-215,940,430,46)
            col=(.96,.91,.80,.97) if not rev else ((*GREEN,1) if q==w else (.45,.42,.40,.95)); c.set_source_rgba(*col); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(7); c.stroke()
            sprite(c,emoji(a[q][2],250),-300,0,1+.03*math.sin(t*5+q)); fg=(.16,.09,.04) if not rev else WHITE
            text(c,a[q][0],145,18 if not rev else -25,78,fg,maxw=560)
            if rev: text(c,a[q][1],145,75,62,GOLD if q!=w else WHITE,False,maxw=560)
            c.restore()
        if not rev:
            c.new_path(); c.arc(W/2,965,92,0,2*math.pi); c.set_source_rgb(.05,.08,.18); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(7); c.stroke()
            n=3-int(u-1) if u>=1 else None; text(c,str(max(1,n)) if n else 'VS',W/2,1000,104 if n else 72,GOLD)
        pill(c,f'{i+1} / {len(Q)}',W/2,1545,40)
        if t>dur-2.9: endcard(c,'hr',t-dur+2.9,1700)
    render(f'/home/claude/prod/out/{k}.mp4',dur,draw,ev,{'o1':511,'o2':517,'o3':526}[k],s_ and [2.3,TQ+1,(TQ+TA)*2+TQ+1,dur-.8]); print(k,dur)
# ---- 4 Guessland: eine Farbe aendern
bl,wh,rd,gn,yl,bk,og=(0,.22,.60),(1,1,1),(.86,.13,.17),(0,.55,.27),(.99,.82,.09),(.05,.05,.05),(1,.53,.24)
FQ=dict(c1=[('France',(bl,wh,rd),'v',bl,gn,'Italy','blue','green'),('Peru',(rd,wh,rd),'v',rd,gn,'Nigeria','red','green'),('Belgium',(bk,yl,rd),'v',bk,bl,'Romania','black','blue')],
 c2=[('Ireland',(gn,wh,og),'v',og,rd,'Italy','orange','red'),('Hungary',(rd,wh,gn),'h',gn,rd,'Austria','green','red'),('Yemen',(rd,wh,bk),'h',bk,gn,'Hungary','black','green')])
def color(k):
    Q=FQ[k]; bg=bg_flat((12,30,70),(6,14,40)); TQ,TA=4.6,2.6; dur=len(Q)*(TQ+TA)+3; ev=[(0,'boom',.6)]; mc={'black':(.05,.05,.05),'blue':bl,'green':gn,'red':rd,'orange':og}
    for i in range(len(Q)):
        t=i*(TQ+TA); ev+=[(t,'whoosh',.7),(t+1.1,'pop',1)]+[(t+1.6+j,'tick',1.2) for j in range(3)]+[(t+TQ,'ding',.9),(t+TQ,'boom',.5)]
    def draw(c,t):
        i=min(len(Q)-1,int(t/(TQ+TA))); u=t-i*(TQ+TA); n,st,o,f,to,ans,fn,tn=Q[i]; rev=u>=TQ
        c.set_source_surface(bg,0,0); c.paint(); header(c,'gl','Change ONE color',f'Level {i+1}: which country is it now?' if not rev else 'It is '+ans+'!',GOLD if not rev else GREEN)
        p=ease((u-1.1)/.45); X,Y,FW,FH=110,560,860,574; pulse=1+.02*math.sin(t*6); c.save(); c.translate(W/2,Y+FH/2); z=back(u/.4)*pulse; c.scale(max(.01,z),max(.01,z)); c.translate(-W/2,-Y-FH/2); rr(c,X-12,Y-12,FW+24,FH+24,34); c.set_source_rgb(1,1,1); c.fill(); rr(c,X,Y,FW,FH,24); c.clip()
        for j,cl in enumerate(st):
            r=(X+j*FW/3,Y,FW/3+1,FH) if o=='v' else (X,Y+j*FH/3,FW,FH/3+1); c.rectangle(*r); c.set_source_rgb(*cl); c.fill()
            if cl==f and p>0: c.rectangle(r[0],r[1]+r[3]*(1-p),r[2],r[3]*p); c.set_source_rgb(*to); c.fill()
        c.restore()
        if u<1.1: pill(c,n,W/2,1235,62,sc=back(u/.4))
        elif not rev:
            text(c,fn,W/2-60,1245,66,WHITE,False,align=1,outline=8); text(c,tn,W/2+60,1245,66,(.45,1,.6) if tn=='green' else (1,.45,.45) if tn=='red' else (.5,.72,1),False,align=-1,outline=8)
            c.move_to(W/2-38,1222); c.line_to(W/2+30,1222); c.move_to(W/2+10,1204); c.line_to(W/2+32,1222); c.line_to(W/2+10,1240); c.set_source_rgb(*GOLD); c.set_line_width(9); c.stroke()
            if u>=1.6: q=3-int(u-1.6); fr=(u-1.6)%1; text(c,str(max(1,q)),W/2,1500,210*(1.2-.2*ease(fr*3)),GOLD,outline=14)
        else: pill(c,ans,W/2,1250,80,GREEN,WHITE,sc=back((u-TQ)/.4)); text(c,'was '+n,W/2,1390,46,WHITE,False,outline=6)
        if t>dur-2.9: endcard(c,'gl',t-dur+2.9,1620)
    render(f'/home/claude/prod/out/{k}.mp4',dur,draw,ev,{'c1':611,'c2':620}[k],s_ and [2.6,TQ+1,(TQ+TA)*2+TQ+1,dur-.8]); print(k,dur)
for a in [x for x in sys.argv[1:] if x!='-s']:
    if a in NQ: north(a)
    elif a in OQ: older(a)
    elif a in FQ: color(a)
    else: ml.make(a,s_)
