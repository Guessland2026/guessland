import sys,re,random,pickle; from lib import *; import geo, soundfile as sf
from shapely.geometry import Polygon,Point
SR=44100
import lib as _L
_sfx0=_L.sfx
def sfx(k):
    if k in('logo','logo2'):
        N=int(1.7*SR); m=np.zeros(N)
        for i,(f,g) in enumerate(((392,.8),(587.3,.85),(784,1)) if k=='logo' else ((293.7,.9),(349.2,.8),(587.3,1))):
            t0=i*(.16 if k=='logo' else .22); d=np.arange(N-int(t0*SR))/SR; m[int(t0*SR):]+=g*sum(np.sin(2*np.pi*f*h*d)*np.exp(-d*(2.2+h*1.4))/h for h in (1,2,3,4))*.33
        return m
    return _sfx0(k)
FN={c['name']:c['code'] for c in json.load(open('node_modules/flag-icons/country.json'))}
FN.update({'United States of America':'us','Russia':'ru','South Korea':'kr','North Korea':'kp','Iran':'ir','Syria':'sy','Turkey':'tr','USA':'us','England':'gb-eng','Laos':'la','Vietnam':'vn','Bolivia':'bo','Venezuela':'ve','Tanzania':'tz','Dem. Rep. Congo':'cd','Congo':'cg','Central African Rep.':'cf','S. Sudan':'ss',"Côte d'Ivoire":'ci','Bosnia and Herz.':'ba','Macedonia':'mk','North Macedonia':'mk','Moldova':'md','Czechia':'cz','Kosovo':'xk','eSwatini':'sz','Eq. Guinea':'gq','Dominican Rep.':'do','Brunei':'bn','Palestine':'ps','W. Sahara':'eh','Timor-Leste':'tl','Myanmar':'mm','Cyprus':'cy','United Kingdom':'gb','Taiwan':'tw','Greenland':'gl','Libya':'ly'})
SHOW={'United States of America':'USA','Dem. Rep. Congo':'DR Congo',"Côte d'Ivoire":'Ivory Coast','Saudi Arabia':'Saudi Arabia'}
Z=dict(z1=['Spain','Thailand','Paraguay'],z2=['Turkey','Peru','Laos'],z3=['Vietnam','Romania','Zambia'],z4=['Mexico','Kenya','Nepal'],z5=['Sweden','Iran','Uruguay'],z6=['South Korea','Colombia','Chad'],z7=['Egypt','Poland','Bolivia'],z8=['Argentina','Saudi Arabia','Hungary'],z9=['Germany','Nigeria','Mongolia'],zz=['Greece','Ecuador','Austria'])
MI=dict(m1=['Italy','Vietnam','Uganda'],m2=['Germany','Peru','Zambia'],m3=['Egypt','Poland','Laos'],m4=['Iran','Colombia','Kyrgyzstan'],m5=['Japan','Kenya','Slovakia'],m6=['Spain','Nigeria','Slovenia'],m7=['Mexico','Austria','Burkina Faso'],m8=['Saudi Arabia','Sweden','Bhutan'])
BI=dict(g1=[('Norway','Madagascar'),('Finland','Zimbabwe'),('Greenland','Algeria')],g2=[('Italy','New Zealand'),('France','Somalia'),('Greenland','Mexico')],g3=[('Spain','Kenya'),('Japan','Sweden'),('Mongolia','Peru')],g4=[('United Kingdom','Vietnam'),('Ukraine','Myanmar'),('Kazakhstan','Algeria')],g5=[('Germany','Zambia'),('Greece','Nepal'),('Egypt','Bolivia')],g6=[('Poland','Ecuador'),('Sweden','Tanzania'),('Greenland','Dem. Rep. Congo')])
SEA=(.04,.13,.27); G=None
def world():
    global G
    if G is None:
        G=geo.load('50m'); r=G['Russia']; p=Point(34.3,45.2); c=[q for q in r if len(q)>3 and np.ptp(q[:,0])<20 and Polygon(q).contains(p)]
        for q in c: G['Russia']=[x for x in G['Russia'] if x is not q]; G['Ukraine']=G['Ukraine']+[q]
        print('Krim-Teile',len(c),flush=True)
    return G
_ff={}
def fflag(code,w=520):
    if (code,w) not in _ff: _ff[(code,w)]=pil2surf(Image.open(io.BytesIO(cairosvg.svg2png(url=f'node_modules/flag-icons/flags/4x3/{code}.svg',output_width=w))))
    return _ff[(code,w)]
