"""python3 stimme.py <film> ... -> vo_<film>.wav, zeit_<film>.json (Szenen, Untertitel, Mund). Nur Kokoro (kostenlos)."""
import sys,json,re,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
from kokoro_onnx import Kokoro
K=Kokoro('/home/claude/tts/k.onnx','/home/claude/tts/v.bin');R=24000
def sag(v,t,h,s,M=False):
    a,_=K.create(s,voice=v,speed=t,lang='en-gb' if v[0]=='b' else 'en-us'); i=np.where(np.abs(a)>.012)[0]; a=a[max(0,i[0]-300):i[-1]+1400]
    if h: a=librosa.effects.pitch_shift(a,sr=R,n_steps=h,n_fft=1024)
    if M: a=sosfilt(butter(2,[400,3800],'band',fs=R,output='sos'),a)
    a=sosfilt(butter(2,70,'high',fs=R,output='sos'),a); a=a/np.sqrt((a**2).mean())*.12; return np.tanh(a*1.1).astype('f4')
JZ={'1518':'fifteen eighteen','1582':'fifteen eighty two','1628':'sixteen twenty eight','1890':'eighteen ninety'}
def sprech(s):   # Kokoro liest Jahre sonst als Tausender und "lives/live" falsch
    for a,b in JZ.items(): s=s.replace(a,b)
    for a,b in (('October 4','October fourth'),('October 15','October fifteenth'),('October 10','October tenth'),('Canada lives','Canada livz'),('Egypt lives','Egypt livz'),('Canadians live ','Canadians liv ')): s=s.replace(a,b)
    return s
def gruppen(s):
    g=[]
    for q in s.split():
        if g and len(g[-1])<3 and len(' '.join(g[-1]))+len(q)<12 and not re.search(r'[.,?!:]$',g[-1][-1]): g[-1].append(q)
        else: g.append([q])
    return g
T=json.load(open('texte.json'));V=json.load(open('stimmen.json'))
for n in sys.argv[1:] or list(T):
    f=T[n];F=f['fps'];v,te,h=V[f['kanal']];out=np.zeros(R*60,'f4');e=.06;C=[];S=[]
    for k,sz in enumerate(f['S']):
        st=0 if k==0 else e+.05; e=st+.06; zl=[]
        for z in sz['z']:
            w,roh=z[:2];o=z[2] if len(z)>2 else {};s=sprech(o.get('sprich',roh).replace('*','')); a=sag('af_bella',1.05,1,s,True) if w=='M' else sag(v,te,h,s); t=e+o.get('pause',.10 if zl else 0); j=int(t*R); out[j:j+len(a)]+=a; d=len(a)/R-.05; e=t+d
            roh=re.sub(r'\*([^*]+)\*',lambda m:' '.join('*'+q for q in m[1].split()),roh); g=gruppen(roh); hv=[any('*' in q for q in k2) for k2 in g]; g=[[q.replace('*','') for q in k2] for k2 in g]
            zahl=lambda q:sum((3.4 if re.search(r'1[5-8]\d\d',q) else 5) if c.isdigit() else 1 for c in re.sub(r'\W','',q)); l=[sum(zahl(q)+1.6+(3.4 if re.search(r'[.?!:]$',q) else 2 if q[-1]==',' else 0) for q in k2) for k2 in g]; l[-1]-=3; s0=sum(l); u=t
            for k2,x,h1 in zip(g,l,hv):
                b=u+d*x/s0; C.append([round(u,3),round(b+(.14 if k2 is g[-1] else 0),3),re.sub(r'[.,:]+$','',' '.join(k2)).upper(),w,int(h1)]); u=b
            zl.append([w,round(t,3),round(e,3)])
        e+=sz.get('nach',.10); S.append({'id':sz['id'],'t':round(st,3),'z':zl})
    D=round(e*F)/F; out=out[:int(D*R)]; N=round(D*F); M={}
    for sz in S:
        for w,a,b in sz['z']:
            m=M.setdefault(w,[0]*(N+2))
            for i in range(int(a*F),min(N,int(b*F)+1)): q=out[int(i/F*R):int((i+1)/F*R)]; m[i]=round(float(min(1,np.sqrt((q**2).mean()+1e-9)/.2)),3)
    sf.write(f'vo_{n}.wav',out,R); json.dump(dict(D=D,F=F,kanal=f['kanal'],S=S,C=C,M=M),open(f'zeit_{n}.json','w')); print(n,'Dauer',round(D,2),' '.join(f"{s['id']}@{s['t']}" for s in S))
