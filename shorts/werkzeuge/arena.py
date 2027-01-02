"""History Royale: Arena, Hindernislauf und Landkampf in 60 Bildern pro Sekunde (seit 23.12.2026).
Glaenzende Portraet-Kugeln mit Schatten, Tiefe, Splitter-Effekte, Kamerawackeln, Start ohne Vorspann.
Aufruf: python3 arena.py a1 p1 l1   (-s = nur Standbilder). Ergebnis in /home/claude/prod/arena."""
import sys,math,subprocess,wave,colorsys
from PIL import ImageEnhance,ImageFilter
from lib import *
from lib import _add
FPS=60; OUT='/home/claude/prod/arena'; MUS='/home/claude/gm/Guessland-Musik/'
F=dict(napoleon=('Napoleon',(.25,.55,1)),caesar=('Caesar',(.92,.25,.22)),cleopatra=('Cleopatra',(.10,.82,.72)),genghis=('Genghis Khan',(1,.55,.12)),
 mozart=('Mozart',(.68,.42,1)),vangogh=('Van Gogh',(.98,.80,.12)),elizabeth=('Elizabeth I',(1,.35,.66)),columbus=('Columbus',(.30,.80,.35)),
 beethoven=('Beethoven',(.55,.70,.85)),shakespeare=('Shakespeare',(.76,.55,.34)),davinci=('da Vinci',(.62,.90,.25)))
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
# ---------- Kugeln
_B={}
def ball(k,r):
    """Portraet als glaenzende Kugel: farbiger Reif, Kugelschattierung, Glanzlicht (2x gerechnet)"""
    if (k,r) not in _B:
        R2=r*2; D=R2*2; y,x=np.mgrid[0:D,0:D].astype(np.float32); x=(x-R2+.5)/R2; y=(y-R2+.5)/R2; d=np.sqrt(x*x+y*y)
        col=np.array(F[k][1],np.float32)*255
        face=Image.open(io.BytesIO(cairosvg.svg2png(url=f'node_modules/flag-icons/flags/1x1/{k}.svg',output_width=D,output_height=D)) if not os.path.exists(f'bild/hr_{k}.png') else f'bild/hr_{k}.png').convert('RGB'); w=face.width; m=int(w*.04); face=face.crop((m,m,w-m,w-m)) if os.path.exists(f'bild/hr_{k}.png') else face
        face=face.resize((D,D),Image.LANCZOS)
        face=ImageEnhance.Contrast(face).enhance(1.18).filter(ImageFilter.UnsharpMask(radius=max(2,r//18),percent=110,threshold=2))
        im=np.array(face,np.float32); im=im*min(1.3,max(1,108/max(1,im.mean())))
        nz=np.sqrt(np.clip(1-d*d,0,1)); light=np.clip(.52+.62*(nz*.75-x*.22-y*.38),.35,1.12)[...,None]; im=im*light
        ring=np.clip((d-.80)/.04,0,1)[...,None]; rc=col*np.clip(.75-.45*(x+y),.35,1.35)[...,None]
        im=im*(1-ring)+rc*ring
        rim=np.clip((d-.93)/.07,0,1)[...,None]; im=im*(1-rim*.55)
        g1=np.exp(-(((x+.36)/.30)**2+((y+.50)/.17)**2))[...,None]; g2=np.exp(-(((x+.42)/.10)**2+((y+.50)/.07)**2))[...,None]
        im=im+(255-im)*np.clip(g1*.40+g2*.75,0,1)
        al=np.clip((1-d)*R2/1.5,0,1)*255
        rgba=np.dstack([im.clip(0,255),al]).astype(np.uint8)
        _B[(k,r)]=pil2surf(Image.fromarray(rgba,'RGBA').resize((R2,R2),Image.LANCZOS))
    return _B[(k,r)]
_S={}
def soft(d,col=(0,0,0),a=.6):
    """weicher Fleck fuer Schatten und Leuchten"""
    k=(d,col,a)
    if k not in _S:
        y,x=np.mgrid[0:d,0:d].astype(np.float32); q=np.sqrt((x-d/2+.5)**2+(y-d/2+.5)**2)/(d/2); al=np.clip(1-q,0,1)**1.3*a
        rgba=np.dstack([np.full((d,d),c*255) for c in col]+[al*255]).astype(np.uint8); _S[k]=pil2surf(Image.fromarray(rgba,'RGBA'))
    return _S[k]
def draw_ball(c,k,x,y,r,vx=0,vy=0,z=1,shadow=True,a=1):
    if shadow: c.save(); c.translate(x+r*.30,y+r*.55); c.scale(1,.72); sprite(c,soft(int(r*2.9),(0,0,0),.75),0,0,z,a); c.restore()
    sp=math.hypot(vx,vy); s=min(.10,sp/9000); an=math.atan2(vy,vx) if sp>1 else 0
    c.save(); c.translate(x,y); c.rotate(an); c.scale(1+s,1-s); c.rotate(-an); sprite(c,ball(k,r),0,0,z,a); c.restore()
def label(c,s,x,y,size=30): text(c,s,x,y,size,WHITE,False,outline=7)
# ---------- Effekte
def burst(c,x,y,col,q,seed,n=46,power=1.0):
    if q<0 or q>1.1: return
    g=np.random.default_rng(seed); u=q/1.1
    if q<.45: sprite(c,soft(400,mix(col,WHITE,.45),1),x,y,.3+2.4*q,max(0,1-q/.45))
    c.new_path(); c.arc(x,y,30+520*ease(u)*power,0,7); c.set_source_rgba(*col,max(0,.8*(1-u*1.6))); c.set_line_width(18*(1-u)+2); c.stroke()
    for i in range(n):
        an=g.uniform(0,6.283); v=g.uniform(160,720)*power; sz=g.uniform(6,19)*(1-u); px=x+math.cos(an)*v*q; py=y+math.sin(an)*v*q+620*q*q
        if sz<1: continue
        c.save(); c.translate(px,py); c.rotate(an+q*g.uniform(-14,14)); c.move_to(-sz,-sz*.6); c.line_to(sz,-sz*.2); c.line_to(-sz*.2,sz); c.close_path()
        c.set_source_rgba(*(mix(col,WHITE,g.uniform(0,.7))),min(1,2*(1-u))); c.fill(); c.restore()
def sparks(c,S,t):
    """Funken und Blitz an jeder harten Beruehrung; S = (Zeit,x,y,Staerke)"""
    for k,(to,x,y,v) in enumerate(S):
        q=(t-to)/.26
        if not 0<=q<1: continue
        p=min(1,v/1000); g=np.random.default_rng(k+101)
        sprite(c,soft(190,(1,.93,.65),1),x,y,.45+p*.75+q*.3,(1-q)**2)
        c.set_line_cap(C.LINE_CAP_ROUND)
        for i in range(int(6+8*p)):
            an=g.uniform(0,6.283); d=(30+g.uniform(60,190)*p)*ease(q); ln=(16+34*p)*(1-q)
            ux,uy=math.cos(an),math.sin(an); c.move_to(x+ux*d,y+uy*d+90*q*q); c.line_to(x+ux*(d+ln),y+uy*(d+ln)+90*q*q)
            c.set_source_rgba(1,g.uniform(.72,1),g.uniform(.25,.8),1-q*q); c.set_line_width(7*(1-q)+1.5); c.stroke()
def versus(c,a,b,q):
    """FINAL DUEL: zwei Kugeln fliegen von links und rechts ein"""
    if q<0: return
    p=back(q/.35); y=1608; o=(1-p)*700
    rr(c,40,y-112,W-80,232,56); c.set_source_rgba(.02,.03,.09,.9*min(1,q*4)); c.fill_preserve(); c.set_source_rgba(1,.3,.2,min(1,q*4)*(.65+.35*math.sin(q*11))); c.set_line_width(6); c.stroke()
    for k,x in ((a,205-o),(b,W-205+o)):
        sprite(c,soft(300,F[k][1],.9),x,y-10); draw_ball(c,k,x,y-18,74,shadow=False); text(c,F[k][0],x,y+100,34,WHITE,False,maxw=300,outline=8)
    z=max(.01,back((q-.2)/.3))
    if q>.2:
        c.save(); c.translate(W/2,y+4); c.scale(z,z); text(c,'FINAL DUEL',0,-38,50,GOLD,outline=10); text(c,'VS',0,62,96,(1,.36,.26),outline=14); c.restore()
def confetti(c,q,seed=5,n=150):
    if q<0: return
    g=np.random.default_rng(seed); cols=[GOLD,(.93,.36,.27),(.30,.75,.95),(.35,.85,.50),WHITE,(.75,.5,1)]
    for i in range(n):
        x0=g.uniform(0,W); v=g.uniform(380,860); d=g.uniform(0,.9); ph=g.uniform(0,6.3); col=cols[i%6]; t=q-d*.6
        if t<0: continue
        y=-60+v*t; 
        if y>H: continue
        x=x0+46*math.sin(ph+t*3.2); c.save(); c.translate(x,y); c.rotate(ph+t*4); c.scale(1,abs(math.cos(ph+t*7))+.12); c.rectangle(-11,-7,22,14); c.set_source_rgb(*col); c.fill(); c.restore()
_BG={}
def backdrop(name,snow=False):
    if name not in _BG:
        im=bg_img(R+f'img/{name}.jpg',.50,blur=7); c=C.Context(im)
        g=C.RadialGradient(W/2,960,300,W/2,960,1250); g.add_color_stop_rgba(0,.02,.03,.09,.05); g.add_color_stop_rgba(1,.01,.01,.05,.92); c.set_source(g); c.paint(); _BG[name]=im
    return _BG[name]
def ambient(c,t,snow=False):
    g=np.random.default_rng(11)
    for i in range(70 if snow else 34):
        x=g.uniform(0,W); y=g.uniform(0,H); v=g.uniform(20,70); s=g.uniform(.25,1); ph=g.uniform(0,6.3)
        yy=(y+(v*2.2 if snow else -v)*t)%H; xx=x+26*math.sin(ph+t*.9)
        sprite(c,soft(26,WHITE if snow else GOLD,1),xx,yy,s*(1 if snow else .7),.75 if snow else .35+.3*math.sin(ph+t*2))
def topbar(c,title,sub,t,subcol=GOLD):
    rr(c,36,58,W-72,262,40); g=C.LinearGradient(0,58,0,320); g.add_color_stop_rgba(0,.09,.13,.27,.95); g.add_color_stop_rgba(1,.02,.04,.11,.95); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*GOLD,.85); c.set_line_width(3.5); c.stroke()
    wa=tw(c,'History ',36); wb=tw(c,'Royale',36); x=W/2-(wa+wb+10)/2; text(c,'History',x,112,36,align=-1); text(c,'Royale',x+wa+2,112,36,GOLD,align=-1)
    z=1+.05*max(0,1-t/.35); c.save(); c.translate(W/2,200); c.scale(z,z); text(c,title,0,6,74,WHITE,maxw=940,outline=8); c.restore()
    text(c,sub,W/2,280,44,subcol,False,maxw=920)
def winner(c,k,q,line='WINS HISTORY!',cta='Who do you pick next time?'):
    if q<0: return
    c.set_source_rgba(.01,.02,.07,min(.72,q*2)); c.paint()
    c.save(); c.translate(W/2,790); c.rotate(q*.35)
    for i in range(14):
        a=i*math.pi/7; c.move_to(0,0); c.arc(0,0,760,a,a+.19); c.close_path(); c.set_source_rgba(*GOLD,.13*min(1,q*2)); c.fill()
    c.restore(); sprite(c,soft(900,GOLD,.55),W/2,790,1,min(1,q*2))
    z=back(q/.45); draw_ball(c,k,W/2,790,230,z=max(.01,z))
    p=back((q-.2)/.4); c.save(); c.translate(W/2,1140); c.scale(max(.01,p),max(.01,p)); text(c,F[k][0],0,0,118,WHITE,maxw=1000,outline=14); text(c,line,0,100,70,GOLD,outline=10); c.restore()
    if q>.9:
        p=back((q-.9)/.4); c.save(); c.translate(W/2,1420); c.scale(max(.01,p),max(.01,p)); rr(c,-430,-62,860,124,62); c.set_source_rgb(*GOLD); c.fill(); text(c,cta,0,15,44,(.05,.07,.16),False,maxw=800); c.restore()
    confetti(c,q)
# ---------- Ton und Ausgabe
def sfx2(k):
    if k=='shatter':
        n=int(.6*SR); t=np.arange(n)/SR; g=np.random.default_rng(9); x=np.diff(g.standard_normal(n),prepend=0)*np.exp(-t/.10)*.45
        for f in (2100,2900,3700,4600): x+=np.sin(2*np.pi*f*t+g.uniform(0,6))*np.exp(-t/g.uniform(.04,.16))*.16
        return x
    if k=='clack': n=int(.05*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*2300*t)+np.sin(2*np.pi*3400*t))*np.exp(-t/.007)*.3
    if k=='fanfare':
        n=int(1.8*SR); x=np.zeros(n)
        for i,f in enumerate((523,659,784,1047)):
            m=n-int(i*.11*SR); t=np.arange(m)/SR; s=sum(np.sin(2*np.pi*f*h*t)/h for h in (1,2,3,4)); x[n-m:]+=s*np.minimum(1,t/.02)*np.exp(-t/.55)*.17
        return x
    return sfx(k)
def soundtrack(dur,ev,music,out):
    raw=subprocess.run(['ffmpeg','-v','error','-i',MUS+music,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    m=np.frombuffer(raw,np.float32).astype(np.float64); n=int(dur*SR); m=np.tile(m,n//len(m)+1)[:n]; m=m/max(1e-6,np.abs(m).max())*.55
    fx=np.zeros(n)
    for t,k,g in ev: _add(fx,sfx2(k),t,g)
    x=np.tanh((m+fx*.8)*1.1)*.85; x[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))
    with wave.open(out,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*31000).astype('<i2').tobytes())
def output(name,dur,draw,ev,music,stills):
    os.makedirs(OUT,exist_ok=True); s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s)
    if stills:
        for i,t in enumerate(stills):
            c.save(); draw(c,t); c.restore(); s.flush(); a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[...,2::-1]; Image.fromarray(a).resize((540,960),Image.LANCZOS).save(f'{OUT}/{name}_{i}.jpg')
        return
    wav=f'{OUT}/{name}.wav'; soundtrack(dur,ev,music,wav)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100','-c:v','libx264','-preset','medium','-crf','22','-maxrate','9M','-bufsize','18M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{OUT}/{name}.mp4'],stdin=subprocess.PIPE)
    for i in range(int(dur*FPS)):
        c.save(); draw(c,i/FPS); c.restore(); s.flush(); p.stdin.write(s.get_data())
    p.stdin.close(); assert p.wait()==0; os.remove(wav)
def collide(P,V,r,e=.98):
    hits=[]
    for i in range(len(P)):
        for j in range(i+1,len(P)):
            d=P[j]-P[i]; L=math.hypot(*d)
            if L<2*r and L>1e-6:
                n=d/L; o=(2*r-L)/2; P[i]-=n*o; P[j]+=n*o; v=float(np.dot(V[i]-V[j],n))
                if v>0: V[i]-=n*v*e; V[j]+=n*v*e; hits.append((v,i,j))
    return hits
# ---------- 1) Arena: wer faellt aus der Arena?
CX,CY,AR=540,975,478
def sim_arena(names,seed):
    g=np.random.default_rng(seed); n=len(names); r=66 if n>8 else 74
    P=np.array([[CX+math.cos(i/n*6.283)*300,CY+math.sin(i/n*6.283)*300] for i in range(n)]); an=g.uniform(0,6.283,n); V=np.stack([np.cos(an),np.sin(an)],1)*520
    alive=[True]*n; gap0=g.uniform(0,6.283); frames=[]; outs=[]; hits=[]; walls=[]; f=0; win=None; dt=1/FPS
    while f<FPS*30:
        t=f*dt; gap=(gap0+t*(1.35+t*.02))%6.283; half=0 if t<1.2 else min(.95,.20+.026*(t-1.2))
        idx=[i for i in range(n) if alive[i]]
        for _ in range(2):
            P[idx]+=V[idx]*dt/2
            sub=P[idx]; sv=V[idx]; h=collide(sub,sv,r); P[idx]=sub; V[idx]=sv
            for v,i,j in h:
                if v>260: m_=(sub[i]+sub[j])/2; hits.append((t,m_[0],m_[1],v))
            for i in idx:
                if not alive[i]: continue
                d=P[i]-(CX,CY); L=math.hypot(*d)
                if L>AR-r:
                    a=math.atan2(d[1],d[0]); da=abs((a-gap+math.pi)%6.283-math.pi)
                    if da<half and sum(alive)>1:
                        if L>AR+r*.35: alive[i]=False; outs.append((t,i,P[i].copy()))
                    else:
                        u=d/L; vn=float(np.dot(V[i],u))
                        if vn>0:
                            if vn>240: walls.append((t,math.atan2(u[1],u[0]),i,vn))
                            V[i]-=2*vn*u; j=g.uniform(-.28,.28); c_,s_=math.cos(j),math.sin(j); V[i]=np.array([c_*V[i][0]-s_*V[i][1],s_*V[i][0]+c_*V[i][1]])
                        P[i]=(CX,CY)+u*(AR-r)
        for i in idx:
            sp=math.hypot(*V[i]); tgt=540+min(1,t/18)*300; V[i]*=(1+(tgt/max(sp,1)-1)*.08)
        frames.append((P.copy(),V.copy(),list(alive),gap,half)); f+=1
        if sum(alive)==1: win=alive.index(True); break
    return r,frames,outs,hits,win,walls
def pick_arena(names,seed):
    best=None
    for s in range(seed*1000,seed*1000+160):
        res=sim_arena(names,s); r,fr,outs,hits,win,walls=res
        if win is None: continue
        L=len(fr)/FPS
        if not 15<=L<=21: continue
        ts=[t for t,_,_ in outs]; gaps=np.diff([0]+ts); sc=-max(gaps)*2+min(4,gaps[-1])*2-(ts[0]>3.5)*3+min(3,ts[-1]-ts[-3])
        if best is None or sc>best[0]: best=(sc,res,s)
    return best[1],best[2]
# ---------- K.O.-Zeitlupe (2.1.2027)
KO_F=.3 # Tempo waehrend der Zeitlupe
def ko_zeit(outs):
    """Zeitlupenfenster um jedes Ausscheiden; gibt (Spielzeit aus Videozeit, Videozeit aus Spielzeit, Fenster)"""
    win=[]
    for n_,(to,i,p) in enumerate(outs):
        if to<1.8: continue
        last=n_==len(outs)-1; a,b=to-(.30 if last else .13),to+(.10 if last else .05)
        if win and a<=win[-1][1]: win[-1]=[win[-1][0],max(b,win[-1][1]),i,p]
        else: win.append([a,b,i,p])
    xs=[0.]; ys=[0.] # xs Spielzeit, ys Videozeit
    for a,b,*_ in win:
        xs+=[a,b]; ys+=[ys[-1]+a-xs[-3]]; ys+=[ys[-1]+(b-a)/KO_F]
    xs.append(xs[-1]+100); ys.append(ys[-1]+100)
    return (lambda t:float(np.interp(t,ys,xs))),(lambda s_:float(np.interp(s_,xs,ys))),win
def arena(k,cfg,stills=False):
    names=cfg['names']; (r,fr,outs,hits,win,walls),seed=pick_arena(names,cfg['seed']); L=len(fr)/FPS; st_,vt,fenster=ko_zeit(outs); LV=vt(L); dur=LV+3.4; print(k,'seed',seed,'len',round(L,2),'winner',names[win],flush=True)
    bg=backdrop(cfg['bg']); snow=cfg.get('snow',False)
    floor=C.ImageSurface(C.FORMAT_ARGB32,W,H); c0=C.Context(floor)
    sprite(c0,soft(1400,(0,0,0),.95),CX,CY+90,1)
    for i in range(36,0,-3): c0.new_path(); c0.arc(CX,CY+i,AR+14,0,7); c0.set_source_rgb(*mix((.02,.03,.07),(.20,.15,.08),1-i/36)); c0.fill()
    g=C.RadialGradient(CX-80,CY-140,40,CX,CY,AR+20); g.add_color_stop_rgb(0,.17,.24,.44); g.add_color_stop_rgb(.7,.07,.10,.22); g.add_color_stop_rgb(1,.03,.04,.11); c0.new_path(); c0.arc(CX,CY,AR+10,0,7); c0.set_source(g); c0.fill()
    for q in (140,270,400): c0.new_path(); c0.arc(CX,CY,q,0,7); c0.set_source_rgba(1,.85,.45,.09); c0.set_line_width(3); c0.stroke()
    for i in range(12): a=i*math.pi/6; c0.move_to(CX+math.cos(a)*140,CY+math.sin(a)*140); c0.line_to(CX+math.cos(a)*400,CY+math.sin(a)*400); c0.set_source_rgba(1,.85,.45,.05); c0.set_line_width(3); c0.stroke()
    ev=[(0,'boom',.8),(0,'whoosh',.8),(1.2,'whoosh',.6)]; last=-1
    for t,*_ in hits:
        if vt(t)-last>.09: ev.append((vt(t),'clack',.7)); last=vt(t)
    for a,*_ in fenster: ev.append((max(0,vt(a)-.1),'whoosh',.9))
    for n_,(t,i,p) in enumerate(outs): ev+=[(vt(t),'shatter',1),(vt(t),'boom',.55+.05*n_)]
    ev+=[(LV,'fanfare',1),(LV,'ding',.6)]
    duel=outs[-2][0] if len(outs)>1 else L; DV=vt(duel)
    if LV-DV>.6: ev+=[(DV+.15,'whoosh',1),(DV+.35,'boom',.9)]+[(DV+.6+i*.55,'tick',1.3) for i in range(int((LV-DV-.6)/.55))]
    def draw(c,t):
        s_=st_(t); x_=min(len(fr)-1,s_*FPS); f=int(x_); g_=min(len(fr)-1,f+1); u_=x_-f
        P,V,alive,gap,half=fr[f]; P=P*(1-u_)+fr[g_][0]*u_; left=sum(alive)
        sh=sum(max(0,1-(s_-to)/.3) for to,_,_ in outs if 0<=s_-to<.3)
        if t>=LV: sh=0
        ko=next((w for w in fenster if vt(w[0])<=t<vt(w[1])+.25),None); kq=0
        if ko and t<LV+.1: kq=ease((t-vt(ko[0]))/.22)*(1-ease((t-vt(ko[1]))/.25))
        c.set_source_surface(bg,0,0); c.paint(); ambient(c,t,snow)
        dx,dy=16*sh*math.sin(t*95),16*sh*math.cos(t*83); c.save(); c.translate(dx,dy)
        if kq: # Kamera faehrt an die Luecke
            kx,ky=np.clip(ko[3],(160,560),(W-160,1390)); z=1+.24*kq; c.translate(kx,ky); c.scale(z,z); c.translate(-kx,-ky)
        dq=ease((t-DV)/.6) if DV<=t<LV else 0
        if dq: # Licht aus, Kamera naeher ran
            c.set_source_rgba(.01,0,.05,.55*dq); c.paint(); z=1+.05*dq; c.translate(CX,CY); c.scale(z,z); c.translate(-CX,-CY)
        c.set_source_surface(floor,0,0); c.paint()
        if dq: sprite(c,soft(1100,(1,.25,.15),.45),CX,CY,1,dq*(.6+.4*math.sin(t*9)))
        a0,a1=gap+half,gap-half+6.283
        final=left<=3; col=mix(GOLD,(1,.28,.18),.5+.5*math.sin(t*9)) if final else GOLD
        for w_,cl,off in ((34,(.30,.20,.06),14),(34,mix(col,(0,0,0),.35),6),(26,col,0),(6,mix(col,WHITE,.65),-6)):
            c.new_path(); c.arc(CX,CY+off,AR+22,a0,a1); c.set_source_rgb(*cl); c.set_line_width(w_); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
        if half>0:
            for a in (a0,a1): sprite(c,soft(120,(1,.35,.2),1),CX+math.cos(a)*(AR+22),CY+math.sin(a)*(AR+22),1)
        for to,a_,i,v in walls: # die Bande leuchtet, wo eine Kugel aufschlaegt
            q=(s_-to)/.35
            if 0<=q<1:
                cl=F[names[i]][1]; sp_=.10+.22*q; c.set_line_cap(C.LINE_CAP_ROUND)
                for w_,col_,al in ((52,cl,.45),(22,mix(cl,WHITE,.55),.95)):
                    c.new_path(); c.arc(CX,CY,AR+22,a_-sp_,a_+sp_); c.set_source_rgba(*col_,al*(1-q)); c.set_line_width(w_*(1-q*.6)); c.stroke()
                sprite(c,soft(210,mix(cl,WHITE,.3),1),CX+math.cos(a_)*(AR+10),CY+math.sin(a_)*(AR+10),.6+q,(1-q)**2)
        order=sorted([i for i in range(len(names)) if alive[i]],key=lambda i:P[i][1])
        for i in order:
            col_=F[names[i]][1]
            for q in (10,7,4):
                if f>=q: p=fr[f-q][0][i]; c.new_path(); c.arc(p[0],p[1],r*(1-q*.045),0,7); c.set_source_rgba(*col_,.10); c.fill()
        for i in order: draw_ball(c,names[i],P[i][0],P[i][1],r,*V[i])
        for i in order: label(c,F[names[i]][0],P[i][0],P[i][1]+r+24)
        if kq: # Zielring um die Kugel, die gleich fliegt
            i=ko[2]
            if alive[i]:
                x,y=P[i]; rr_=r+16+7*math.sin(t*18)
                sprite(c,soft(330,(1,.2,.12),.9),x,y,1,kq*.7); c.new_path(); c.arc(x,y,rr_,0,7); c.set_source_rgba(1,.25,.16,kq); c.set_line_width(9); c.stroke()
                for q_ in range(4):
                    a=t*2+q_*math.pi/2; c.move_to(x+math.cos(a)*(rr_-8),y+math.sin(a)*(rr_-8)); c.line_to(x+math.cos(a)*(rr_+24),y+math.sin(a)*(rr_+24)); c.set_source_rgba(1,1,1,kq); c.set_line_width(8); c.stroke()
                draw_ball(c,names[i],x,y,r,*V[i]); label(c,F[names[i]][0],x,y+r+24)
        sparks(c,hits,s_)
        for n_,(to,i,p) in enumerate(outs):
            q=s_-to
            if 0<=q<1.1:
                d=p-(CX,CY); u=d/np.linalg.norm(d); pos=np.array([CX,CY])+u*(AR+30)
                pos=np.clip(pos,(70,420),(W-70,1520)); burst(c,pos[0],pos[1],F[names[i]][1],q,n_+3)
                if q<.8: fp=p+u*260*q+np.array([0,900*q*q]); draw_ball(c,names[i],fp[0],fp[1],r,z=max(.05,1-q*1.25),shadow=False,a=max(0,1-q*1.2))
        c.restore()
        if kq: # roter Rand und K.O.-Stempel
            g=C.RadialGradient(W/2,CY,430,W/2,CY,1150); g.add_color_stop_rgba(0,.6,0,0,0); g.add_color_stop_rgba(1,.75,.02,.02,.55*kq); c.set_source(g); c.paint()
        for to,i,p in outs:
            q=t-vt(to)
            if to>=1.8 and 0<=q<.6:
                z=1+1.6*max(0,1-q/.14)**2; al=min(1,q/.05)*min(1,(.6-q)/.15); kx=W/2; ky=CY-230 if p[1]>CY-60 else CY+250
                c.save(); c.translate(kx,ky); c.rotate(-.13); c.scale(z,z); c.push_group(); text(c,'K.O.!',0,60,190,(1,.24,.16),outline=24); c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()
        recent=[(to,i) for to,i,_ in outs if 0<=t-vt(to)<1.3]
        sub=cfg['sub'] if t<2.6 else (f'Only {left} left!' if left<=3 else f'{left} legends left')
        topbar(c,cfg['title'],sub,t,(1,.45,.35) if left<=3 else GOLD)
        if t<1.6:
            p=back(t/.25); a=max(0,min(1,(1.6-t)/.25)); c.save(); c.translate(W/2,CY); c.scale(p or .01,p or .01); rr(c,-390,-66,780,132,66); c.set_source_rgba(*GOLD,a); c.fill(); text(c,'PICK ONE NOW!',0,22,62,(.05,.06,.14),False,a); c.restore()
        if DV+.15<=t<LV:
            a_,b_=[i for i in range(len(names)) if i not in [j for to,j,_ in outs[:len(names)-2]]][:2]; versus(c,names[a_],names[b_],t-DV-.15)
        if recent and not (DV+.15<=t<LV):
            to,i=recent[-1]; p=back((t-to)/.25); c.save(); c.translate(W/2,1575); c.scale(max(.01,p),max(.01,p)); text(c,F[names[i]][0]+' is OUT!',0,0,66,(1,.42,.34),maxw=900,outline=12); c.restore()
        # Graeber: ausgeschiedene Kugeln grau
        done=[] if DV+.15<=t<LV else [i for to,i,_ in outs if to<=s_]
        x0=W/2-(len(done)-1)*45
        for q,i in enumerate(done):
            x=x0+q*90; draw_ball(c,names[i],x,1662,39,shadow=False,a=.45); c.move_to(x-20,1642); c.line_to(x+20,1682); c.move_to(x+20,1642); c.line_to(x-20,1682); c.set_source_rgb(1,.3,.25); c.set_line_width(8); c.stroke()
        winner(c,names[win],t-LV-.1)
    output(k,dur,draw,ev,cfg['music'],stills and [0.2,vt(fenster[1][0])+.25,vt(outs[3][0])+.12,vt(outs[-2][0])+.9,vt(outs[-1][0])-.2,LV+1.8])
    print(k,'Dauer',round(dur,2),flush=True)
# ---------- 2) Hindernislauf mit Kamera
TX0,TX1=70,1010
SLOW_S,SLOW_F=.8,.34 # die letzten 0,8 s des Rennens laufen in Zeitlupe
def course(seed):
    g=np.random.default_rng(seed); segs=[]; pegs=[]; spin=[]; y=900
    mid=['ramps','spin','bars']; g.shuffle(mid); order=['pegs']+mid[:2]+['funnel']
    zones=[]
    for kind in order:
        zones.append((y,kind))
        if kind=='pegs':
            for row in range(5):
                for i in range(6 if row%2==0 else 5): pegs.append((TX0+90+i*152+(76 if row%2 else 0),y+row*150))
            y+=5*150+160
        elif kind=='ramps':
            for i in range(4):
                if i%2==0: segs.append((TX0,y,TX1-250,y+150))
                else: segs.append((TX1,y,TX0+250,y+150))
                y+=330
            y+=80
        elif kind=='spin':
            for i,(x,dy) in enumerate(((300,80),(780,80),(540,440),(280,800),(800,800))): spin.append((x,y+dy,165,(2.4 if i%2 else -2.4),g.uniform(0,3)))
            y+=1090
        elif kind=='bars':
            for i in range(4):
                x=330+420*((i+int(seed))%2); segs.append((x-240,y,x,y+60)); segs.append((x,y+60,x+240,y)) ; y+=330
            y+=60
        else:
            segs+= [(TX0,y,400,y+260),(TX1,y,680,y+260)]; spin.append((540,y+470,130,3.0,0)); y+=700
    return segs,pegs,spin,zones,y+250
def sim_race(names,seed):
    g=np.random.default_rng(seed); segs,pegs,spin,zones,FIN=course(seed); n=len(names); r=48
    P=np.array([[TX0+90+(i%5)*170+g.uniform(-20,20),480+(i//5)*140] for i in range(n)]); V=np.zeros((n,2)); V[:,0]=g.uniform(-120,120,n)
    sg=np.array(segs,float); pg=np.array(pegs,float); dt=1/(FPS*4); frames=[]; hits=[]; finish=[]; lights=[]; lastY=P[:,1].copy()
    def seg_hit(i,x0,y0,x1,y1,half,vs=(0,0),bounce=.55,tag=None):
        ax,ay=x1-x0,y1-y0; u=max(0,min(1,((P[i,0]-x0)*ax+(P[i,1]-y0)*ay)/(ax*ax+ay*ay))); qx,qy=x0+ax*u,y0+ay*u; dx,dy=P[i,0]-qx,P[i,1]-qy; L=math.hypot(dx,dy)
        if L<r+half and L>1e-6:
            nx,ny=dx/L,dy/L; P[i]=(qx+nx*(r+half),qy+ny*(r+half)); vn=(V[i,0]-vs[0])*nx+(V[i,1]-vs[1])*ny
            if vn<0:
                V[i]-=np.array([nx,ny])*vn*(1+bounce)
                if vn<-420: hits.append(len(frames)/FPS)
                if vn<-90: lights.append((len(frames)/FPS,tag,i))
    for f in range(FPS*40):
        for s in range(4):
            tm=(f+s/4)/FPS
            V[:,1]+=2100*dt; V*=1-.35*dt; sp=np.linalg.norm(V,axis=1,keepdims=True); V*=np.minimum(1,1250/np.maximum(sp,1)); P+=V*dt
            collide(P,V,r,.8)
            for i in range(n):
                x,y=P[i]
                if x<TX0+r: P[i,0]=TX0+r; V[i,0]=abs(V[i,0])*.7+20
                if x>TX1-r: P[i,0]=TX1-r; V[i,0]=-abs(V[i,0])*.7-20
                near=np.where((np.abs(pg[:,1]-P[i,1])<r+18)&(np.abs(pg[:,0]-P[i,0])<r+18))[0] if len(pg) else []
                for j in near: seg_hit(i,pg[j,0],pg[j,1],pg[j,0]+.01,pg[j,1],16,bounce=.7,tag=('p',int(j)))
                for j in np.where((np.minimum(sg[:,1],sg[:,3])-70<P[i,1])&(np.maximum(sg[:,1],sg[:,3])+70>P[i,1]))[0]: seg_hit(i,*sg[j],14,bounce=.35,tag=('s',int(j)))
                for k_,(cx,cy,ln,w,ph) in enumerate(spin):
                    if abs(P[i,1]-cy)<ln+r+20:
                        a=ph+w*tm
                        for q in (0,math.pi/2):
                            ex,ey=math.cos(a+q)*ln,math.sin(a+q)*ln; rx,ry=P[i,0]-cx,P[i,1]-cy
                            seg_hit(i,cx-ex,cy-ey,cx+ex,cy+ey,14,(-w*ry*.8,w*rx*.8),.4,('r',k_))
        if f%30==29:
            for i in range(n):
                if P[i,1]-lastY[i]<40 and i not in finish: V[i]+=(g.uniform(-600,600),-g.uniform(200,600))
            lastY[:]=P[:,1]
        for i in range(n):
            if P[i,1]>FIN and i not in finish: finish.append(i)
        frames.append((P.copy(),V.copy()))
        if finish: break
    return r,frames,hits,(finish[0] if finish else None),segs,pegs,spin,zones,FIN,lights
def pick_race(names,seed):
    best=None; found=0
    for s in range(seed*1000,seed*1000+60):
        res=sim_race(names,s); fr=res[1]; win=res[3]
        if win is None: continue
        L=len(fr)/FPS
        if not 14<=L<=21: continue
        lead=[int(np.argmax(p[:,1])) for p,_ in fr[::15]]; ch=sum(a!=b for a,b in zip(lead,lead[1:]))
        y=sorted(fr[-1][0][:,1]); close=y[-1]-y[-2]; sc=ch-close/120
        if best is None or sc>best[0]: best=(sc,res,s)
        found+=1
        if found>=10: break
    return best[1],best[2]
def race(k,cfg,stills=False):
    names=cfg['names']; (r,fr,hits,win,segs,pegs,spin,zones,FIN,lights),seed=pick_race(names,cfg['seed']); L=len(fr)/FPS
    S0=L-SLOW_S; vt=lambda s_:s_ if s_<S0 else S0+(s_-S0)/SLOW_F; st_=lambda t:t if t<S0 else min(L,S0+(t-S0)*SLOW_F)
    LV=vt(L); dur=LV+3.4; yy=np.sort(fr[-1][0][:,1]); knapp=yy[-1]-yy[-2]<130; print(k,'seed',seed,'len',round(L,2),'winner',names[win],flush=True)
    bg=backdrop(cfg['bg']); snow=cfg.get('snow',False); cam=[]; y=0
    for P,V in fr:
        lead=np.sort(P[:,1]); tgt=lead[-1]*.7+lead[-2]*.3-1000; tgt=max(0,tgt); y+=(tgt-y)*.09; cam.append(y)
    ev=[(0,'boom',.8),(0,'whoosh',.8)]; last=-1
    for t in hits:
        if vt(t)-last>.08: ev.append((vt(t),'clack',.8)); last=vt(t)
    ev+=[(S0-1.5+i*.5,'tick',1.2) for i in range(3)]+[(S0,'whoosh',1),(S0+.1,'boom',.7)]+[(S0+.45+i*.5,'tick',1.4) for i in range(int((LV-S0-.5)/.5))]+[(LV,'fanfare',1),(LV,'boom',.9)]
    def beam(c,x0,y0,x1,y1,col,w=28,glut=0):
        c.set_line_cap(C.LINE_CAP_ROUND)
        if glut>0: # Leuchtschein in der Farbe der Kugel
            for ww,a in ((w+62,.10),(w+36,.20),(w+16,.34)):
                c.move_to(x0,y0); c.line_to(x1,y1); c.set_source_rgba(*col,a*glut); c.set_line_width(ww); c.stroke()
        for dx,dy,ww,cl,a in ((12,26,w+6,(0,0,0),.40),(0,8,w,mix(col,(0,0,0),.55),1),(0,0,w,col,1),(-2,-6,w*.28,mix(col,WHITE,.65),1)):
            c.move_to(x0+dx,y0+dy); c.line_to(x1+dx,y1+dy); c.set_source_rgba(*cl,a); c.set_line_width(ww); c.stroke()
    def licht(an,tag,s_,aus):
        """Farbe und Helligkeit: unberuehrt stumpf, beim Aufprall grell, danach bleibt die Farbe der Kugel"""
        if tag not in an: return aus,0
        to,i=an[tag]; q=max(0,1-(s_-to)/.55); col=F[names[i]][1]
        return mix(mix(aus,col,.72),mix(col,WHITE,.35),q),.22+.78*q
    def draw(c,t):
        s_=st_(t); x_=min(len(fr)-1,s_*FPS); f=int(x_); g_=min(len(fr)-1,f+1); u_=x_-f
        P=fr[f][0]*(1-u_)+fr[g_][0]*u_; V=fr[f][1]; cy=cam[f]*(1-u_)+cam[g_]*u_
        an={}
        for to,tag,i in lights:
            if to>s_: break
            an[tag]=(to,i)
        c.set_source_surface(bg,0,0); c.paint()
        zq=ease((t-S0)/.6) if t>=S0 else 0
        if t>=LV: zq*=max(0,1-ease((t-LV)/.4))
        c.save()
        if zq: zx,zy=W/2,FIN-cy; c.translate(zx,zy); c.scale(1+.14*zq,1+.14*zq); c.translate(-zx,-zy)
        c.rectangle(TX0-16,-200,TX1-TX0+32,H+400); c.set_source_rgba(.02,.04,.11,.72); c.fill()
        for i in range(-1,8):
            yy_=i*320-(cy*.5)%320; c.move_to(TX0,yy_); c.line_to(W/2,yy_+130); c.line_to(TX1,yy_); c.set_source_rgba(.45,.62,1,.07); c.set_line_width(46); c.stroke()
        ambient(c,t,snow)
        for x in (TX0-16,TX1+16):
            for ww,cl in ((30,(.35,.24,.07)),(18,GOLD),(5,(1,.95,.75))): c.move_to(x,-200); c.line_to(x,H+200); c.set_source_rgb(*cl); c.set_line_width(ww); c.stroke()
        c.translate(0,-cy); vis=lambda y,m=360: cy-m<y<cy+H+m
        for j,(x0,y0,x1,y1) in enumerate(segs):
            if vis(y0):
                col,gl=licht(an,('s',j),s_,(.30,.38,.58)); beam(c,x0,y0,x1,y1,col,glut=gl)
        for j,(x,y) in enumerate(pegs):
            if not vis(y): continue
            col,gl=licht(an,('p',j),s_,(.34,.42,.62)); q=max(0,1-(s_-an[('p',j)][0])/.3) if ('p',j) in an else 0; rp=18*(1+.45*q)
            sprite(c,soft(80,(0,0,0),.7),x+8,y+16)
            if gl: sprite(c,soft(170,col,1),x,y,.6+.5*q,gl)
            c.new_path(); c.arc(x,y,rp,0,7); g=C.RadialGradient(x-6,y-7,2,x,y,rp+1); g.add_color_stop_rgb(0,*mix(col,WHITE,.9)); g.add_color_stop_rgb(1,*col); c.set_source(g); c.fill()
            if q: c.new_path(); c.arc(x,y,rp+10+46*(1-q),0,7); c.set_source_rgba(*mix(col,WHITE,.4),q); c.set_line_width(6*q+1); c.stroke()
        for j,(x,y,ln,w,ph) in enumerate(spin):
            if vis(y):
                a=ph+w*s_; col,gl=licht(an,('r',j),s_,(.30,.38,.58))
                for q in (0,math.pi/2): beam(c,x-math.cos(a+q)*ln,y-math.sin(a+q)*ln,x+math.cos(a+q)*ln,y+math.sin(a+q)*ln,col,glut=gl)
                c.new_path(); c.arc(x,y,30,0,7); c.set_source_rgb(*GOLD); c.fill()
        if vis(FIN):
            if zq: sprite(c,soft(1000,GOLD,.6),W/2,FIN,1,zq*(.6+.4*math.sin(t*10)))
            for i in range(20):
                for j in range(2): c.rectangle(TX0+i*47,FIN+j*40,47,40); c.set_source_rgb(*(GOLD if (i+j)%2 else (.08,.08,.12))); c.fill()
            text(c,'FINISH',W/2,FIN+180,100,GOLD,outline=12)
        lead=int(np.argmax(P[:,1]))
        order=sorted(range(len(names)),key=lambda i:P[i,1])
        for i in order:
            for q in (9,6,3):
                if f>=q: p=fr[f-q][0][i]; c.new_path(); c.arc(p[0],p[1],r*(1-q*.05),0,7); c.set_source_rgba(*F[names[i]][1],.16); c.fill()
        sprite(c,soft(230,GOLD,.8),P[lead,0],P[lead,1])
        for i in order: draw_ball(c,names[i],P[i,0],P[i,1],r,*V[i])
        for i in order: label(c,F[names[i]][0],P[i,0],P[i,1]+r+24,28)
        x,y=P[lead]; c.move_to(x-30,y-r-52); c.line_to(x-30,y-r-18); c.line_to(x+30,y-r-18); c.line_to(x+30,y-r-52); c.line_to(x+14,y-r-36); c.line_to(x,y-r-60); c.line_to(x-14,y-r-36); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(.15,.08,0); c.set_line_width(3); c.stroke()
        c.restore()
        prog=np.clip(P[:,1]/FIN,0,1)
        topbar(c,cfg['title'],cfg['sub'] if t<3 else f'{F[names[lead]][0]} leads!',t)
        rr(c,110,345,860,16,8); c.set_source_rgba(1,1,1,.3); c.fill()
        for i in sorted(range(len(names)),key=lambda i:prog[i]): draw_ball(c,names[i],120+840*prog[i],353,25,shadow=False)
        if t<1.4:
            p=back(t/.25); a=max(0,min(1,(1.4-t)/.25)); c.save(); c.translate(W/2,1150); c.scale(p or .01,p or .01); rr(c,-390,-66,780,132,66); c.set_source_rgba(*GOLD,a); c.fill(); text(c,'PICK ONE NOW!',0,22,62,(.05,.06,.14),False,a); c.restore()
        if S0+.15<=t<LV:
            p=back((t-S0-.15)/.3); c.save(); c.translate(W/2,470); c.scale(max(.01,p),max(.01,p)); text(c,'PHOTO FINISH!' if knapp else 'FINAL METERS!',0,0,76,GOLD,maxw=940,outline=14); c.restore()
        if t>=LV: burst(c,W/2,1100,F[names[win]][1],t-LV,2,70,1.3)
        winner(c,names[win],t-LV-.25,'WINS THE RACE!','Who should race next?')
    output(k,dur,draw,ev,cfg['music'],stills and [0.2,3,S0*.55,S0-.4,S0+1.2,LV+2])
# ---------- 3) Landkampf: Kugeln erobern das Feld
NX,NY,CS=16,18,60; GX,GY=(W-NX*CS)//2,385
def sim_land(names,seed,T=19.0):
    g=np.random.default_rng(seed); n=len(names); r=50
    own=np.zeros((NY,NX),int)
    for y in range(NY):
        for x in range(NX): own[y,x]=(x>=NX//2)+2*(y>=NY//2)
    W_,H_=NX*CS,NY*CS; P=np.array([[W_*(.25+.5*(i%2)),H_*(.25+.5*(i//2))] for i in range(n)])
    an=g.uniform(.5,1.07,n)+g.integers(0,4,n)*math.pi/2; V=np.stack([np.cos(an),np.sin(an)],1)*760
    frames=[]; flips=[]; dt=1/(FPS*3); ch=np.full((NY,NX),-9.0)
    for f in range(int(T*FPS)):
        t=f/FPS
        for s in range(3):
            P+=V*dt
            for i in range(n):
                for ax,hi in ((0,W_),(1,H_)):
                    if P[i,ax]<r*.6: P[i,ax]=r*.6; V[i,ax]=abs(V[i,ax])
                    if P[i,ax]>hi-r*.6: P[i,ax]=hi-r*.6; V[i,ax]=-abs(V[i,ax])
                for k_ in range(8):
                    a=k_*math.pi/4; qx,qy=P[i,0]+math.cos(a)*r*.8,P[i,1]+math.sin(a)*r*.8; cx,cy=int(qx//CS),int(qy//CS)
                    if 0<=cx<NX and 0<=cy<NY and own[cy,cx]!=i:
                        for bx,by in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
                            if 0<=cx+bx<NX and 0<=cy+by<NY and own[cy+by,cx+bx]!=i: own[cy+by,cx+bx]=i; ch[cy+by,cx+bx]=t
                        flips.append((t,i))
                        if abs(math.cos(a))>abs(math.sin(a)): V[i,0]=-abs(V[i,0])*np.sign(math.cos(a))
                        else: V[i,1]=-abs(V[i,1])*np.sign(math.sin(a))
                        j_=g.uniform(-.12,.12); c_,s_=math.cos(j_),math.sin(j_); V[i]=np.array([c_*V[i,0]-s_*V[i,1],s_*V[i,0]+c_*V[i,1]])
                        break
            collide(P,V,r*.8,1)
        sp=np.linalg.norm(V,axis=1,keepdims=True); V*=(760+t*22)/np.maximum(sp,1)
        frames.append((P.copy(),V.copy(),own.copy(),ch.copy()))
    return r,frames,flips
def pick_land(names,seed):
    best=None
    for s in range(seed*1000,seed*1000+16):
        r,fr,flips=sim_land(names,s); cn=np.array([np.bincount(o.ravel(),minlength=4) for _,_,o,_ in fr[::6]])
        lead=cn.argmax(1); final=np.sort(cn[-1])
        sc=int(np.sum(np.diff(lead)!=0))+int(final[-1]-final[0])//12+ (10 if 2<=final[-1]-final[-2]<=25 else 0)+(8 if lead[len(lead)*2//3]!=lead[-1] else 0)
        if final[-1]==final[-2]: continue
        if best is None or sc>best[0]: best=(sc,(r,fr,flips),s)
    return best[1],best[2]
def crown(c,x,y,s=1.0):
    """goldene Krone ueber dem Fuehrenden"""
    c.save(); c.translate(x,y); c.scale(s,s)
    c.move_to(-34,0); c.line_to(-42,-44); c.line_to(-18,-22); c.line_to(0,-56); c.line_to(18,-22); c.line_to(42,-44); c.line_to(34,0); c.close_path()
    g=C.LinearGradient(0,-56,0,0); g.add_color_stop_rgb(0,1,.95,.62); g.add_color_stop_rgb(1,.93,.62,.10); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.22,.12,0); c.set_line_width(5); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    for px,py in ((-42,-46),(0,-58),(42,-46)): c.new_path(); c.arc(px,py,7,0,7); c.set_source_rgb(1,.36,.30); c.fill()
    c.restore()
def captures(fr):
    """je Eroberung: (Zeit, Mitte x, Mitte y, neuer Besitzer, alter Besitzer)"""
    out=[]
    for f in range(1,len(fr)):
        a,b=fr[f-1][2],fr[f][2]; dif=a!=b
        if not dif.any(): continue
        for o in np.unique(b[dif]):
            ys,xs=np.nonzero(dif&(b==o)); out.append((f/FPS,GX+(xs.mean()+.5)*CS,GY+(ys.mean()+.5)*CS,int(o),int(np.bincount(a[ys,xs]).argmax())))
    return out
def borders(c,own,cols):
    """leuchtende Grenzen: jedes Reich hat einen klaren Rand"""
    seg=[]
    for y in range(NY):
        for x in range(NX):
            if x+1<NX and own[y,x]!=own[y,x+1]: seg.append((GX+(x+1)*CS,GY+y*CS,GX+(x+1)*CS,GY+(y+1)*CS))
            if y+1<NY and own[y,x]!=own[y+1,x]: seg.append((GX+x*CS,GY+(y+1)*CS,GX+(x+1)*CS,GY+(y+1)*CS))
    c.set_line_cap(C.LINE_CAP_ROUND)
    for w_,col,al,dy in ((20,(0,0,0),.30,6),(22,(1,.86,.45),.22,0),(9,(.20,.10,0),.85,0),(5,(1,.97,.86),1,0)):
        for x0,y0,x1,y1 in seg: c.move_to(x0,y0+dy); c.line_to(x1,y1+dy)
        c.set_source_rgba(*col,al); c.set_line_width(w_); c.stroke()
def land(k,cfg,stills=False):
    names=cfg['names']; (r,fr,flips),seed=pick_land(names,cfg['seed']); L=len(fr)/FPS; dur=L+3.6
    final=np.bincount(fr[-1][2].ravel(),minlength=4); win=int(final.argmax()); print(k,'seed',seed,'winner',names[win],final,flush=True)
    bg=backdrop(cfg['bg']); snow=cfg.get('snow',False); cols=[F[n][1] for n in names]
    def tile(col,h):
        s=C.ImageSurface(C.FORMAT_ARGB32,CS,CS+14); c=C.Context(s); base=mix(col,(0,0,0),.18)
        rr(c,1,h,CS-2,CS-2+13-h,9); c.set_source_rgb(*mix(col,(0,0,0),.62)); c.fill(); rr(c,1,1,CS-2,CS-2,9) if h==0 else rr(c,1,h,CS-2,CS-2,9)
        g=C.LinearGradient(0,0,CS,CS); g.add_color_stop_rgb(0,*mix(base,WHITE,.20)); g.add_color_stop_rgb(1,*mix(base,(0,0,0),.20)); c.set_source(g); c.fill(); return s
    tiles=[tile(c_,3) for c_ in cols]; hi=[tile(mix(c_,WHITE,.65),0) for c_ in cols]
    caps=captures(fr)
    # Fuehrungswechsel (frueheste nach 1,8 s, hoechstens alle 2,2 s, mit 2 Feldern Vorsprung)
    leads=[]; cur=-1; lt=-9
    for f_,fd in enumerate(fr):
        cn_=np.bincount(fd[2].ravel(),minlength=4); o=int(cn_.argmax()); tt=f_/FPS
        if o!=cur and (cur<0 or cn_[o]>=cn_[cur]+2) and tt>1.8 and tt-lt>2.2 and tt<L-1:
            leads.append((tt,o)); cur=o; lt=tt
    ev=[(0,'boom',.8),(0,'whoosh',.8)]; last=-1
    for t,i in flips:
        if t-last>.11: ev.append((t,'clack',.55)); last=t
    ev+=[(L-5+i,'tick',1.4) for i in range(5)]+[(L,'fanfare',1),(L,'boom',.9)]+[(tt,'ding',.45) for tt,_ in leads]
    def draw(c,t):
        f=min(len(fr)-1,int(t*FPS)); P,V,own,ch=fr[f]; now=min(t,L)
        c.set_source_surface(bg,0,0); c.paint(); ambient(c,t,snow)
        sprite(c,soft(1500,(0,0,0),.9),W/2,GY+NY*CS/2+60)
        rr(c,GX-18,GY-16,NX*CS+36,NY*CS+46,26); c.set_source_rgb(.30,.21,.06); c.fill(); rr(c,GX-18,GY-16,NX*CS+36,NY*CS+32,26); c.set_source_rgb(*GOLD); c.fill(); rr(c,GX-6,GY-4,NX*CS+12,NY*CS+18,14); c.set_source_rgb(.02,.03,.08); c.fill()
        pop=[]
        for y in range(NY):
            for x in range(NX):
                o=own[y,x]; age=now-ch[y,x]
                if age<.34: pop.append((age,x,y,o))
                c.set_source_surface(tiles[o],GX+x*CS,GY+y*CS); c.paint()
        borders(c,own,cols)
        for age,x,y,o in sorted(pop,reverse=True): # neu erobert: Feld springt hoch und setzt sich
            h=math.sin(math.pi*min(1,age/.34)); z=1+.26*h; cx_,cy_=GX+(x+.5)*CS,GY+(y+.5)*CS
            c.save(); c.translate(cx_+6*h,cy_+12*h); rr(c,-CS*z/2,-CS*z/2,CS*z,CS*z,11); c.set_source_rgba(0,0,0,.38*h); c.fill(); c.restore()
            c.save(); c.translate(cx_,cy_-20*h); c.scale(z,z); c.set_source_surface(tiles[o],-CS/2,-CS/2); c.paint()
            rr(c,-CS/2+1,-CS/2+1,CS-2,CS-2,9); c.set_source_rgba(1,1,1,.85*max(0,1-age/.26)); c.fill(); c.restore()
        for n_,(tc,px,py,o,old) in enumerate(caps): # Druckwelle und Splitter
            q=(now-tc)/.42
            if not 0<=q<1 or t>=L: continue
            c.new_path(); c.arc(px,py,30+130*ease(q),0,7); c.set_source_rgba(*mix(cols[o],WHITE,.55),.85*(1-q)); c.set_line_width(13*(1-q)+2); c.stroke()
            g_=np.random.default_rng(n_+7)
            for j in range(9):
                an=g_.uniform(0,6.283); v=g_.uniform(60,190); sz=g_.uniform(7,15)*(1-q*.7)
                c.save(); c.translate(px+math.cos(an)*v*q,py+math.sin(an)*v*q-90*q+190*q*q); c.rotate(an+q*9); c.rectangle(-sz,-sz,2*sz,2*sz)
                c.set_source_rgba(*(cols[old] if j%3 else WHITE),1-q*q); c.fill_preserve(); c.set_source_rgba(0,0,0,.45*(1-q)); c.set_line_width(2); c.stroke(); c.restore()
        left=max(0,L-t)
        if 0<left<=5: # grosser Countdown auf dem Feld, roter Rand
            q=1-(left-int(left)); z=1.5-.5*ease(min(1,q*2.5))
            c.save(); c.translate(W/2,GY+NY*CS/2); c.scale(z,z); c.push_group(); text(c,str(int(math.ceil(left))),0,125,380,WHITE,outline=22); c.pop_group_to_source(); c.paint_with_alpha(.62); c.restore()
            rr(c,GX-10,GY-8,NX*CS+20,NY*CS+24,18); c.set_source_rgba(1,.22,.16,.85*(1-q*.7)); c.set_line_width(14); c.stroke()
        cn=np.bincount(own.ravel(),minlength=4); lead=int(cn.argmax())
        for i in range(4):
            for q in (9,6,3):
                if f>=q: p=fr[f-q][0][i]; c.new_path(); c.arc(GX+p[0],GY+p[1],r*(1-q*.05),0,7); c.set_source_rgba(1,1,1,.13); c.fill()
        for i in sorted(range(4),key=lambda i:P[i,1]): draw_ball(c,names[i],GX+P[i,0],GY+P[i,1],r,*V[i])
        for i in range(4): label(c,F[names[i]][0],min(max(GX+P[i,0],130),W-130),GY+P[i,1]+r+22,28)
        past=[(tt,o) for tt,o in leads if tt<=t]
        if 1.8<t<L: # die Krone sitzt immer auf dem, der gerade vorne liegt
            crown(c,GX+P[lead,0],GY+P[lead,1]-r-4+5*math.sin(t*5),max(.01,back((t-1.8)/.3))*1.05)
        if past and t<L:
            tt,o=past[-1]; q=t-tt
            if q<1.2 and left>5 and o==lead: # Banner beim Fuehrungswechsel
                p_=max(.01,back(q/.25)); c.save(); c.translate(W/2,GY+92); c.scale(p_,p_); al=min(1,(1.2-q)/.2)
                s_=f'{F[names[o]][0]} takes the lead!'; w_=min(900,tw(c,s_,52,False)+80)
                rr(c,-w_/2,-50,w_,100,50); c.set_source_rgba(.02,.03,.09,.92*al); c.fill_preserve(); c.set_source_rgba(*cols[o],al); c.set_line_width(8); c.stroke(); text(c,s_,0,18,52,WHITE,False,al,maxw=840); c.restore()
        topbar(c,cfg['title'],cfg['sub'] if t<3 else (f'{int(math.ceil(left))} second{"s" if left>1 else ""} left!' if 0<left<=6 else f'{F[names[lead]][0]} is ahead'),t,(1,.45,.35) if left<=6 else GOLD)
        y0=GY+NY*CS+58; x=GX
        rr(c,GX,y0,NX*CS,40,20); c.save(); c.clip()
        for i in range(4): w_=NX*CS*cn[i]/(NX*NY); c.rectangle(x,y0,w_+1,40); c.set_source_rgb(*cols[i]); c.fill(); x+=w_
        c.restore()
        for i in range(4):
            x=GX+NX*CS*(i+.5)/4; z=1.12 if i==lead else 1; draw_ball(c,names[i],x,y0+130,int(58*z),shadow=True); text(c,f'{round(100*cn[i]/(NX*NY))}%',x,y0+260,62 if i==lead else 50,GOLD if i==lead else WHITE,False,outline=10); label(c,F[names[i]][0],x,y0+305,28)
        if t<1.4:
            p=back(t/.25); a=max(0,min(1,(1.4-t)/.25)); c.save(); c.translate(W/2,GY+NY*CS/2); c.scale(p or .01,p or .01); rr(c,-390,-66,780,132,66); c.set_source_rgba(*GOLD,a); c.fill(); text(c,'PICK YOUR RULER!',0,22,58,(.05,.06,.14),False,a); c.restore()
        winner(c,names[win],t-L-.35,f'rules {round(100*final[win]/(NX*NY))}% of the map','Did your ruler win?')
    output(k,dur,draw,ev,cfg['music'],stills and [0.2,4,L*.6,L-.7,L+2])
ALL10=['napoleon','caesar','cleopatra','genghis','mozart','vangogh','elizabeth','columbus','beethoven','shakespeare']
def A(x,y): return f'GL Musik {x} {y}.mp3'
CFG=dict(
 a1=(arena,dict(names=['napoleon','caesar','cleopatra','genghis','mozart','davinci','elizabeth','columbus','beethoven','vangogh'],seed=3,title='Christmas Arena',sub='Fall out = no presents!',bg='aurora',snow=True,music=A('2 Arena','A'))),
 l1=(land,dict(names=['napoleon','genghis','caesar','cleopatra'],seed=5,title='Who rules the world?',sub='Pick your ruler now!',bg='karte',music=A('4 Landkampf','A'))),
 p1=(race,dict(names=['davinci','napoleon','cleopatra','genghis','mozart','shakespeare','elizabeth','columbus','vangogh','beethoven'],seed=7,title='The Death Drop',sub='10 legends, 1 finish line',bg='vulkan',music=A('3 Hindernislauf','A'))),
 a2=(arena,dict(names=['genghis','caesar','napoleon','elizabeth','cleopatra','columbus','davinci','shakespeare'],seed=11,title='Rulers Arena',sub='Who survives the gap?',bg='wikinger',music=A('2 Arena','B'))),
 l2=(land,dict(names=['mozart','beethoven','davinci','shakespeare'],seed=13,title='Genius War',sub='Who takes the most land?',bg='ballon',music=A('4 Landkampf','B'))),
 p2=(race,dict(names=['caesar','cleopatra','napoleon','davinci','genghis','elizabeth','mozart','vangogh','beethoven','shakespeare'],seed=17,title='Race Through Time',sub='Only first place counts',bg='wasserfall',music=A('3 Hindernislauf','B'))),
 p3=(race,dict(names=['caesar','napoleon','cleopatra','genghis','mozart','shakespeare','elizabeth','columbus','vangogh','davinci'],seed=29,title='Light It Up!',sub='First to the finish wins',bg='vulkan',music=A('3 Hindernislauf','A'))),
 a3=(arena,dict(names=ALL10,seed=19,title="New Year's Arena",sub='Who makes it to 2027?',bg='stadt',music=A('2 Arena','A'))),
 l4=(land,dict(names=['napoleon','genghis','beethoven','elizabeth'],seed=31,title='Napoleon vs Genghis Khan',sub='Who takes the map?',bg='karte',music=A('4 Landkampf','B'))),
 l3=(land,dict(names=['columbus','elizabeth','davinci','vangogh'],seed=23,title='Fight for 2027',sub='First map of the new year',bg='wueste',music=A('4 Landkampf','A'))),
)
if __name__=='__main__':
    st='-s' in sys.argv
    for k in [a for a in sys.argv[1:] if a!='-s'] or CFG: fn,cfg=CFG[k]; fn(k,cfg,st)
