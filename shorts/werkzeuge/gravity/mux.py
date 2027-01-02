import sys,json,subprocess,os,glob; sys.path[:0]=['/home/claude/prod','/home/claude/tts']; os.chdir('/home/claude/prod')
import numpy as np,soundfile as sf,librosa; from lib import SR; import v2
n,mus,start,out=sys.argv[1:5]; V=os.environ.get('VOICE','am_michael'); G='/home/claude/grav/'; D,ev=json.load(open(G+n+'_ev.json')); N=int(D*SR)
f=sorted(glob.glob('/home/claude/gm/Guessland-Musik/GL Musik '+mus[0]+'*'+mus[1]+'.mp3'))[0]; y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',start,'-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).T
mu=np.zeros((2,N)); m=min(N,y.shape[1]); mu[:,:m]=y[:,:m]; mu=mu/np.sqrt((mu**2).mean()+1e-9)*.09
a,r=sf.read(G+n+'_vo.wav'); a=librosa.resample(a,orig_sr=r,target_sr=SR)[:N]; vo=np.zeros(N); vo[:len(a)]=a
sp=[]
for q in json.load(open(G+f'cap_{n}.json')):
    if sp and q[0]-sp[-1][1]<.12: sp[-1][1]=q[1]
    else: sp.append([q[0],q[1]])
g=np.ones(N); tt=np.arange(N)/SR; luck=[]; prev=0
for a,b in sp+[(D,D)]:   # Musik nie unter der Stimme: nur in Luecken ab 0.5 s
    if a-prev<.5: g[int(prev*SR):int(a*SR)]=0
    g[int(a*SR):int(b*SR)]=0; prev=b
k=int(.12*SR); g=np.convolve(g,np.ones(k)/k,'same'); still=np.zeros(N)
for a,b in sp: still[int(a*SR):int(b*SR)]=1
g*=1-still if sp else 1
fx=np.zeros((2,N))
for t,kn,q in ev:
    z=v2.sfx(kn)*q*.65; j=int(t*SR); z=z[:max(0,N-j)]; fx[:,j:j+len(z)]+=z
x=mu*g+fx*(1-.55*np.convolve(still,np.ones(k)/k,'same'))+vo
x[:,-int(.15*SR):]*=np.linspace(1,0,int(.15*SR)); sf.write(G+n+'.wav',np.tanh(x*1.05).T,SR)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',G+f'fr_{n}/%05d.jpg','-i',G+n+'.wav','-c:v','libx264','-preset','medium','-crf','18','-maxrate','12M','-bufsize','24M','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