def path(c,z):
    c.move_to(*z[0])
    for a,b in z[1:]: c.line_to(a,b)
    c.close_path()
def fillflag(c,code,bb,a=1,dark=0):
    s=fflag(code); w,h=s.get_width(),s.get_height(); x0,y0,x1,y1=bb; k=max((x1-x0)/w,(y1-y0)/h); c.save(); c.translate((x0+x1)/2,(y0+y1)/2); c.scale(k,k); c.set_source_surface(s,-w/2,-h/2); c.get_source().set_extend(C.EXTEND_PAD); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()
    if dark: c.set_source_rgba(.02,.06,.14,dark); c.paint()
def view(n,mult):
    w=world(); g,c0=geo.shape(w[n],700); a,b,c_,d=g.bounds; ctr=((a+c_)/2,(b+d)/2); need=max((c_-a)/.78,(d-b)/.80); ex=need*mult*1.05; L=[]
    for m,r in w.items():
        if m=='Antarctica': continue
        ps=[]
        for q in r:
            if len(q)<4: continue
            la,lo=math.radians(q[:,1].mean()),math.radians(q[:,0].mean()-c0[0]); f0=math.radians(c0[1])
            if math.sin(f0)*math.sin(la)+math.cos(f0)*math.cos(la)*math.cos(lo)<-.1: continue
            z=geo.laea(q,*c0)
            if z[:,0].max()<ctr[0]-ex or z[:,0].min()>ctr[0]+ex or z[:,1].max()<ctr[1]-ex*1.6 or z[:,1].min()>ctr[1]+ex*1.6: continue
            if np.abs(np.diff(z,axis=0)).max()>4000: continue
            ps.append(z)
        if ps: L.append((m,ps))
    L.sort(key=lambda x:x[0]==n); big=max(geo.polys(g),key=lambda p:p.area); return dict(n=n,L=L,ctr=ctr,need=need,big=big,rep=big.representative_point().coords[0])
CY=840
def dmap(c,s,w,ctr,mode,rev,t):
    f=W/w; c.set_source_rgb(*SEA); c.paint()
    for m,ps in s['L']:
        me=m==s['n']; Q=[]
        for z in ps:
            X=W/2+(z[:,0]-ctr[0])*f; Y=CY+(z[:,1]-ctr[1])*f
            if X.max()<0 or X.min()>W or Y.max()<0 or Y.min()>H: continue
            k=max(1,int(len(X)/1200)); Q.append((np.stack([X[::k],Y[::k]],1)))
        if not Q: continue
        for z in Q: path(c,z)
        main=max(Q,key=lambda z:np.ptp(z[:,0])*np.ptp(z[:,1])); bb=(main[:,0].min(),main[:,1].min(),main[:,0].max(),main[:,1].max()); code=FN.get(m)
        if me:
            if rev>0:
                c.set_source_rgb(*GOLD); c.fill_preserve(); c.save(); c.clip(); fillflag(c,code,bb,ease(rev/.22)); c.restore()
                for z in Q: path(c,z)
            elif mode=='zoom': c.set_source_rgb(*GOLD); c.fill_preserve()
            else: c.set_source_rgb(.02,.03,.08); c.fill_preserve()
        elif mode=='miss' and code:
            c.save(); c.clip(); fillflag(c,code,bb,1,.30); c.restore()
            for z in Q: path(c,z)
        else: c.set_source_rgb(.20,.33,.50); c.fill_preserve()
        if me: c.set_source_rgb(*(WHITE if rev>0 else ((.07,.09,.18) if mode=='zoom' else GOLD))); c.set_line_width(9 if rev>0 or mode=='miss' else 5)
        else: c.set_source_rgba(.9,.95,1,.75); c.set_line_width(2.5)
        c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def shade(c):
    g=C.LinearGradient(0,0,0,620); g.add_color_stop_rgba(0,.01,.03,.09,.93); g.add_color_stop_rgba(.55,.01,.03,.09,.72); g.add_color_stop_rgba(1,.01,.03,.09,0); c.set_source(g); c.rectangle(0,0,W,620); c.fill()
    g=C.LinearGradient(0,1180,0,H); g.add_color_stop_rgba(0,.01,.03,.09,0); g.add_color_stop_rgba(.45,.01,.03,.09,.75); g.add_color_stop_rgba(1,.01,.03,.09,.95); c.set_source(g); c.rectangle(0,1180,W,H-1180); c.fill()
