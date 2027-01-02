"""Stimme + Untertitel: python3 stimme.py <film> -> <film>_vo.wav, cap_<film>.json, zeit_<film>.json (Anfang/Ende je Satz; im Film als SATZ).
Zeit in stimme.json: Zahl = frühestens ab Sekunde, Text wie "+.4" = Pause nach dem Satz davor."""
import sys,json,re,numpy as np,soundfile as sf; sys.path.insert(0,'/home/claude/tts'); from say import say
G='/home/claude/grav/'
for n in sys.argv[1:]:
    e=0;C=[];Z=[];out=np.zeros(24000*40,'f4')
    for t,s in json.load(open(G+'stimme.json'))[n]:
        a,r=say(s,'am_michael',1.12); a=a/np.sqrt((a**2).mean())*.13; t=max(e+float(t) if isinstance(t,str) else t,e+.08); j=int(t*r); out[j:j+len(a)]+=a; d=len(a)/r-.06; e=t+d; Z.append([round(t,3),round(e,3)])
        w=s.split(); g=[];
        for q in w:
            if g and len(' '.join(g[-1]))+len(q)<12 and len(g[-1])<3 and not re.search(r'[.,?!:]$',g[-1][-1]): g[-1].append(q)
            else: g.append([q])
        L=[sum(len(re.sub(r'\W','',q))+1.6+(3.2 if re.search(r'[.,?!:]$',q) else 0) for q in k) for k in g]; L[-1]-=3; T=sum(L); u=t
        for k,l in zip(g,L): v=u+d*l/T; C.append([round(u,3),round(v+(.25 if k is g[-1] else 0),3),re.sub(r'[.,:]$','',' '.join(k)).upper(),int(k is g[-1])]); u=v
        print(n,round(t,2),round(e,2),s)
    sf.write(G+n+'_vo.wav',out[:int((e+.1)*24000)],24000); json.dump(C,open(G+f'cap_{n}.json','w')); json.dump(Z,open(G+f'zeit_{n}.json','w'))
