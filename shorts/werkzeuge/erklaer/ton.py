"""Ton: python3 ton.py <film> -> ton_<film>.wav. Stimme vorn, leise selbst gerechnete Geraeusche dahinter, nie Musik."""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; rg=np.random.default_rng(5)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,min(b,SR*.45)],'band',fs=SR,output='sos'),x)
def hk(t,a,d): return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def chirp(f): return np.sin(2*np.pi*np.cumsum(f)/SR)
ns=lambda d:rg.standard_normal(int(d*SR))
def wusch(d=.42,a=300,b=4200):
    t=T(d); n=ns(d); e=np.sin(np.pi*t/d)**2; return (bp(n,a,1200)*(1-t/d)+bp(n,900,b)*(t/d)*.8)*e*.8
def boing(f0=150,d=.6): 
    t=T(d); f=f0*(1+.9*np.exp(-t*5)*np.abs(np.cos(t*38))); return (chirp(f)+.4*chirp(f*2.02))*hk(t,.004,.16)
def plopp(f=340): t=T(.13); return chirp(f*(1+2.6*(t/.13)**2))*hk(t,.003,.035)
def stoss(f=90,d=.4): t=T(d); return chirp(f*(1+1.6*np.exp(-t*30)))*hk(t,.002,.11)+bp(ns(d),200,2500)*np.exp(-t*50)*.5
def krach(d=1.0): t=T(d); return stoss(62,d)*1.0+bp(ns(d),150,5000)*np.exp(-t*6)*.5+sum(bp(ns(d),900*k,1400*k)*np.exp(-((t-.07*k)**2)*900)*.5 for k in(1,2,3))
def ding(f=1320,d=.9): t=T(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,4),(2.76,.4,8),(5.4,.2,14)))
def glocke(): t=T(.8); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((610,1,7),(945,.7,9),(1480,.5,12),(2230,.3,16)))
def hupe(f=330):
    o=[]
    for k,(d,p) in enumerate(((.16,1.05),(.28,.94))):
        t=T(d); g=f*p*(1+.10*np.exp(-t*30)-.10*t/d); ph=2*np.pi*np.cumsum(g)/SR; x=np.tanh(3*(np.sin(ph)+.6*np.sin(2*ph+.5)+.5*np.sin(3*ph))); x=bp(x,500,1500)*1.2+bp(x,1900,3200)*.5; o+=[x*np.minimum(1,np.minimum(t/.012,(d-t)/.04)),np.zeros(int(.05*SR))]
    return np.concatenate(o)
def muh():
    t=T(1.15); g=128*(1+.16*np.sin(np.pi*np.minimum(1,t/1.0))-.12*t); ph=2*np.pi*np.cumsum(g)/SR; x=np.tanh(2.2*np.sin(ph)+1.1*np.sin(2*ph)+.7*np.sin(3*ph)); m=np.clip(t/.35,0,1); x=bp(x,120,420)*1.0+bp(x,500,900)*m*.8+bp(x,1700,2400)*m*.15; return x*np.minimum(1,np.minimum(t/.08,(1.15-t)/.3))
def jodel():
    o=[]
    for f,d in((392,.22),(659,.20),(523,.18),(784,.34),(659,.20),(523,.36)):
        t=T(d); x=sum(np.sin(2*np.pi*f*k*t+.06*k*np.sin(2*np.pi*5.5*t))*a for k,a in((1,1),(2,.5),(3,.25),(4,.1))); o.append(x*np.minimum(1,np.minimum(t/.02,(d-t)/.03)))
    x=np.concatenate(o); e=np.zeros(len(x)+SR); e[:len(x)]+=x
    for k in range(1,5): j=int(.19*k*SR); e[j:j+len(x)]+=x*.45**k
    return e
