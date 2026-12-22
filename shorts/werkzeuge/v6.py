"""Test 22.12.: f = 'One flag is fake' (Guessland). python3 v6.py f1 [-s]"""
import sys; from lib import *; import v2
from v2 import fflag,fin,ring,brand,shade
OUT='/home/claude/prod/v6'; CW,CH=470,352
def tri(cols,vert):
    s=C.ImageSurface(C.FORMAT_ARGB32,640,480); c=C.Context(s)
    for i,h in enumerate(cols):
        c.set_source_rgb(*[int(h[j:j+2],16)/255 for j in (0,2,4)])
        c.rectangle(i*640/3,0,640/3+1,480) if vert else c.rectangle(0,i*160,640,161); c.fill()
    return s
def china_fake():
    base=fflag('cn',640); s=C.ImageSurface(C.FORMAT_ARGB32,640,480); c=C.Context(s); c.set_source_surface(base,0,0); c.paint()
    c.set_source_rgb(0xee/255,0x1c/255,0x25/255); c.arc(*CUT,28,0,7); c.fill(); return s
CUT=(240,216)
# je Stufe: (Position der falschen Flagge, Laendercodes, Faelschung, Erklaerung)
S={'f1':[(2,['it','jp','de','se'],lambda:tri(['000000','FFCE00','DD0000'],False),'Germany: black, RED, gold'),
         (1,['pl','it','gr','se'],lambda:tri(['CE2B37','FFFFFF','009246'],True),'Italy: GREEN comes first'),
         (3,['br','ca','tr','cn'],china_fake,'China has 4 small stars')]}
def card(c,surf,x,y,sc=1,a=1,edge=None):
    c.save(); c.translate(x,y); c.scale(max(sc,.01),max(sc,.01)); rr(c,-CW/2,-CH/2,CW,CH,30); c.save(); c.clip()
    k=max(CW/surf.get_width(),CH/surf.get_height()); c.scale(k,k); c.set_source_surface(surf,-surf.get_width()/2,-surf.get_height()/2); c.paint_with_alpha(a); c.restore()
    rr(c,-CW/2,-CH/2,CW,CH,30); c.set_source_rgb(*(edge or (.85,.9,1))); c.set_line_width(12 if edge else 4); c.stroke(); c.restore()
def run(k,st):
    L=S[k]; T0=[0,6.4,12.8]; Q=4.3; DUR=20.0; surf=[]
    for pos,codes,fake,why in L: surf.append(([fflag(x,640) for x in codes],fake()))
    ev=[(0,'boom',.6)]
    for i in range(3):
        a=T0[i]+Q; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'wrong',.8),(a+.55,'ding',.8)]
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q; pos,codes,_,why=L[i]; real,fake=surf[i]
        g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,.02,.05,.12); g.add_color_stop_rgb(.45,.07,.16,.30); g.add_color_stop_rgb(1,.02,.04,.10); c.set_source(g); c.paint()
        for q in range(4):
            x=W/2+(q%2-.5)*(CW+40); y=650+(q//2)*(CH+125); wrong=q==pos
            sc=back((u-q*.08)/.35) if u<.9 else 1
            fix=wrong and rev>.55
            if wrong and rev>0 and not fix: sc=1+.07*math.sin(rev*18)
            card(c,fake if wrong and not fix else real[q],x,y,sc,1,(GREEN if fix else RED) if wrong and rev>0 else None)
            if rev>0 and not wrong: rr(c,x-CW/2,y-CH/2,CW,CH,30); c.set_source_rgba(.02,.05,.13,.62*min(1,rev*3)); c.fill()
            pill(c,'ABCD'[q],x+CW/2-48,y+CH/2-48,46,bg=GOLD)
            if wrong and rev>0: pill(c,'REAL' if fix else 'FAKE',x,y+CH/2+52,54,bg=GREEN if fix else RED,fg=WHITE,sc=back((rev-(.55 if fix else 0))/.3))
        end=i==2 and rev>1.5
        col=GOLD if end else [GREEN,GOLD,(1,.45,.36)][i]
        text(c,'How many did you spot?' if end else 'One flag is WRONG',W/2,215,86,WHITE,maxw=W-80,outline=10)
        sub='0, 1, 2 or all 3? Comment!' if end else (why if rev>.55 else f'LEVEL {i+1}: '+['EASY','MEDIUM','HARD'][i])
        w=min(W-60,tw(c,sub,44,False)+64); rr(c,W/2-w/2,260,w,76,38); c.set_source_rgba(.02,.05,.13,.9); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(3); c.stroke(); text(c,sub,W/2,313,44,col,False,maxw=w-40)
        if rev<=0: ring(c,W/2,1540,1-u/Q,max(1,min(4,int(math.ceil(Q-u-.0001)))),r=84); text(c,'A, B, C or D?',W/2,1400,58,outline=8)
        elif end: brand(c,1530)
        else: text(c,'It was '+'ABCD'[pos]+'!',W/2,1520,66,GOLD,outline=8)
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[2]+Q,'6',k,st and [1.0,4.8,5.4,11.8,17.6,19.6])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: run(k,s)
