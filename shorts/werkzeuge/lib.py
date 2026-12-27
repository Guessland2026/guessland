import cairocffi as C, numpy as np, subprocess, math, io, os, json, wave
from PIL import Image, ImageDraw, ImageFont
import cairosvg
W,H,FPS=1080,1920,30
R='/tmp/wk/'
BR={'ml':dict(a='Map',b='Lies',c=(.39,.85,.78),logo=R+'marke/MapLies_Logo.png',cta='Subscribe for the next lie'),
    'hr':dict(a='History',b='Royale',c=(1,.78,.25),logo=R+'marke/HistoryRoyale_Logo.png',cta='New history every day'),
    'gl':dict(a='Guess',b='land',c=(1,.78,.25),logo=R+'img/icon.png',cta='Subscribe and beat level 3')}
GOLD=(1,.78,.25);WHITE=(1,1,1);TEAL=(.39,.85,.78);RED=(.93,.36,.27);GREEN=(.25,.78,.45)
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t)); s=1.6; t-=1; return t*t*((s+1)*t+s)+1
def pil2surf(im):
    a=np.array(im.convert('RGBA')).astype(np.uint16); al=a[...,3:4]
    rgb=(a[...,:3]*al//255)[...,::-1]; b=np.concatenate([rgb,al],2).astype(np.uint8)
    h,w=b.shape[:2]; buf=bytearray(b.tobytes()); s=C.ImageSurface(C.FORMAT_ARGB32,w,h,data=buf,stride=w*4); s._keep=buf; return s
_fl={}
def flag(code,d):
    k=(code,d)
    if k not in _fl:
        png=cairosvg.svg2png(url=f'node_modules/flag-icons/flags/1x1/{code}.svg',output_width=d*2,output_height=d*2)
        im=Image.open(io.BytesIO(png)).convert('RGBA'); m=Image.new('L',(d*2,d*2),0); ImageDraw.Draw(m).ellipse((6,6,d*2-6,d*2-6),fill=255)
        o=Image.new('RGBA',(d*2,d*2),(0,0,0,0)); ImageDraw.Draw(o).ellipse((0,0,d*2-1,d*2-1),fill=(255,255,255,255)); o.paste(im,(0,0),m)
        _fl[k]=pil2surf(o.resize((d,d),Image.LANCZOS))
    return _fl[k]
_em={}
def emoji(ch,d):
    if (ch,d) not in _em:
        if ch=='pyramid':
            im=Image.new('RGBA',(400,400),(0,0,0,0)); g=ImageDraw.Draw(im); g.polygon([(200,40),(20,350),(250,350)],fill=(240,196,96,255)); g.polygon([(200,40),(250,350),(380,320)],fill=(190,140,60,255))
        else:
            f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109); im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=f,embedded_color=True); bb=im.getbbox(); im=im.crop(bb); m=max(im.size); q=Image.new('RGBA',(m,m),(0,0,0,0)); q.paste(im,((m-im.size[0])//2,(m-im.size[1])//2)); im=q
        _em[(ch,d)]=pil2surf(im.resize((d,d),Image.LANCZOS))
    return _em[(ch,d)]
def bg_img(path,dark=.45,box=None,blur=0):
    import cv2
    im=cv2.imread(path);
    h,w=im.shape[:2]; s=max(W/w,H/h); im=cv2.resize(im,(int(w*s+1),int(h*s+1)),interpolation=cv2.INTER_CUBIC); x=(im.shape[1]-W)//2; im=im[:H,x:x+W]
    if blur: im=cv2.GaussianBlur(im,(0,0),blur)
    im=(im*dark+np.array([38,22,10])*(1-dark)*.55).clip(0,255).astype(np.uint8)
    return pil2surf(Image.fromarray(im[...,::-1]))
def bg_flat(top,bot):
    g=np.linspace(0,1,H)[:,None,None]; a=(np.array(top)*(1-g)+np.array(bot)*g); a=np.repeat(a,W,1).astype(np.uint8); return pil2surf(Image.fromarray(a))
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def font(c,serif,size):
    c.select_font_face('Fraunces ExtraBold' if serif else 'Inter ExtraBold',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def tw(c,s,size,serif=True): font(c,serif,size); return c.text_extents(s)[4]
def text(c,s,x,y,size,col=WHITE,serif=True,a=1,align=0,maxw=None,outline=0):
    if maxw:
        while tw(c,s,size,serif)>maxw: size-=2
    font(c,serif,size); w=c.text_extents(s)[4]; X=x-w/2 if align==0 else (x if align<0 else x-w)
    if outline:
        c.move_to(X,y); c.text_path(s); c.set_source_rgba(0,.03,.1,a); c.set_line_width(outline); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    c.move_to(X,y); c.set_source_rgba(*col,a); c.show_text(s); return w
def sprite(c,s,x,y,scale=1,a=1):
    w=s.get_width(); h=s.get_height(); c.save(); c.translate(x,y); c.scale(scale,scale); c.set_source_surface(s,-w/2,-h/2); c.paint_with_alpha(a); c.restore()
def header(c,ch,title,sub,subcol=GOLD,y=66):
    b=BR[ch]; rr(c,32,y,W-64,300,36); c.set_source_rgba(.03,.07,.17,.88); c.fill_preserve(); c.set_source_rgba(.45,.6,.8,.5); c.set_line_width(3); c.stroke()
    gap=12 if ch!='gl' else 0; wa=tw(c,b['a'],46); wb=tw(c,b['b'],46); x=W/2-(wa+wb+gap)/2
    text(c,b['a'],x,y+68,46,align=-1); text(c,b['b'],x+wa+gap,y+68,46,b['c'],align=-1)
    text(c,title,W/2,y+165,76,maxw=W-120); text(c,sub,W/2,y+246,46,subcol,serif=False,maxw=W-120)
_lg={}
def endcard(c,ch,t,y=1330,cta=None):
    b=BR[ch]; s=back(t/.5)
    if ch not in _lg: _lg[ch]=pil2surf(Image.open(b['logo']).convert('RGBA').resize((150,150),Image.LANCZOS))
    c.save(); c.translate(W/2,y); c.scale(max(s,.01),max(s,.01)); rr(c,-420,-105,840,210,34); c.set_source_rgba(.03,.07,.17,.96); c.fill_preserve(); c.set_source_rgba(*b['c'],1); c.set_line_width(4); c.stroke()
    rr(c,-385,-75,150,150,30); c.save(); c.clip(); c.set_source_surface(_lg[ch],-385,-75); c.paint(); c.restore()
    gap=12 if ch!='gl' else 0; wa=tw(c,b['a'],60); text(c,b['a'],-200,-12,60,align=-1); text(c,b['b'],-200+wa+gap,-12,60,b['c'],align=-1)
    cta=cta or b['cta']; w=tw(c,cta,32,False); rr(c,-200,22,w+44,56,28); c.set_source_rgb(*GOLD); c.fill(); text(c,cta,-178,61,32,(.05,.08,.18),False,align=-1); c.restore()
def pill(c,s,x,y,size=48,bg=WHITE,fg=(.04,.08,.18),flagcode=None,sc=1,serif=True):
    c.save(); c.translate(x,y); c.scale(max(sc,.01),max(sc,.01)); w=tw(c,s,size,serif); f=size*1.35 if flagcode else 0; tot=w+f+size*1.1; h=size*1.75
    rr(c,-tot/2,-h/2,tot,h,h*.32); c.set_source_rgb(*bg); c.fill()
    if flagcode: sprite(c,flag(flagcode,int(size*1.15)),-tot/2+size*.45+size*.575,0)
    text(c,s,-tot/2+size*.55+f,size*.35,size,fg,serif,align=-1); c.restore()
# ---------- Ton
SR=44100
def _env(n,d): return np.exp(-np.arange(n)/SR/d)
def _add(b,s,t,g=1):
    i=int(t*SR)
    if i<0 or i>=len(b): return
    s=s[:len(b)-i]; b[i:i+len(s)]+=s*g
def _kick():
    n=int(.35*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(45*t+ 110*.035*(1-np.exp(-t/.035))))*_env(n,.12)
def _808(f,d):
    n=int(d*SR); t=np.arange(n)/SR; return np.tanh(2.2*np.sin(2*np.pi*(f*t+f*1.2*.03*(1-np.exp(-t/.03)))))*_env(n,d*.55)*np.minimum(1,(n-np.arange(n))/900)
def _snare(r):
    n=int(.22*SR); t=np.arange(n)/SR; x=r.standard_normal(n); x=x-np.convolve(x,np.ones(6)/6,'same'); return x*_env(n,.07)*.6+np.sin(2*np.pi*190*t)*_env(n,.05)*.6
def _hat(r,d=.03):
    n=int(.09*SR); x=r.standard_normal(n); x=np.diff(x,prepend=0); x=np.diff(x,prepend=0); return x*_env(n,d)*.28
def _pluck(f,d,br):
    n=int(d*SR); t=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f*k*t*(1+.0004*k))*np.exp(-t*k*br)/k for k in (1,2,3,4,6)); return s*_env(n,d*.45)
def sfx(k):
    if k=='pop': n=int(.13*SR);t=np.arange(n)/SR; return np.sin(2*np.pi*(500*t+2600*t*t))*_env(n,.04)*.7
    if k=='tick': n=int(.06*SR);t=np.arange(n)/SR; return np.sin(2*np.pi*1300*t)*_env(n,.014)*.5
    if k=='ding': n=int(.9*SR);t=np.arange(n)/SR; return (np.sin(2*np.pi*1047*t)+.6*np.sin(2*np.pi*1568*t)+.3*np.sin(2*np.pi*2093*t))*_env(n,.25)*.4
    if k=='boom': n=int(1.2*SR);t=np.arange(n)/SR; return np.tanh(3*np.sin(2*np.pi*(38*t+6*(1-np.exp(-t/.09)))))*_env(n,.4)*.8
    if k=='whoosh': n=int(.5*SR);r=np.random.default_rng(3);x=np.convolve(r.standard_normal(n),np.ones(14)/14,'same'); return x*np.sin(np.pi*np.arange(n)/n)**2*1.1
    if k=='wrong': n=int(.5*SR);t=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*130*t))*_env(n,.18)*.3
    if k=='riser': # 1,1 s Anlauf, endet genau auf dem Aufprall (Tipp „Risers", 27.12.2026)
        n=int(1.1*SR);t=np.arange(n)/SR;u=t/1.1;r=np.random.default_rng(5);x=r.standard_normal(n);lo=np.convolve(x,np.ones(24)/24,'same')*3;hi=np.diff(x,prepend=0)*.5
        return ((lo*(1-u)+hi*u)*.5+.35*np.sin(2*np.pi*(180*t+330*t*t)))*u**2.4*np.minimum(1,(n-np.arange(n))/300)*.55
    if k=='impact': # tiefer Aufprall mit Knall und Nachhall
        n=int(1.6*SR);t=np.arange(n)/SR;r=np.random.default_rng(6);x=np.convolve(r.standard_normal(n),np.ones(10)/10,'same')
        return np.tanh(3*np.sin(2*np.pi*(34*t+7*(1-np.exp(-t/.08)))))*_env(n,.45)*.75+x*_env(n,.09)*.9+x*_env(n,.5)*.12
