# Effektspur ohne Musik: Riser vor jedem Schnitt, Impact darauf
import sys,numpy as np,re,types,ast,wave
src=open('../g/shorts/werkzeuge/lib.py').read(); a=src.index('def _add'); 
ns={'np':np,'SR':44100}; exec("def _env(n,d): return np.exp(-np.arange(n)/SR/d)",ns)
exec(src[a:src.index('def mit_riser')],ns); SR=44100; sfx=ns['sfx']
def bau(out,dur,ev):
    x=np.zeros(int(dur*SR))
    for t,k,g in ev:
        z=sfx(k)*g; j=int(t*SR); z=z[:max(0,len(x)-j)]; x[j:j+len(z)]+=z
    x=np.tanh(x)*.8; x[-3000:]*=np.linspace(1,0,3000)
    with wave.open(out,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32000).astype('<i2').tobytes())
def cut(ts): return [e for t in ts for e in((t-1.1,'riser',.7),(t,'impact',.8))]
B=60/104;S=8*B
bau('stronger.wav',5*S,[(0,'impact',.6)]+cut([S*i for i in range(1,5)])+[(S+4*B,'impact',.7),(3*S+2*B,'boom',.8),(3*S+6*B,'boom',.8),(4*S+4*B,'impact',.9),(4*S+4*B,'ding',.5)])
R=60/86*4
bau('bottom.wav',8*R,[(0,'whoosh',.8)]+cut([2*R,6*R])+[(2*R+i*.8*R,'whoosh',.8) for i in range(1,5)]+[(2*R+i*.8*R+.4,'ding',.4) for i in range(0,5)]+[(6*R+.05+i*60/86*1.05,'boom',.4) for i in range(7)])

b=60/144;A=12*b
bau('heaven.wav',4*A,[(0,'whoosh',.8)]+[(i*b+b/2,'tick',.0) for i in range(8)]+[(b*(i+.5),'boom',.35) for i in range(8)]+cut([A,2*A,3*A])+[(2*A+4*b*k,'impact',.9) for k in(1,2)]+[(3*A+2*b,'ding',.5),(3*A+4*b-1.1,'riser',.8),(3*A+4*b,'impact',.8),(3*A+4*b,'ding',.6),(3*A+8*b,'ding',.6)])
b=60/136;A=8*b
bau('fotos.wav',48*b,[(0,'whoosh',.8)]+cut([A*i for i in range(1,5)])+[(4*A+2*b*i,'tick',1.4) for i in range(8)]+[(4*A+2*b*i+.05,'whoosh',.5) for i in range(8)])

R=60/76*4;q=R/4
def c2(ts): return [e for t in ts for e in((t-.9,'whoosh',.5),(t,'boom',.55))]
bau('headlines.wav',8*R,[(0,'whoosh',.7)]+[(.35+i*.21,'pop',.45) for i in range(12)]+c2([R*i for i in range(1,8)])+[(R+1.05,'riser',.6),(R+2.1,'ding',.5)]+[(2*R+.35+j*.92+.42,'impact',.75) for j in range(3)]+[(3*R+i*.17,'tick',.8) for i in range(16)]+[(7*R-1.1,'riser',.7),(7*R,'impact',.8),(7*R+1.2,'ding',.5)])