def brand(c,y=1590):
    if 'gl' not in _lg: _lg['gl']=pil2surf(Image.open(BR['gl']['logo']).convert('RGBA').resize((150,150),Image.LANCZOS))
    wa=tw(c,'Guess',44); wb=tw(c,'land',44); x=W/2-(wa+wb+66)/2; c.save(); c.translate(x,y-40); c.scale(.36,.36); rr(c,0,0,150,150,34); c.clip(); c.set_source_surface(_lg['gl'],0,0); c.paint(); c.restore(); text(c,'Guess',x+66,y,44,align=-1); text(c,'land',x+66+wa,y,44,GOLD,align=-1)
def dots(c,codes,done,i,t):
    for j in range(3):
        x=W/2+(j-1)*118; y=425; c.new_path()
        if j<done: z=1
        else:
            c.arc(x,y,40,0,7); c.set_source_rgba(1,1,1,.14 if j!=i else .28); c.fill_preserve(); c.set_source_rgb(*(GOLD if j==i else (.55,.62,.75))); c.set_line_width(4); c.stroke(); text(c,str(j+1),x,y+15,42,WHITE if j==i else (.7,.76,.86),False); continue
        if codes[j]: sprite(c,flag(codes[j],84),x,y,z)
        else: c.new_path(); c.arc(x,y,40,0,7); c.set_source_rgb(*GREEN); c.fill(); text(c,'✓',x,y+15,42,WHITE,False)
def ring(c,x,y,left,num,r=92,col=GOLD):
    c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(.02,.05,.13,.9); c.fill(); c.set_line_width(16); c.set_line_cap(C.LINE_CAP_ROUND); c.new_path(); c.arc(x,y,r-2,0,7); c.set_source_rgba(1,1,1,.16); c.stroke()
    if left>.005: c.new_path(); c.arc(x,y,r-2,-math.pi/2,-math.pi/2+2*math.pi*left); c.set_source_rgb(*(RED if num==1 else col)); c.stroke()
    text(c,str(num),x,y+36,104,WHITE)
LV=['EASY','MEDIUM','HARD']; LC=[GREEN,GOLD,(1,.45,.36)]
Q_=[4.5,4.5,4.8]; A_=[1.4,1.4,2.7]
T0=[0,5.9,11.8]; DUR=11.8+4.8+2.7
def mapquiz(k,names,mode,hook,outd,stills=None):
    sc=[view(n,2.6 if mode=='miss' else 1.9) for n in names]; codes=[FN[n] for n in names]; rnd=random.Random(k); st=[]
    for s in sc:
        co=np.array(s['big'].exterior.coords); p=co[rnd.randrange(len(co))]; st.append(p)
    ev=[(0,'boom',.5)]
    for i in range(3):
        a=T0[i]+Q_[i]; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'ding',.8),(a,'boom',.6)]
    def cam(i,u):
        s=sc[i]
        if mode=='miss': w=s['need']*(2.15-.30*min(1,u/Q_[i])-(.35*back((u-Q_[i])/.45) if u>Q_[i] else 0)); return w,s['ctr']
        e=min(1,u/(Q_[i]-.15)); e=e*e*(3-2*e); w0=s['need']*.17; w1=s['need']*1.30; w=w0*(w1/w0)**e; q=(w-w0)/(w1-w0); p=st[i]
        if u>Q_[i]: w=w1*(1-.12*back((u-Q_[i])/.4))
        return w,(p[0]+(s['ctr'][0]-p[0])*q,p[1]+(s['ctr'][1]-p[1])*q)
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_[i]; s=sc[i]; w,ctr=cam(i,u); dmap(c,s,w,ctr,mode,rev if rev>0 else 0,t)
        if mode=='miss' and rev<=0:
            f=W/w; x=W/2+(s['rep'][0]-ctr[0])*f; y=CY+(s['rep'][1]-ctr[1])*f; text(c,'?',x,y+55,160*(1+.12*math.sin(u*7)),GOLD,outline=14)
        shade(c); end=i==2 and rev>1.25
        text(c,'How many did you get?' if end else hook,W/2,235,92 if not end else 84,WHITE,maxw=W-90,outline=8)
        text(c,'0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',W/2,322,50,GOLD if end else LC[i],False,outline=6)
        dots(c,codes,i+(rev>0),i,t)
        if rev<=0: ring(c,W/2,1380,1-u/Q_[i],max(1,min(4,int(math.ceil(Q_[i]-u-.0001)))))
        else: pill(c,SHOW.get(names[i],names[i]),W/2,1385,92,flagcode=codes[i],sc=back(rev/.3))
        if end: brand(c)
        if rev>0 and rev<.18: c.set_source_rgba(1,1,1,.45*(1-rev/.18)); c.paint()
    fin(f'{outd}/{k}.mp4',DUR,frame,ev,T0[2]+Q_[2],'6' if mode=='zoom' else '8',k,stills and [.05,1.6,3.9,5.2,9.6,16,17.2,DUR-.6])
