import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/prod')
from lib import sfx,SR
from scipy.signal import fftconvolve
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(r,'f4').astype('f8')
def ncc(x,t):
    t=t-t.mean();t/=np.sqrt((t**2).sum());c=fftconvolve(x,t[::-1],'valid');e=np.sqrt(np.maximum(fftconvolve(x**2,np.ones(len(t)),'valid'),1e-6));return c/e
o=json.load(open('o.json'));R={}
for i,v in enumerate(o):
    x=load(f'v/{i}.mp4');res={}
    for k,n in(('ding',22050),('tick',2600),('boom',20000)):
        c=ncc(x,sfx(k)[:n]);th={'ding':.33,'tick':.5,'boom':.6}[k];pk=[];c=c.copy()
        while len(pk)<14:
            j=int(c.argmax())
            if c[j]<th:break
            pk.append((round(j/SR,2),round(float(c[j]),2)));c[max(0,j-9000):j+9000]=0
        res[k]=sorted(pk)
    R[i]=res;print(i,v['title'][:38],'ding',res['ding'],'tick',[a for a,_ in res['tick']][:12],'boom',res['boom'])
json.dump(R,open('det.json','w'))
