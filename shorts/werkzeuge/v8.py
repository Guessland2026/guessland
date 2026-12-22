"""Sportkanal „GOAT Vault": Legenden-Videos mit gemalten Hintergruenden (ohne echte Gesichter).
python3 v8.py bolt [-s]   Bilder: /home/claude/prod/sport/<name>/1..4.jpg"""
import sys; from lib import *; import v2
from v2 import fin,HD
OUT='/home/claude/prod/x'; IMG='/home/claude/prod/sport'
def laden(k):
    n=len([f for f in os.listdir(f'{IMG}/{k}') if f.endswith('.jpg')]); L=[]
    for i in range(1,n+1):
        im=Image.open(f'{IMG}/{k}/{i}.jpg').convert('RGBA'); s=W*HD*1.06/im.width
        L.append(pil2surf(im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)))
    return L
def bild(c,s,p,dx=0):
    """Comicbild in voller Breite, langsame Kamerafahrt"""
    c.set_source_rgb(.012,.02,.07); c.paint()
    z=(1+.05*p)/(1.05*HD); c.save(); c.translate(W/2+dx*(p-.5)*14,150); c.scale(z,z); c.set_source_surface(s,-s.get_width()/2,0); c.paint(); c.restore()
def schatten(c):
    for y0,y1,a0,a1 in ((0,420,1,0),(1120,1600,0,.96),(1599,H,.96,1)):
        g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,.01,.02,.07,a0); g.add_color_stop_rgba(1,.01,.02,.07,a1); c.set_source(g); c.rectangle(0,y0,W,y1-y0); c.fill()
def zeile(c,s,y,size,col,u,at):
    if u>at:
        a=ease((u-at)/.3); text(c,s,W/2,y+(1-a)*40,size,col,a=a,maxw=W-100,outline=12 if a>.9 else 0)
# (Bild, Dauer, Kopfzeile, grosse Zahl, Zaehlziel, Nachkommastellen, Zeile1, Zeile2)
S=dict(bolt=[
 (5,3.8,'Usain Bolt: still unbeaten','{} s',9.58,2,'100 metres','the world record'),
 (1,3.8,'Berlin, 16 August 2009','−{} s',0.11,2,'off the old record','which was also HIS'),
 (2,3.8,'Top speed','{}+ km/h',44,0,'Faster than the limit','in a 30 km/h zone'),
 (3,3.8,'Four days later','{} s',19.19,2,'200 metres','another world record'),
 (1,3.8,'Three Olympics in a row','{}x',3,0,'won 100 m AND 200 m','2008 · 2012 · 2016'),
 (4,3.8,'Olympic gold medals','{}',8,0,'plus 11 World titles','and he is 1.95 m tall'),
 (3,4.4,'Our verdict','GOAT',None,0,'the fastest man ever','Who is YOUR sport GOAT?'),
])
def video(k,st):
    L=S[k]; B=laden(k); T0=list(np.cumsum([0]+[s[1] for s in L])); DUR=T0[-1]; ev=[(0,'boom',.8)]; v2.SONG='/home/claude/prod/goat.mp3'
    for i,s in enumerate(L):
        if i: ev.append((T0[i],'whoosh',.7))
        if s[4] is not None: ev+=[(T0[i]+.25+j*.18,'tick',.5) for j in range(5)]
        ev.append((T0[i]+1.25,'boom' if i==len(L)-1 else 'ding',.7))
    def frame(c,t):
        i=max(j for j in range(len(L)) if t>=T0[j]); u=t-T0[i]; img,d,kopf,fmt,ziel,nk,z1,z2=L[i]
        bild(c,B[img-1],u/d,(-1)**i); schatten(c)
        pill(c,kopf,W/2,165,50,bg=GOLD,sc=back(u/.35))
        num=fmt if ziel is None else fmt.format(f'{ziel*ease((u-.2)/1.05):.{nk}f}')
        text(c,num,W/2,1400,250 if ziel is None else 200,WHITE,maxw=W-90,outline=18)
        zeile(c,z1,1525,74,WHITE,u,.9); zeile(c,z2,1620,62,GOLD,u,1.4)
        text(c,'GOAT VAULT',W/2,1790,32,(.85,.87,.92),False)
        if u<.18: c.set_source_rgba(1,.93,.75,(1-u/.18)*.55*(i>0)); c.paint()
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[-2]+1.25,'6',k,st and [T0[i]+2.2 for i in range(len(L))])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: video(k,s)
