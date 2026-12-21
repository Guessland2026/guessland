import json,subprocess,sys,glob,numpy as np,librosa,cv2,soundfile as sf
sys.path.insert(0,'/home/claude/prod')
from lib import sfx,SR
o=json.load(open('o.json'));R=json.load(open('det.json'));M={}
for f in glob.glob('Guessland-Musik/*.mp3'):
    k=f.split('Musik ')[-1];key=k[0]+k[:-4][-1];y,_=librosa.load(f,sr=SR,mono=False);y=np.atleast_2d(y);m=y.mean(0);h=int(.05*SR)
    r=np.sqrt(np.array([ (m[i:i+h*2]**2).mean() for i in range(0,len(m)-2*h,h)]));db=20*np.log10(r/np.percentile(r,98)+1e-5);on=librosa.onset.onset_strength(y=m,sr=SR,hop_length=512);ot=librosa.times_like(on,sr=SR,hop_length=512)
    if k[0]=='5':
        c=[(db[i:i+20].mean()-db[i-20:i].mean(),i) for i in range(int(20/.05),int(36/.05))];F=max(c)[1]*.05;w=(ot>F-.5)&(ot<F+.5)
    else:
        th=-9 if k[0]!='6' else -14;te=np.where(db>th)[0][-1]*.05;w=(ot>te-1.6)&(ot<te+.1)
    F=float(ot[w][np.argmax(on[w])]);M[key]=(y,F);print(key,'Akzent',round(F,2))
def typ(t):
    if 'color' in t.lower():return '1'
    if 'escape' in t or 'break out' in t:return '5'
    if 'takes the map' in t or 'rules the map' in t or 'vs Mexico vs Canada 🗺' in t:return '4'
    if 'one touch' in t:return '7'
    if 'finish' in t or 'obstacle' in t:return '3'
    if 'survives' in t or 'arena' in t:return '2'
    return '6'
cnt={};L=[]
for i,v in enumerate(o):
    d=R[str(i)];D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v/{i}.mp4'],capture_output=True,text=True).stdout);k=typ(v['title']);bm=[a for a,_ in d['boom'] if a>1]
    if bm:T=bm[-1]
    else:
        c=cv2.VideoCapture(f'v/{i}.mp4');fps=c.get(5);c.set(1,int((D-7)*fps));p=None;best=(0,0);q=int((D-7)*fps)
        while True:
            ok,f=c.read()
            if not ok or q/fps>D-1.5:break
            g=cv2.resize(cv2.cvtColor(f,6),(108,192))[45:150].astype('f4')
            if p is not None:
                e=abs(g-p).mean()
                if e>best[0]:best=(e,q/fps)
            p=g;q+=1
        T=best[1]
    n=cnt.get(k,0);cnt[k]=n+1;key=k+'AB'[n%2];y,F=M[key]
    if F-T<0: key=k+'AB'[(n+1)%2];y,F=M[key]
    N=int(D*SR);s=max(0,int((F-T)*SR));x=y[:,s:s+N];x=np.pad(x,((0,0),(0,max(0,N-x.shape[1]))));x=x/np.sqrt((x**2).mean()+1e-9)*.13
    g=np.ones(N);tk=[]
    if k in'16':
        rv=bm;step=[1,2,3] if k=='1' else [1,2,3,4,5]
        tk=[r-j for r in rv for j in step]
    for a in bm if bm else [T]:
        j=int(a*SR);u=np.arange(N)-j;g*=1-.35*np.exp(-np.maximum(u,0)/SR/.25)*(u>=0)
    x=x*g;fi=int(.02*SR);x[:,:fi]*=np.linspace(0,1,fi);fo=int(.5*SR);x[:,-fo:]*=np.linspace(1,0,fo)
    ev=[(t,'tick',.55) for t in tk if t>0]+[(a,'ding',.45) for a in (bm or [T])]+[(a,'boom',.35) for a in (bm or [T])]+([(0,'whoosh',.35)])
    for t,kn,gg in ev:
        z=sfx(kn)*gg;j=int(t*SR);z=z[:N-j];x[:,j:j+len(z)]+=z
    x=np.tanh(x*1.05);sf.write('m.wav',x.T,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v/{i}.mp4','-i','m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'n/{i}.mp4'],check=True)
    L.append(i);print(i,key,'Aufl.',round(T,2),'Start',round(s/SR,2),v['title'][:45],flush=True)