def wind(d=3.2): t=T(d); return bp(ns(d),180,700)*(.6+.4*np.sin(t*2.3))*np.sin(np.pi*t/d)**.7*1.2
def grollen(d=3.2): t=T(d); return bp(ns(d),30,160)*np.sin(np.pi*t/d)**.6*3
def klick(): t=T(.05); return bp(ns(.05),1500,7000)*np.exp(-t*160)+np.sin(2*np.pi*1900*t)*np.exp(-t*190)*.5
def piep(f=1250,d=.16): t=T(d); return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.005,(d-t)/.01))
def klonk(f=420): t=T(.35); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,16),(1.9,.6,22),(3.1,.35,30)))+bp(ns(.35),800,3000)*np.exp(-t*70)*.5
def platsch(d=.8): t=T(d); return bp(ns(d),350,3500)*hk(t,.02,.16)+plopp(240).tolist().__len__()*0+np.pad(plopp(260),(0,len(t)-len(plopp(260))))*.6
def summen(d=1.6,f=118): t=T(d); ph=2*np.pi*f*t; return (np.tanh(2*np.sin(ph))*.3+bp(ns(d),300,1800)*.55)*np.sin(np.pi*t/d)**.35
def reiben(d=.9): t=T(d); return bp(ns(d),1500,6000)*(np.sin(2*np.pi*5.5*t)**2)*np.sin(np.pi*t/d)**.5
def regen(d=3.4): t=T(d); return bp(ns(d),1200,8000)*.45*np.sin(np.pi*t/d)**.4
def zisch(d=.9): t=T(d); return bp(ns(d),2500,9000)*hk(t,.03,.25)
def quietsch(d=.5): t=T(d); f=900+260*np.sin(t*23)+200*t; return bp(chirp(f)+.3*chirp(f*2),600,5000)*np.sin(np.pi*t/d)
def rakete(d=1.8): t=T(d); return bp(ns(d),60,900)*hk(t,.15,.8)*1.6
def riss(d=.35): t=T(d); return bp(ns(d),900,7000)*(.5+.5*np.sign(np.sin(t*420)))*np.sin(np.pi*t/d)
def schnapp(): t=T(.12); return bp(ns(.12),400,2500)*np.exp(-t*50)+plopp(200)[:len(t)]*.5
def funke(d=.5): t=T(d); return bp(ns(d),2000,9000)*(rg.random(len(t))>.985).astype(float)*8*np.exp(-t*5)+np.tanh(3*np.sin(2*np.pi*50*t))*np.exp(-t*12)*.3
def steig(p): t=T(.38); f=300+p*2.2; return (chirp(f+(t/.38)*260)+.3*chirp(2*(f+(t/.38)*260)))*np.minimum(1,np.minimum(t/.01,(.38-t)/.05))
def platzen(): t=T(.9); return stoss(70,.9)+bp(ns(.9),600,8000)*np.exp(-t*12)*.9+np.pad(ding(1900,.6),(0,len(t)-len(ding(1900,.6))))*.2
def boing2(): return boing(210,.35)
F=dict(wusch=wusch,boing=boing,boing2=boing2,plopp=plopp,stoss=stoss,krach=krach,ding=ding,glocke=glocke,hupe=hupe,muh=muh,jodel=jodel,wind=wind,grollen=grollen,klick=klick,piep=piep,klonk=klonk,platsch=platsch,summen=summen,reiben=reiben,regen=regen,zisch=zisch,quietsch=quietsch,rakete=rakete,riss=riss,schnapp=schnapp,funke=funke)