def bigger(k,pairs,outd,stills=None):
    w=world(); S=[]
    for a,b in pairs:
        r=[]
        for n in (a,b):
            g,_=geo.shape(w[n],500 if n in('Norway','Spain','Ecuador','France') else 1500); r.append((n,g,g.area))
        ra=max(r[0][2],r[1][2])/min(r[0][2],r[1][2]); assert ra>1.07,(a,b,ra); S.append((r,ra)); print(k,a,round(r[0][2]/1e3),b,round(r[1][2]/1e3),round(ra,2),flush=True)
    codes=[None]*3; ev=[(0,'boom',.5)]
    for i in range(3):
        a=T0[i]+Q_[i]; ev+=[(T0[i],'whoosh',.6)]+[(a-j,'tick',.9) for j in (3,2,1)]+[(a,'boom',.6),(a+.35,'ding',.8)]
    YC=[700,1180]
    def shp(c,r,x,y,f,al=1,glow=False):
        n,g,_=r; a,b,c_,d=g.bounds; mx,my=(a+c_)/2,(b+d)/2; Q=[]
        for p in geo.polys(g):
            z=np.array(p.exterior.coords); kk=max(1,len(z)//1500); z=z[::kk]
            if np.ptp(z[:,0])*f<2: continue
            Q.append(np.stack([x+(z[:,0]-mx)*f,y+(z[:,1]-my)*f],1))
        for z in Q: path(c,z)
        c.save(); c.clip(); fillflag(c,FN[n],(x-(c_-a)*f/2,y-(d-b)*f/2,x+(c_-a)*f/2,y+(d-b)*f/2)); c.restore()
        for z in Q: path(c,z)
        c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*(GOLD if glow else WHITE)); c.set_line_width(9 if glow else 5); c.stroke()
    def frame(c,t):
        i=2 if t>=T0[2] else (1 if t>=T0[1] else 0); u=t-T0[i]; rev=u-Q_[i]; r,ra=S[i]; win=int(r[1][2]>r[0][2]); e=back(rev/.5) if rev>0 else 0
        for h_ in (0,1):
            on=rev>.25 and win==h_; col=((.10,.30,.52),(.38,.16,.34))[h_]; col=(.10,.42,.27) if on else col; c.rectangle(0,0 if h_==0 else 932,W,932 if h_==0 else H-932); c.set_source_rgb(*col); c.fill()
        ext=[max((x[1].bounds[2]-x[1].bounds[0])/600,(x[1].bounds[3]-x[1].bounds[1])/420) for x in r]; tr=max(ext)
        for h_ in (0,1):
            f0=1/ext[h_]; f1=1/tr*1.0; f=f0+(f1-f0)*e; pop=min(1,.86+.14*back(u/.35)); shp(c,r[h_],W/2-170,YC[h_],f*pop*(1+.012*math.sin(u*5+h_)),glow=rev>.25 and win==h_)
        for h_ in (0,1):
            n=SHOW.get(r[h_][0],r[h_][0]); ar=r[h_][2]; s_=f'{ar/1e6:.2f}M km²' if ar>=1e6 else f'{round(ar/1e3,-1):.0f}k km²'
            x=W-230; y=YC[h_]; text(c,n,x,y-10,64,WHITE,maxw=370,outline=8)
            if rev>.25: text(c,s_,x,y+62,46,GOLD if win==h_ else (.85,.88,.94),False,min(1,(rev-.25)/.2),outline=6)
        shade(c); end=i==2 and rev>1.45
        text(c,'How many did you get?' if end else 'Which is BIGGER?',W/2,235,100 if not end else 84,WHITE,maxw=W-90,outline=8)
        text(c,'0, 1, 2 or all 3? Comment!' if end else f'LEVEL {i+1}: {LV[i]}',W/2,322,50,GOLD if end else LC[i],False,outline=6); dots(c,codes,i+(rev>0),i,t)
        if rev<=0: ring(c,W/2+290,932,1-u/Q_[i],max(1,min(4,int(math.ceil(Q_[i]-u-.0001)))),r=84)
        else: pill(c,f'{ra:.1f}x bigger' if ra>=1.25 else f'{round((ra-1)*100)}% bigger',W/2,932,62,bg=GOLD,sc=back((rev-.25)/.3))
        if end: brand(c)
    # Gesamtlaenge gleich
    fin(f'{outd}/{k}.mp4',DUR,frame,ev,T0[2]+Q_[2],'1',k,stills and [.05,3,4.8,5.6,9,11,17.3,DUR-.6])
