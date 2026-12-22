"""Erzeugt bild/hoehe.png: ab welchem Meeresanstieg (halbe Meter, 8 Bit) jede Stelle vom Ozean aus ueberflutet wird.
Quelle Hoehen: ITU-R P.1511-2 (1/12 Grad), enthalten im pip-Paket itur (v2_topo.npz). Nur noetig, wenn das Bild neu erzeugt werden soll."""
import numpy as np,cv2,sys
T=np.load(sys.argv[1])['arr_0'].astype('f4')[1:-2,1:-3]   # 90..-90, -180..180, 1/12 Grad
E=np.where(T<100,100,T).astype('f4'); done=np.zeros(T.shape,bool)
for L in range(0,101):
    m=(T<=L).astype('u1'); m3=np.concatenate([m,m[:,:60]],1); n,lab=cv2.connectedComponents(m3,connectivity=8); k=lab[1080,360]  # Suedatlantik/Pazifik: sicherer Ozeanpunkt
    ok=(lab==k)[:,:T.shape[1]]; ok[:,:60]|=(lab==k)[:,T.shape[1]:]; neu=ok&~done; E[neu]=L; done|=ok
cv2.imwrite(sys.argv[2],np.clip(E*2,0,255).astype('u1')); print('ok',done.mean())
