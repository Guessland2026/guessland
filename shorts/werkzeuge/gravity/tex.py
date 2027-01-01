import numpy as np,cv2
W,H=2048,1024; lo=np.linspace(-np.pi,np.pi,W,endpoint=False); la=np.linspace(np.pi/2,-np.pi/2,H); LO,LA=np.meshgrid(lo,la); P=np.stack([np.cos(LA)*np.cos(LO),np.cos(LA)*np.sin(LO),np.sin(LA)],-1).astype('f4')
def noise(p,seed):
    r=np.random.default_rng(seed); g=r.random((32,32,32)).astype('f4'); i=np.floor(p).astype(int); f=p-i; f=f*f*(3-2*f); v=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): v=v+g[(i[...,0]+a)%32,(i[...,1]+b)%32,(i[...,2]+c)%32]*np.where(a,f[...,0],1-f[...,0])*np.where(b,f[...,1],1-f[...,1])*np.where(c,f[...,2],1-f[...,2])
    return v
def fbm(p,s,o=6,k=2.):
    v=0;a=.5;t=0
    for j in range(o): v=v+a*noise(p*k*2**j+j*7.3+40,s+j); t+=a; a*=.55
    return v/t
def ramp(v,cs):
    v=np.clip(v,0,1)*(len(cs)-1); i=np.minimum(v.astype(int),len(cs)-2); f=(v-i)[...,None]; C=np.array(cs,'f4'); return C[i]*(1-f)+C[i+1]*f
def krater(n,seed,rm):
    r=np.random.default_rng(seed); h=np.zeros((H,W),'f4')
    for j in range(n):
        d=r.normal(size=3); d/=np.linalg.norm(d); R=rm*(.12+.88*r.random()**4); q=np.arccos(np.clip(P@d.astype('f4'),-1,1))/R; h+=np.where(q<1,(q**2-1)*.9,0)*R*6+np.exp(-((q-1)/.22)**2)*R*4
    return h
def licht(c,h,k): h=h.astype('f4'); gx=cv2.Sobel(h,cv2.CV_32F,1,0)+cv2.Sobel(h,cv2.CV_32F,0,1); return c*np.clip(1+gx*k,.45,1.5)[...,None]
def sp(n,c): cv2.imwrite(f'tex_{n}.jpg',np.clip(c,0,255)[...,::-1].astype('u1'),[1,92])
n=lambda v:(v-v.min())/(v.max()-v.min())
f=n(fbm(P,1)); k=krater(420,2,.17); m=ramp(n(fbm(P,9,4,1.1))*1.3-.15,[(92,92,98),(138,138,142),(186,185,184),(214,212,208)]); sp('Moon',licht(m,k+f*.5,.55))
f=n(fbm(P,20)); k=krater(140,21,.1); m=ramp(n(fbm(P,23,6,1.4)),[(92,38,24),(168,74,38),(206,104,58),(226,150,98)]); c=licht(m,k+f*1.2,.5); e=np.clip((np.abs(LA)-1.50+f*.18)*14,0,1)[...,None]; sp('Mars',c*(1-e)+np.array([244,240,236])*e)
w=fbm(P,30,5,2.5); y=LA*9+ (w-.5)*1.5+np.sin(LO*3+LA*20)*.05; b=n(np.sin(y*1.7)+.5*np.sin(y*3.9+1)+.35*fbm(P*np.array([1,1,7],'f4'),33,5,3)*2); c=ramp(b,[(150,98,66),(196,146,104),(226,196,158),(244,230,208),(208,160,120)]); d=((LO-.6)/.30)**2+((LA+.36)/.13)**2; c=np.where((d<1)[...,None],np.array([186,84,52])*(1.12-.3*d)[...,None],c); sp('Jupiter',c)
f=n(fbm(P,40,6,5)); g=n(fbm(P,47,5,1.5)); sp('Sun',ramp(f*.75+g*.35,[(150,30,0),(236,96,6),(255,168,32),(255,232,140)]))
f=n(fbm(P,50)); k=krater(90,51,.12); c=ramp(n(fbm(P,53,5,1.2)),[(96,62,48),(176,134,104),(222,200,176),(242,232,218)]); sp('Pluto',licht(c,k+f,.45))
e=cv2.resize(cv2.imread('/home/claude/tex/mpl_toolkits/basemap_data/bmng.jpg'),(W,H),interpolation=cv2.INTER_AREA)[...,::-1].astype('f4'); e=np.clip(e*1.35+6,0,255); wv=P+.25*np.stack([fbm(P,60,3),fbm(P,64,3),fbm(P,68,3)],-1); cl=np.clip((n(fbm(wv,70,6,2.2))-.52)*4.2,0,.92)[...,None]; sp('Earth',e*(1-cl)+250*cl)
# Boden: kachelbar, grau
r=np.random.default_rng(5); q=np.zeros((1024,1024),'f4')
for s in(128,64,32,16,8,4): a=r.random((1024//s,)*2).astype('f4'); a=np.pad(a,2,mode='wrap'); q+=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[2*s:2*s+1024,2*s:2*s+1024]*s**.55
q=n(q); cv2.imwrite('tex_boden.jpg',(150+q*105).astype('u1'))