def tief(d=1.5): t=T(d); return chirp(95*np.exp(-t*1.6)+30)*hk(t,.005,.5)+bp(ns(d),40,300)*np.exp(-t*3)*.6
def rausch(d=3.2): t=T(d); return bp(ns(d),250,6000)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.8)*.8
def hupe2(): t=T(1.3); return sum(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*4*t))*a for f,a in((98,1),(147,.8),(196,.5),(294,.3)))*np.minimum(1,np.minimum(t/.08,(1.3-t)/.25))+bp(ns(1.3),200,900)*.15
def motor(d=1.9): t=T(d); f=70+55*np.minimum(1,t/1.2); return bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))+.3*ns(d),60,1400)*np.minimum(1,np.minimum(t/.1,(d-t)/.4))
def tick(): t=T(.09); return np.sin(2*np.pi*1500*t)*np.exp(-t*70)+bp(ns(.09),2000,6000)*np.exp(-t*160)*.5
def falsch(): t=T(.5); return np.tanh(2*np.sin(2*np.pi*(190-45*(t>.2))*t))*np.minimum(1,np.minimum(t/.01,(.5-t)/.08))*(np.abs(t-.2)>.02)
def glanz(): 
    o=np.zeros(int(1.6*SR))
    for k,f in enumerate((1047,1319,1568,2093,2637)): x=ding(f,1.0); j=int(k*.09*SR); o[j:j+len(x)]+=x*.5
    return o
def steigend(): return steig(150)
def flug(d=2.6): t=T(d); return bp(ns(d),150,1600)*np.sin(np.pi*t/d)**.6+.3*np.sin(2*np.pi*(150+30*np.sin(t))*t)*np.sin(np.pi*t/d)
def jubel(d=2.2): t=T(d); x=sum(bp(ns(d),f,f*1.6)*(.6+.4*np.sin(t*(7+k*2.3)+k)) for k,f in enumerate((420,700,1100,1700))); return x*np.minimum(1,np.minimum(t/.25,(d-t)/.9))
def trommel(d=1.0,f=95): t=T(d); return chirp(f*(1+.7*np.exp(-t*35)))*np.exp(-t*9)+bp(ns(d),150,900)*np.exp(-t*40)*.5
def laute(): # kurzes eigenes Zupfmotiv (Szene mit Musikanten, liegt nicht unter der Stimme)
    o=np.zeros(int(1.0*SR))
    for k,f in enumerate((294,370,440,587)): 
        t=T(.5); x=sum(np.sin(2*np.pi*f*m*t)*a*np.exp(-t*(6+3*m)) for m,a in((1,1),(2,.5),(3,.3),(4,.15))); j=int(k*.13*SR); o[j:j+len(x)]+=x
    return o
def knarr(d=.9): t=T(d); return bp(np.sign(np.sin(2*np.pi*(26+14*np.sin(t*5))*t))*1.0,300,1600)*np.sin(np.pi*t/d)
def schnarch(d=1.0): t=T(d); return bp(ns(d)*(.5+.5*np.sign(np.sin(2*np.pi*34*t))),90,700)*np.sin(np.pi*t/d)
def wiehern(d=.9): t=T(d); f=900-420*t/d+70*np.sin(t*75); return bp(np.tanh(2*chirp(f)),500,3500)*np.sin(np.pi*np.minimum(1,t/d))**.6
def pfiff(d=.5): t=T(d); return np.sin(2*np.pi*(2300*t)+6*np.sin(2*np.pi*28*t))*np.minimum(1,np.minimum(t/.02,(d-t)/.05))
F.update(tief=tief,rausch=rausch,hupe2=hupe2,motor=motor,tick=tick,falsch=falsch,glanz=glanz,steig=steigend,flug=flug,jubel=jubel,trommel=trommel,laute=laute,knarr=knarr,schnarch=schnarch,wiehern=wiehern,pfiff=pfiff)
def norm(x): return x/(np.abs(x).max()+1e-9)
if __name__=='__main__':
  for n in sys.argv[1:]:
    Z=json.load(open(f'zeit_{n}.json')); ev=json.load(open(f'ev_{n}.json')); D=Z['D']; N=int(D*SR); v,r=sf.read(f'vo_{n}.wav'); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v))); fx=np.zeros(N)
    for t,k,g in ev:
        x=norm(F[k]())*g*.24; j=int(max(0,t)*SR)
        if j<N: x=x[:N-j]; fx[j:j+len(x)]+=x
    e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); fx*=1-.45*np.clip(e/.06,0,1); x=v+fx; x[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); sf.write(f'ton_{n}.wav',np.stack([x,x],1),SR); print(n,'ok',round(D,2))
