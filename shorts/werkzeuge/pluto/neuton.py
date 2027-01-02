# neuton.py nr: Stimme mit neuer Aussprache genau in die alten Zeiten setzen (Bild bleibt)
import sys,json,numpy as np,soundfile as sf,librosa
sys.argv=[sys.argv[0]]+sys.argv[1:]
import stimme as S
n=sys.argv[1];Z=json.load(open(f'zeit_{n}.json'));T=json.load(open('texte.json'))[n];R=24000;out=np.zeros(int(Z['D']*R),'f4')
for a,b in zip(T,Z['S']):
    for z,(w,t0,t1,_) in zip(a['z'],b['z']):
        x=S.sag(w,z[1].replace('*',''),z[2].get('w',0));L=t1-t0+.05;r=len(x)/R/L;print(a['id'],round(r,3));x=librosa.effects.time_stretch(x,rate=r) if abs(r-1)>.004 else x
        j=int(t0*R);x=x[:len(out)-j];out[j:j+len(x)]+=x
sf.write(f'vo_{n}.wav',out,R)
