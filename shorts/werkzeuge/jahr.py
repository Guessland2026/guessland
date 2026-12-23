"""History Royale: "You wake up here. What YEAR is it?" - 3 gemalte Szenen, 2 Hinweise, Zeitleiste loest auf. Aufruf: jahr.py <spec.json> [-s]"""
import sys,json,random; import v2,v3; from v3 import *; from what import lines,sm,lerp; from leben import cover_img
def ys(y): return f'{int(round(y))} AD' if y<1000 else str(int(round(y)))
def run(sp,out,st=None):
    S=sp['szenen']; im=[cover_img(s['bild']) for s in S]; G=sp.get('rate',4.2); T=[0]; L=[]
    for s in S: L.append(T[-1]+G); T.append(T[-1]+G+s['loesung'])
    D_=T[-1]; rnd=random.Random(4); DU=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(1.5,5),rnd.uniform(8,34),rnd.uniform(0,6.28)) for _ in range(90)]
    ev=[(0,'logo2',1.3)]+[(t,'whoosh',.8) for t in T[1:-1]]+[(a+k,'tick',.9) for a in T[:-1] for k in (1.2,2.2,3.2)]+[(b,'whoosh',.5) for b in L]+[(b+.75,'ding',1.0) for b in L]+[(b+.75,'boom',.6) for b in L]
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); vig=np.clip(1.12-(((xx-W/2)/(W*.85))**2+((yy-H*.44)/(H*.66))**2),.2,1)[...,None]
    X0,X1=130,W-130; tx=lambda y:X0+(X1-X0)*y/2026
    def pic(i,t):
        I=im[i]; h,w=I.shape[:2]; u=(t-T[i])/(T[i+1]-T[i]); z=1.02+.09*u; cx=w/2+(1 if i%2 else -1)*(w-W)*.3*(u-.5); cy=h*S[i].get('y',.42); M=np.float32([[z,0,W/2-z*cx],[0,z,H*.47-z*cy]]); f=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4')
        e=sm((t-T[i])/.6+(.45 if i==0 else 0)); o=e*H*.75+1; lid=np.clip((o*(1-.35*((xx-W/2)/(W/2))**2)-np.abs(yy-H*.47))/(60+80*e),0,1)[...,None] # Augen gehen auf
        return f*vig*(lid if e<1 else 1)*(1+.02*math.sin(t*9.1))
    def frame(c,t):
        i=max(j for j in range(len(S)) if t>=T[j]); q=t-T[i]; r=t-L[i]; s=S[i]
        c.set_source_surface(surf(np.ascontiguousarray(np.clip(pic(i,t),0,255).astype('u1'))),0,0); c.paint()
        for x,y,rr_,v,p in DU: Y=(y-v*t)%H; X=x+22*math.sin(t*.7+p); c.new_path(); c.arc(X,Y,rr_,0,7); c.set_source_rgba(1,.86,.55,.14+.12*math.sin(t*2+p)); c.fill()
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); g=C.LinearGradient(0,1020,0,H); g.add_color_stop_rgba(0,.02,.01,.03,0); g.add_color_stop_rgba(.26,.02,.01,.03,.82); g.add_color_stop_rgba(1,.02,.01,.03,.97); c.set_source(g); c.rectangle(0,1020,W,H-1020); c.fill()
        lines(c,[(sp['titel'][0],WHITE),(sp['titel'][1],GOLD)],225,t+.6,88,104)
        for j in range(3 if not(i==2 and r>1.6) else 0): c.new_path(); c.arc(W/2+(j-1)*46,1600,11,0,7); c.set_source_rgba(*(GOLD if j<=i else (1,1,1)),1 if j<=i else .35); c.fill()
        if r<0:
            left=min(1,-r/G); v2.ring(c,W/2,455,left,max(1,math.ceil(-r-.2)),78)
            for n,(h,at) in enumerate(zip(s['hinweise'],(.15,1.5))):
                a=ease((q-at)/.35)
                if a>0: c.push_group(); y=1290+n*118; soft(c,h,W/2,y+(1-a)*40,70,GOLD if n else WHITE,maxw=W-110); c.pop_group_to_source(); c.paint_with_alpha(a)
        else:
            u=sm(r/.75); y=lerp(2026,s['jahr'],u); k=1+.16*math.sin(math.pi*max(0,min(1,(r-.7)/.3))); c.save(); c.translate(W/2,1255); c.scale(k,k); soft(c,ys(y),0,0,168,GOLD); c.restore()
            Y=1345; c.set_line_cap(C.LINE_CAP_ROUND)
            c.move_to(X0,Y); c.line_to(X1,Y); c.set_source_rgba(1,1,1,.35); c.set_line_width(8); c.stroke(); c.move_to(tx(y),Y); c.line_to(X1,Y); c.set_source_rgb(*GOLD); c.set_line_width(8); c.stroke()
            for m,lb in ((0,'1 AD'),(500,'500'),(1000,'1000'),(1500,'1500'),(2026,'TODAY')): x=tx(m); c.move_to(x,Y-15); c.line_to(x,Y+15); c.set_source_rgba(1,1,1,.8); c.set_line_width(4); c.stroke(); text(c,lb,x,Y+58,32,(.86,.84,.80),False)
            c.new_path(); c.arc(tx(y),Y,21,0,7); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(7); c.stroke()
            sparks(c,tx(s['jahr']),Y,r-.75,i)
            last=i==len(S)-1; a=ease((r-.8)/.3)
            if a>0: c.push_group(); soft(c,s['fakt'],W/2,1475+(1-a)*30,52,WHITE,maxw=W-110); c.pop_group_to_source(); c.paint_with_alpha(a)
            if last:
                a=ease((r-1.7)/.3)
                if a>0: c.push_group(); soft(c,'How many did you get? 0–3?',W/2,1552,54,GOLD,maxw=W-110); c.pop_group_to_source(); c.paint_with_alpha(a)
        if i==len(S)-1 and r>1.7: b=BR['hr']; wa=tw(c,'History',42); wb=tw(c,'Royale',42); x=W/2-(wa+wb+12)/2; text(c,'History',x,1680,42,align=-1); text(c,'Royale',x+wa+12,1680,42,b['c'],align=-1)
    fin(out,D_,frame,ev,L[-1]+.75,sp.get('musik','6'),sp['id'],[x for i in range(3) for x in (T[i]+.1,T[i]+2.4,L[i]+2.2)] if st else None)
if __name__=='__main__': sp=json.load(open(sys.argv[1])); run(sp,f"/home/claude/prod/v3/{sp['id']}.mp4",'-s' in sys.argv)
