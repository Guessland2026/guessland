"""History Royale: "How X REALLY lived" - Bilder mit Kamerafahrt, Uhr, grossem Text. Aufruf: leben.py <spec.json> [-s]. Je Szene moeglich: y/y2 = Kamera startet bei y und faehrt nach y2 (Anteil der Bildhoehe), x = Bildausschnitt links/rechts (-1 bis 1)."""
import sys,json,random; import v2,v3; from v3 import *; from what import lines,src,sm,lerp
def cover_img(p):
    im=cv2.imread(p); h,w=im.shape[:2]; k=max(W*1.10/w,H*.98/h); return cv2.resize(im,(int(w*k),int(h*k)),interpolation=cv2.INTER_LANCZOS4)
def clock(c,x,y,hh,r=70):
    c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(.03,.04,.10,.88); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke()
    for i in range(12): a=i*math.pi/6; c.move_to(x+math.sin(a)*r*.80,y-math.cos(a)*r*.80); c.line_to(x+math.sin(a)*r*.90,y-math.cos(a)*r*.90); c.set_source_rgba(1,1,1,.8); c.set_line_width(4); c.stroke()
    for a,l,wd in ((hh/12*2*math.pi,.48,8),((hh%1)*2*math.pi,.72,5)): c.move_to(x,y); c.line_to(x+math.sin(a)*r*l,y-math.cos(a)*r*l); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(1,1,1); c.set_line_width(wd); c.stroke()
def run(sp,out,st=None):
    S=sp['szenen']; im=[cover_img(s['bild']) for s in S]; T=[0]
    for s in S: T.append(T[-1]+s['dauer'])
    D_=T[-1]; rnd=random.Random(4); DU=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(1.5,5),rnd.uniform(8,34),rnd.uniform(0,6.28)) for _ in range(90)]
    ev=[(0,'logo2',1.6),(0,'boom',.6)]+[(t,'whoosh',.7) for t in T[1:-1]]+[(t+.25,'boom',.4) for t in T[1:-1]]+[(t+.9,'tick',.8) for t in T[1:-2]]
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); vig=np.clip(1.10-(((xx-W/2)/(W*.80))**2+((yy-H*.44)/(H*.62))**2),.18,1)[...,None]
    def pic(i,t):
        u=(t-T[i])/S[i]['dauer']; I=im[i]; h,w=I.shape[:2]; d=1 if i%2 else -1; z=1.0+.10*(u if i%2==0 else 1-u)+.05*(1-ease((t-T[i])/.5)); y0=S[i].get('y',.40); y1=S[i].get('y2',y0); cx=w/2+d*(w-W)*.32*(u-.5)+S[i].get('x',0)*(w-W)*.34; cy=h*lerp(y0,y1,sm((u-.22)/.45))+40*(.5-u); M=np.float32([[z,0,W/2-z*cx],[0,z,H*.47-z*cy]]); f=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4'); fl=1+.035*math.sin(t*9.1)+.025*math.sin(t*14.7+1); return f*vig*fl
    def frame(c,t):
        i=max(j for j in range(len(S)) if t>=T[j]); q=t-T[i]; A=pic(i,t)
        if i and q<.35: e=sm(q/.35); A=pic(i-1,T[i]-.001)*(1-e)+A*e; A=A+90*math.sin(math.pi*e)*np.array([.35,.7,1.0],'f4')
        c.set_source_surface(surf(np.ascontiguousarray(np.clip(A,0,255).astype('u1'))),0,0); c.paint()
        for x,y,r,v,p in DU: Y=(y-v*t)%H; X=x+22*math.sin(t*.7+p); c.new_path(); c.arc(X,Y,r,0,7); c.set_source_rgba(1,.86,.55,.16+.14*math.sin(t*2+p)); c.fill()
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); g=C.LinearGradient(0,1080,0,H); g.add_color_stop_rgba(0,.02,.01,.03,0); g.add_color_stop_rgba(.30,.02,.01,.03,.80); g.add_color_stop_rgba(1,.02,.01,.03,.96); c.set_source(g); c.rectangle(0,1080,W,H-1080); c.fill()
        s=S[i]; lines(c,[(sp['titel'][0],WHITE),(sp['titel'][1],GOLD)],225,t+.5,92,104)
        if 'uhr' in s:
            a=min(1,q/.3); h0=S[i-1].get('uhr',s['uhr']-3) if i else s['uhr']; h0=h0-12 if h0>s['uhr'] else h0; clock(c,W/2-150,430,lerp(h0,s['uhr'],sm(q/.9))); text(c,s['zeit'],W/2-50,452,66,WHITE,align=-1)
        elif 'zeit' in s: w=tw(c,s['zeit'],50,False)+70; rr(c,W/2-w/2,385,w,84,42); c.set_source_rgba(.03,.04,.10,.85); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); text(c,s['zeit'],W/2,445,50,GOLD,False)
        lines(c,[(x,GOLD if g_ else WHITE) for x,g_ in s['text']],1300,q-.15,82,94)
        if s.get('klein'): text(c,s['klein'],W/2,1300+94*len(s['text'])+4,36,(.86,.84,.80),False,ease((q-.6)/.4),maxw=W-140)
        if i==len(S)-1: b=BR['hr']; wa=tw(c,'History',46); wb=tw(c,'Royale',46); x=W/2-(wa+wb+14)/2; text(c,'History',x,1590,46,align=-1); text(c,'Royale',x+wa+14,1590,46,b['c'],align=-1)
    if sp.get('stimme'): v2.STIMME=(sp['stimme'],sp['stimme_teile'])
    lang=D_>45 and not sp.get('stimme') # lange Folgen ohne Stimme: Musik bis zum Schluss
    if lang: v2.AKZENT2=T[-2]+.25
    fin(out,D_,frame,ev,next(t for t in T if t>17)+.25 if lang else T[-2]+.25,sp.get('musik','4'),sp['id'],[T[i]+a for i in range(len(S)) for a in (.7,min(3.6,S[i]["dauer"]*.8))] if st else None)
if __name__=='__main__': sp=json.load(open(sys.argv[1])); run(sp,f"/home/claude/prod/v3/{sp['id']}.mp4",'-s' in sys.argv)
