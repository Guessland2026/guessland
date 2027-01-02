"""Stimmen und Zeitplan: python3 stimme.py <nr> ... -> vo_<nr>.wav, zeit_<nr>.json
texte.json: je Szene id, p (Wert im Messgeraet), z = Zeilen [Sprecher, Text, {w: Wut 0-3}]
N = Erzaehler. Die Figuren sagen nur ihren Running Gag."""
import sys,json,re,os,numpy as np,soundfile as sf
import librosa
from scipy.signal import butter,sosfilt
from kokoro_onnx import Kokoro
K=Kokoro('/home/claude/tts/k.onnx','/home/claude/tts/v.bin');R=24000;FPS=24
from klang import klang
STIMME_D=(K.get_voice_style('am_onyx')*.5+K.get_voice_style('am_michael')*.5).astype('f4')  # Adrians Wahl 2.1.2027, immer diese
LAUT={'Neuer':'Noyer','Merckx':'Mairks','Pierluigi':'Pierlooeegee','Kipchoge':'Kipchogay'}
# Lautschrift nach dem Umwandeln ersetzen (falsch gelesene Namen)
PHON={'ʃˈækwɪl':'ʃəkˈiːl','sˈɪmoʊn':'sɪmˈoʊn','hˈæneɪwəld':'hˈɑːnəvˌɑːlt','nˈeɪdəl':'nədˈɑːl'}
# Stimme, Tempo, Tonhoehe in Halbtoenen
V={'N':('bm_george',1.13,-.6),'P':('am_michael',1.10,-.3),'R':('am_puck',.92,-2.5),'B':('im_nicola',.95,-1),'K':('bm_lewis',.95,1.5),'W':('am_echo',.95,3.5),'M':('af_heart',1.1,1)}
def sag(w,s,wut,laut=None):   # laut = Lautschrift, wenn Kokoro etwas falsch liest

    v,t,h=V[w]; 
    if w=='P':
        for q,r in LAUT.items(): s=s.replace(q,r)
        laut=K.tokenizer.phonemize(s,'en-us')
        for q,r in PHON.items(): laut=laut.replace(q,r)
        a,_=K.create(laut,voice=STIMME_D,speed=1.08+[0,.02,.05,.09][wut],lang='en-us',is_phonemes=True)
        i=np.where(np.abs(a)>.01)[0]; return np.clip(klang(a[max(0,i[0]-200):i[-1]+1500])*(1+.06*wut),-.98,.98)
    if w in 'NP': t+=[0,.03,.07,.1][wut]; h+=[0,.5,1.5,2.4][wut]
    if w=='P':
        for q,r in LAUT.items(): s=s.replace(q,r)
        s=s.replace('...',','); laut=K.tokenizer.phonemize(s,'en-us')
        for q,r in PHON.items(): laut=laut.replace(q,r)
    a,_=K.create(laut or s,voice=v,speed=t,lang='en-gb' if v[0]=='b' else 'en-us',is_phonemes=bool(laut))
    i=np.where(np.abs(a)>.012)[0]; a=a[max(0,i[0]-300):i[-1]+1400]
    if h: a=librosa.effects.pitch_shift(a,sr=R,n_steps=h,n_fft=1024)
    if w=='M': a=sosfilt(butter(2,[400,3800],'band',fs=R,output='sos'),a)
    a=sosfilt(butter(2,75,'high',fs=R,output='sos'),a)
    a=a/np.sqrt((a**2).mean())*.12*(1+.12*wut if w in 'NP' else .95)
    a=np.tanh(a*(1+.25*wut))/(1+.12*wut); return a.astype('f4')
def gruppen(s):
    g=[]
    for q in s.split():
        if g and len(g[-1])<2 and len(g[-1][0])+len(q)<11 and not re.search(r'[.,?!:]$',g[-1][-1]): g[-1].append(q)
        else: g.append([q])
    return g
if __name__=='__main__':
  T=json.load(open('texte.json'))
  for n in sys.argv[1:]:
    out=np.zeros(R*60,'f4');e=.10;C=[];S=[];L=[]
    for k,sz in enumerate(T[n]):
        st=0 if k==0 else e+sz.get('vor',.10); e=st+(.10 if k==0 else .07); zl=[]
        for z in sz['z']:
            w,roh=z[:2];s=roh.replace('*','');o=z[2] if len(z)>2 else {}; a=sag(w,s,o.get('w',0),o.get('laut')); t=e+o.get('pause',.06 if zl else 0); j=int(t*R); out[j:j+len(a)]+=a; d=len(a)/R-.05; e=t+d
            g=gruppen(roh.replace('.*','*.').replace('!*','*!').replace('?*','*?')); stark=[any('*' in q for q in k2) for k2 in g]; g=[[q.replace('*','') for q in k2] for k2 in g]; l=[sum(len(re.sub(r'\W','',q))+1.5+(3.6 if re.search(r'[.?!:]$',q) else 2 if q[-1]==',' else 0) for q in k2) for k2 in g]; l[-1]-=3; s0=sum(l); u=t
            for k2,x,h1 in zip(g,l,stark):
                v=u+d*x/s0; C.append([round(u,3),round(v+(.12 if k2 is g[-1] else 0),3),re.sub(r'[.,:]$','',' '.join(k2)).upper(),w,int(h1),o.get('w',0)]); u=v
            zl.append([w,round(t,3),round(e,3),o.get('w',0)])
        e+=sz.get('nach',.12); S.append({'id':sz['id'],'p':sz['p'],'t':round(st,3),'z':zl}); 
    D=round((e-.05)*FPS)/FPS; out=out[:int(D*R)]
    # Huellkurve je Bild und Sprecher fuer den Mund
    N=round(D*FPS); M={w:[0]*N for w in V}
    for sz in S:
        for w,a,b,_ in sz['z']:
            for i in range(int(a*FPS),min(N,int(b*FPS)+1)):
                q=out[int(i/FPS*R):int((i+1)/FPS*R)]; M[w][i]=round(float(min(1,np.sqrt((q**2).mean()+1e-9)/.2)),3)
    M={w:v for w,v in M.items() if max(v)>0}
    sf.write(f'vo_{n}.wav',out,R); json.dump({'D':D,'S':S,'C':C,'M':M},open(f'zeit_{n}.json','w'))
    print(n,'Dauer',D,' '.join(f"{s['id']}@{s['t']}" for s in S))