def music(key):
    p='/home/claude/prod/music.pkl'
    if not os.path.exists(p):
        import librosa,glob; M={}
        for f in sorted(glob.glob('/home/claude/gm/Guessland-Musik/*.mp3')):
            kk=f.split('Musik ')[-1]; y,_=librosa.load(f,sr=SR,mono=False); y=np.atleast_2d(y); m=y.mean(0); h=int(.05*SR); r=np.sqrt(np.array([(m[i:i+2*h]**2).mean() for i in range(0,len(m)-2*h,h)])); db=20*np.log10(r/np.percentile(r,98)+1e-5); on=librosa.onset.onset_strength(y=m,sr=SR,hop_length=512); ot=librosa.times_like(on,sr=SR,hop_length=512); te=np.where(db>-10)[0][-1]*.05; w=(ot>te-1.6)&(ot<te+.1); M[kk[0]+kk[:-4][-1]]=(y.astype('f4'),float(ot[w][np.argmax(on[w])]))
        pickle.dump(M,open(p,'wb'))
    return pickle.load(open(p,'rb'))[key]
_GR=np.random.default_rng(2).normal(0,1,(H//2+64,W//2+64)).astype('f4')
HD=4/3 # Ausgabe 1440x2560: gezeichnet wird weiter in 1080x1920, nur schaerfer
def surf():
    s=C.ImageSurface(C.FORMAT_ARGB32,int(round(W*HD)),int(round(H*HD))); c=C.Context(s); c.scale(HD,HD); return s,c
def post(buf,i):
    """einheitlicher Look: weiches Leuchten, Kontrast, warm/blau, feines Korn"""
    import cv2
    oh=int(round(H*HD)); ow=int(round(W*HD)); a=np.frombuffer(buf,np.uint8).reshape(oh,ow,4)[...,:3]; sm_=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA).astype('f4'); lum=sm_.max(2,keepdims=True); br=sm_*np.clip((lum-150)/90,0,1); bl=cv2.GaussianBlur(br,(0,0),7)*.20+cv2.GaussianBlur(br,(0,0),22)*.16; bl=cv2.resize(bl,(ow,oh),interpolation=cv2.INTER_LINEAR); f=a.astype('f4'); f=255-(255-f)*(255-np.minimum(bl,255))/255
    f=cv2.LUT(np.clip(f,0,255).astype('u1'),_LUT).astype('f4'); ox,oy=(i*37)%60,(i*53)%60; g=cv2.resize(_GR[oy:oy+H//2,ox:ox+W//2],(ow,oh),interpolation=cv2.INTER_LINEAR)[...,None]*1.0; o=np.empty((oh,ow,4),'u1'); o[...,:3]=np.clip(f+g,0,255); o[...,3]=255; return o
_x=np.arange(256)/255.; _s=_x+.022*np.sin(2*np.pi*(_x-.5))
_LUT=np.stack([np.clip(_s*1.0+.014*(1-_x),0,1),np.clip(_s,0,1),np.clip(_s*1.02+.012*_x-.004*(1-_x),0,1)],1)[None]*255; _LUT=np.clip(_LUT,0,255).astype('u1')
STIMME=None; LUECKENMUSIK=False; AKZENT2=None; SONG=None # SONG=Pfad: eigener Titel ab Sekunde 0
def tonspur_stimme(ev,dur):
    """Sprecher ohne Musik darunter: STIMME=(mp3, [(von,bis,platz_im_video),...]); Effekte leise"""
    N=int(dur*SR); x=np.zeros(N); f,seg=STIMME; r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; y=np.frombuffer(r,'f4').astype('f8'); y=y/np.abs(y).max()
    for t,kn,g in ev:
        z=sfx(kn)*g*(.16 if kn=='tick' else .22); j=int(t*SR); z=z[:max(0,N-j)]; x[j:j+len(z)]+=z
    for a,b,p in seg:
        z=y[int(a*SR):int(b*SR)].copy(); n=int(.03*SR); z[:n]*=np.linspace(0,1,n); z[-n:]*=np.linspace(1,0,n); j=int(p*SR); z=z[:N-j]; x[j:j+len(z)]=x[j:j+len(z)]*.45+z*.9
    return np.stack([x,x])
BILDRATE=30
def fin(out,dur,frame,ev,T,mk,k,stills):
    XF=.22
    def draw(c,t):
        frame(c,min(t,dur-.001))
        if t>dur-XF: c.push_group(); frame(c,0.0); c.pop_group_to_source(); c.paint_with_alpha((t-(dur-XF))/XF)
    if stills:
        for i,t in enumerate(stills):
            s,c=surf(); draw(c,t); s.flush(); a=post(bytes(s.get_data()),i)[...,2::-1]; Image.fromarray(a).resize((540,960),Image.LANCZOS).save(f'{out[:-4]}_{i}.png')
        return
    if SONG: y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SONG,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).T; F=T
    else: y,F=music(mk+'AB'[sum(map(ord,k))%2])
    N=int(dur*SR); s=int((F-T)*SR); x=np.zeros((2,N)); src=y if y.shape[0]==2 else np.repeat(y,2,0); a=max(0,s); seg=src[:,a:a+N-max(0,-s)]; x[:,max(0,-s):max(0,-s)+seg.shape[1]]=seg
    if AKZENT2: # lange Videos ohne Stimme: nach dem ersten Akzent weich in das Musikende uebergehen, Schlussakzent bei AKZENT2
        s2=int((F-AKZENT2)*SR); z=np.zeros((2,N)); sg=src[:,max(0,s2):max(0,s2)+N-max(0,-s2)]; z[:,max(0,-s2):max(0,-s2)+sg.shape[1]]=sg; tt=np.arange(N)/SR; u=np.clip((tt-(T+1.6))/.9,0,1); x=x*np.cos(u*np.pi/2)+z*np.sin(u*np.pi/2)
    x=x/np.sqrt((x**2).mean()+1e-9)*.12
    if not STIMME and not SONG: ev=mit_riser(ev)
    for t,kn,g in ev:
        z=sfx(kn)*g*.6; j=int(t*SR); z=z[:N-j]; x[:,j:j+len(z)]+=z
    if STIMME:
        m=x.copy(); x=tonspur_stimme(ev,dur)
        if LUECKENMUSIK: # Musik nur dort, wo niemand spricht
            y1=np.concatenate([src,src,src],1); a0=max(0,int((F-T)*SR)) if F>T else 0; m=y1[:,a0:a0+N]; m=m/np.sqrt((m**2).mean()+1e-9)*.085; g=np.ones(N)
            for a_,b_,p in STIMME[1]: g[max(0,int((p-.25)*SR)):int((p+b_-a_+.12)*SR)]=0
            kk=int(.22*SR); g=np.convolve(g,np.ones(kk)/kk,'same'); g2=np.ones(N)
            for a_,b_,p in STIMME[1]: g2[max(0,int((p-.02)*SR)):int((p+b_-a_)*SR)]=0
            x=x+m*g*np.minimum(1,g2+(g<.02))*g2
    fo=int(.25*SR); x[:,-fo:]*=np.linspace(1,.2,fo); x=np.tanh(x*1.05); wav=out[:-4]+'.wav'; sf.write(wav,x.T,SR)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{int(round(W*HD))}x{int(round(H*HD))}','-r',str(BILDRATE),'-i','-','-i',wav,'-c:v','libx264','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-preset','medium','-crf','20','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    S,c=surf()
    for i in range(int(dur*BILDRATE)): c.save(); draw(c,i/BILDRATE); c.restore(); S.flush(); p.stdin.write(post(bytes(S.get_data()),i).tobytes())
    p.stdin.close(); assert p.wait()==0; os.remove(wav); print('fertig',k,flush=True)
from lib import _lg
if __name__=='__main__':
    st=('-s' in sys.argv) or None; o='/home/claude/prod/v2'; os.makedirs(o,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']:
        if k[0]=='z': mapquiz(k,Z[k],'zoom','Name it before it zooms out!',o,st)
        elif k[0]=='m': mapquiz(k,MI[k],'miss','Which country is MISSING?',o,st)
        else: bigger(k,BI[k],o,st)