def mit_riser(ev,abstand=2.4):
    """Vor jede Aufloesung (boom ab 1,3 s) einen Riser legen, die letzte bekommt zusaetzlich einen Impact"""
    b=sorted({t for t,k,_ in ev if k=='boom' and t>1.3}); L=[]; last=-9
    for t in b:
        if t-last>=abstand: L.append((t-1.1,'riser',.5)); last=t
    if b: L.append((b[-1],'impact',.55))
    return list(ev)+L
def beat(dur,seed,ev,out,style=0):
    ev=mit_riser(ev)
    r=np.random.default_rng(seed); bpm=[92,140,84,146,96,132][(seed+style)%6]; half=bpm>120; b=60/bpm; n=int(dur*SR); m=np.zeros(n)
    root=int(r.integers(-4,4)); sc=[0,2,3,5,7,8,10] if r.random()<.7 else [0,1,4,5,7,8,10]
    f=lambda s,o: 220*2**((root+s)/12+o)
    prog=[[0,5,3,4],[0,3,5,4],[0,0,5,4],[0,6,5,4]][r.integers(4)]
    mel=[sc[i] if i>=0 else None for i in r.choice([0,2,4,6,-1,3,1],16,p=[.22,.2,.2,.08,.15,.1,.05])]
    kp=[[0,1.5,2.5],[0,.75,2.5],[0,1.75,2.25],[0,2.5,3.25]][r.integers(4)]; br=r.uniform(1.5,5)
    bars=int(dur/(4*b))+1; k=_kick(); hh=_hat(r); sn=_snare(r)
    for B in range(bars):
        T=B*4*b; deg=sc[prog[B%4]]
        for j in range(16):
            s=mel[(j+(8 if B%4==3 else 0))%16]
            if s is not None and (j%2==0 or r.random()<.5): _add(m,_pluck(f((s+deg)%12,0 if j%5 else 1),.5,br),T+j*b/4,.13)
        if B==0 and dur>14 and bars>4:
            for j in range(8): _add(m,hh,T+j*b/2,.5)
            if style==0: continue
        for p in kp: _add(m,k,T+p*b,.75); _add(m,_808(f(deg,-2 if deg<5 else -3),b*1.1),T+p*b,.34)
        for p in ([2] if half else [1,3]): _add(m,sn,T+p*b,.5)
        for j in range(8 if not half else 16): _add(m,hh,T+j*(b/2 if not half else b/4),.8 if j%2==0 else .5)
        if B%2:
            for j in range(6): _add(m,hh,T+3.5*b+j*b/12,.5)
    m*=.62
    for t,kn,g in ev: _add(m,sfx(kn),t,g)
    fo=int(.35*SR); m[-fo:]*=np.linspace(1,0,fo); m=np.tanh(m*1.25)*.82
    d=int(.011*SR); L=m; Rr=.8*m+.2*np.concatenate([np.zeros(d),m[:-d]])
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L,Rr],1)*32000).astype('<i2').tobytes())
def render(path,dur,draw,ev,seed,stills=None):
    if stills is not None:
        for i,t in enumerate(stills):
            s=C.ImageSurface(C.FORMAT_ARGB32,W,H); draw(C.Context(s),t); a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[...,2::-1]; Image.fromarray(a).resize((360,640)).save(f'{path[:-4]}_{i}.jpg')
        return
    os.makedirs(os.path.dirname(path),exist_ok=True); wav=path[:-4]+'.wav'; beat(dur,seed,ev,wav)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-preset','medium','-crf','20','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',path],stdin=subprocess.PIPE)
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s)
    for i in range(int(dur*FPS)):
        c.save(); draw(c,i/FPS); c.restore(); s.flush(); p.stdin.write(s.get_data())
    p.stdin.close(); assert p.wait()==0; os.remove(wav)
