"""Weihnachten 2026: g1-g3 Guessland (Land raten), h1 History Royale (wahr/falsch), m1 Map Lies (Sommer). python3 v7.py g1 [-s]"""
import sys,random; from lib import *; import geo,v2
from v2 import FN,fin,ring,shade,path,brand
OUT='/home/claude/prod/x'
rnd=random.Random(7); SNOW=[(rnd.random()*W,rnd.random()*H,rnd.uniform(3,8),rnd.uniform(50,140)) for _ in range(90)]
def bg(c,t):
    g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.10,.02,.04); g.add_color_stop_rgb(.45,.33,.05,.08); g.add_color_stop_rgb(1,.02,.10,.07); c.set_source(g); c.paint()
def snow(c,t):
    for x,y,r,v in SNOW: c.new_path(); c.arc((x+18*math.sin(t+y))%W,(y+v*t)%H,r,0,7); c.set_source_rgba(1,1,1,.55); c.fill()
def head(c,title,sub,col):
    text(c,title,W/2,235,84,WHITE,maxw=W-80,outline=10); w=min(W-60,tw(c,sub,44,False)+64); rr(c,W/2-w/2,276,w,76,38); c.set_source_rgba(.08,.02,.04,.9); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(3); c.stroke(); text(c,sub,W/2,329,44,col,False,maxw=w-40)
def panel(c,x,y,w,h):
    rr(c,x,y,w,h,44); c.set_source_rgba(.05,.02,.04,.72); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
QUIZ=dict(
 g1=[('🍗','Fried chicken from KFC','is a Christmas treat here','jp','Japan'),('🧹','People hide their brooms','on Christmas Eve','no','Norway'),('🎅','Not one Santa:','13 Yule Lads visit children','is','Iceland')],
 g2=[('🐐','A GIANT straw goat','is built for Christmas','se','Sweden'),('🛼','People roller skate','to early Christmas mass','ve','Venezuela'),('🕷️','Spider webs','decorate the Christmas tree','ua','Ukraine')],
 g3=[('🏖️','Christmas is in summer:','off to the beach!','au','Australia'),('👹','A horned monster','called Krampus walks around','at','Austria'),('🪵','A wooden log','"poops" Christmas treats','es','Spain')])
def quiz(k,st):
    L=QUIZ[k]; T0=[0,6.4,12.8]; Q=4.3; DUR=20.0; ev=[(0,'boom',.6)]
    for i in range(3):
        a=T0[i]+Q; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8),(a+.2,'pop',.8)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; em,l1,l2,code,name=L[i]; bg(c,t); snow(c,t)
        end=i==2 and rev>1.5; col=GOLD if end else [GREEN,GOLD,(1,.55,.45)][i]
        head(c,'How many did you get?' if end else 'Christmas QUIZ 🎄'.replace(' 🎄',''),'0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: '+['EASY','MEDIUM','HARD'][i],col)
        sc=back(u/.4); panel(c,60,440,W-120,760); sprite(c,emoji(em,330),W/2,670,max(.01,sc)*(1+.03*math.sin(u*4)))
        text(c,l1,W/2,955,62,maxw=W-200,outline=6); text(c,l2,W/2,1045,54,GOLD,maxw=W-200,outline=6)
        if rev<=0: text(c,'Which country is this?',W/2,1330,62,outline=8); ring(c,W/2,1500,1-u/Q,max(1,min(4,int(math.ceil(Q-u-.0001)))),r=88)
        else:
            sprite(c,flag(code,260),W/2,1380,max(.01,back(rev/.35))); pill(c,name,W/2,1570,74,bg=GOLD,sc=back((rev-.2)/.35))
        if end: brand(c,1720)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q,'6',k,st and [1.0,5.2,8.0,11.6,14.5,19.4])
TF=[('🎄','England once BANNED','Christmas celebrations',True,'Puritans banned it in the 1640s'),('🥤','Coca-Cola invented','Santa\'s red coat',False,'He wore red before Coca-Cola existed'),('🐐','A giant Christmas goat','keeps getting burned down',True,'In Gävle, Sweden, many times')]
def tf(k,st):
    T0=[0,6.4,12.8]; Q=4.3; DUR=20.0; ev=[(0,'boom',.6)]
    for i in range(3):
        a=T0[i]+Q; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding' if TF[i][3] else 'wrong',.8)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; em,l1,l2,ok,why=TF[i]; bg(c,t); snow(c,t)
        end=i==2 and rev>1.5
        head(c,'Your score?' if end else 'TRUE or FALSE?','0, 1, 2 or 3? Comment!' if end else f'CHRISTMAS HISTORY {i+1}/3',GOLD)
        panel(c,60,440,W-120,760); sprite(c,emoji(em,330),W/2,670,max(.01,back(u/.4))); text(c,l1,W/2,955,66,maxw=W-200,outline=6); text(c,l2,W/2,1045,66,GOLD,maxw=W-200,outline=6)
        if rev<=0: ring(c,W/2,1440,1-u/Q,max(1,min(4,int(math.ceil(Q-u-.0001)))),r=96)
        else:
            pill(c,'TRUE' if ok else 'FALSE',W/2,1340,96,bg=GREEN if ok else RED,fg=WHITE,sc=back(rev/.35)); text(c,why,W/2,1490,48,maxw=W-90,outline=8)
        text(c,'History Royale',W/2,1700,48,GOLD)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q,'6',k,st and [1.0,5.2,11.6,14.5,19.4])
def summer(k,st):
    G=geo.load('50m'); L=[]
    for n,r in G.items():
        if n=='Antarctica': continue
        for q in r:
            if len(q)>3 and np.ptp(q[:,0])<300: L.append((q[:,1].mean(),np.stack([W/2+(q[:,0]-20)*3.0*(1),930-q[:,1]*5.0],1),q))
    DUR=16.0; T1=4.0; ev=[(0,'boom',.6),(1,'tick',.8),(2,'tick',.8),(3,'tick',.8),(T1,'whoosh',.7),(T1+.4,'ding',.8),(8,'pop',.8),(9,'pop',.8),(10,'pop',.8)]
    def frame(c,t):
        g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.02,.05,.12); g.add_color_stop_rgb(.5,.06,.14,.27); g.add_color_stop_rgb(1,.02,.04,.10); c.set_source(g); c.paint()
        c.set_line_join(C.LINE_JOIN_ROUND); p=ease((t-T1)/1.2)
        for off in (-1080,0,1080):
            for lat,z,q in L:
                x=z[:,0]+off
                if x.max()<0 or x.min()>W: continue
                c.new_path(); path(c,np.stack([x,z[:,1]],1)); a=p if lat<0 else 0
                col=np.array((.30,.36,.47))*(1-a)+np.array((1.0,.62,.12))*a; c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(.02,.05,.12,.9); c.set_line_width(1.4); c.stroke()
        c.set_source_rgb(1,1,1); c.set_line_width(4); c.set_dash([18,12],-t*30); c.move_to(0,930); c.line_to(W,930); c.stroke(); c.set_dash([]); pill(c,'Equator',130,930,34)
        if t<T1:
            head(c,'Christmas in SUMMER?','Where is it hot on 25 December?',GOLD); ring(c,W/2,1540,1-t/T1,max(1,min(4,int(math.ceil(T1-t-.0001)))),r=84)
        else:
            head(c,'Down here it is SUMMER','south of the equator',(1,.62,.12))
            for n,(s,at) in enumerate((('Australia + New Zealand',8),('Brazil + Argentina',9),('South Africa',10))):
                if t>at: pill(c,s,W/2,1360+n*100,52,sc=back((t-at)/.35))
            if t>12.5: text(c,'Snow or beach? Comment!',W/2,1700,56,GOLD,outline=8)
        snow(c,t) if t<T1 else None
        text(c,'Map data: Natural Earth',W/2,1830,28,(.7,.76,.86),False)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T1+.4,'8',k,st and [1.0,5.6,11.0,14.0])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: (quiz if k[0]=='g' else tf if k[0]=='h' else summer)(k,s)
