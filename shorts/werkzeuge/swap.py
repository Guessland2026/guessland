"""1.1.2027: Guessland "Two flags are SWAPPED". python3 swap.py sw1 sw2 sw3 [-s]   Ergebnis: /home/claude/prod/swap
Eine Flaggenkarte, der Waschbaer vertauscht im Dunkeln zwei Flaggen. 3 Runden, je 4,4 s suchen, dann fliegen die Flaggen heim. Neue Folgen: in SW ergaenzen (Flaggenpaare von Runde zu Runde aehnlicher)."""
import sys,thief; from thief import *
OUT='/home/claude/prod/swap'
# Region, Kartenmitte, Kameras je Runde (Laenge, Breite, Bildbreite km), Paare; Runde 3 immer fast gleiche Flaggen
SW={'sw1':dict(mus='1A',c0=(12,50),cams=[(4.5,47,2900),(18.5,63.5,2250),(17.3,47.6,1050)],paar=[('Spain','Germany'),('Sweden','Finland'),('Slovakia','Slovenia')]),
    'sw2':dict(mus='8A',c0=(-62,-18),cams=[(-58,-22,6300),(-60.5,-27.5,3100),(-75,1.5,2500)],paar=[('Brazil','Argentina'),('Uruguay','Paraguay'),('Colombia','Ecuador')]),
    'sw3':dict(mus='1A',c0=(18,4),cams=[(20,1,9600),(24,5,5300),(-6,14,3000)],paar=[('Egypt','South Africa'),('Nigeria','Kenya'),('Mali','Guinea')])}
HIDE=.7; SEEK=4.4; LOES=1.7; RD=HIDE+SEEK+LOES; DUR=3*RD+.55; FL=.55
HOOK=['Two flags are SWAPPED','He did it AGAIN','These look the SAME']; SAY=['Find both!','Too slow!','Good luck...']
def scheibe(c,code,x,y,d,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.new_path(); c.arc(0,8,d/2+6,0,7); c.set_source_rgba(0,0,.04,.5); c.fill(); sprite(c,flag(code,d),0,0); c.new_path(); c.arc(0,0,d/2,0,7); c.set_source_rgb(1,1,1); c.set_line_width(7); c.stroke(); c.restore()
def run(k,st):
    S=SW[k]; PA=S['paar']; D=dict(c0=S['c0'],cams=S['cams'],end=S['cams'][-1],land=[n for p in PA for n in p]); K=Karte(D); ev=[]
    for i in range(3):
        a=i*RD; r=a+HIDE+SEEK; ev+=[(a,'whoosh',.9),(a+HIDE,'pop',.9)]+([(a+.02,'wrong',.35)] if i else [])+[(r-j,'tick',.9) for j in (3,2,1)]+[(r,'whoosh',.8),(r+FL,'ding',.9),(r+FL,'boom' if i==2 else 'pop',.7)]
    def cam(t):
        i=min(2,int(t/RD)); u=t-i*RD; x,y,w=K.cams[i]; z=1-.05*sm((u-HIDE)/SEEK)
        if i and u<HIDE: p=K.cams[i-1]; q=sm(u/(HIDE*.9)); return (p[0]+(x-p[0])*q,p[1]+(y-p[1])*q,p[2]*.95*(w/p[2]/.95)**q)
        return (x,y,w*z)
    def frame(c,t):
        i=min(2,int(t/RD)); u=t-i*RD; A,B=PA[i]; r=u-HIDE-SEEK; x,y,w=cam(t); f=W/w; B_=K.bg(x,y,w); c.set_source_surface(surf(grade(B_[0])),0,0); c.paint(); rel=relsurf(micro(B_[1],w,(x,y)),1.5)
        tausch=HIDE*.45<=u and r<FL; loes=r>=0; P={}
        for m,Z in K.L.items():
            Q=[q for q in (pts(z,(x,y),f,CY) for z in Z) if q is not None and len(q)>2]
            if Q: P[m]=Q
        al=[q for m,Q in P.items() for q in Q if max(np.ptp(q[:,0]),np.ptp(q[:,1]))>6]; shadow(al,7,16,12,.65,c)
        for d in (9,6,3): c.save(); c.translate(0,d); allp(c,al); c.set_source_rgb(.30,.20,.10); c.fill(); c.restore()
        c.set_line_join(C.LINE_JOIN_ROUND); fl=dict(FN)
        if tausch: fl[A],fl[B]=FN[B],FN[A]
        for m,Q in P.items():
            code=fl.get(m); c.save(); allp(c,Q); c.clip()
            if code: cover(c,code,bbox(Q),.95); mult(c,rel,.8); c.set_source_rgba(.02,.04,.12,.06 if not loes else .58 if m not in (A,B) else 0); c.paint()
            c.restore(); allp(c,Q); c.set_source_rgba(0,0,.05,.35); c.set_line_width(5.5); c.stroke_preserve(); c.set_source_rgba(1,1,1,.8); c.set_line_width(2); c.stroke()
        lab={}; ort={n:(W/2+(K.mid[n][0]-x)*f,CY+(K.mid[n][1]-y)*f) for n in (A,B)}
        if loes:
            for n in (A,B): raised(c,P[n],fl[n],rel,.5+.5*math.exp(-4*max(0,r-FL)),t,None,1,(r-FL-.05)/.7 if r>FL else None)
            if r<FL: # Flaggen fliegen im Bogen heim
                q=sm(r/FL)
                for n,o,s_ in ((A,B,1),(B,A,-1)):
                    (x0,y0),(x1,y1)=ort[o],ort[n]; l=math.hypot(x1-x0,y1-y0)+1; h=170*math.sin(math.pi*q); scheibe(c,FN[n],x0+(x1-x0)*q+(y1-y0)/l*h,y0+(y1-y0)*q-(x1-x0)/l*h,150,s_*q*6.28)
            else:
                e=r-FL
                for n in (A,B):
                    X,Y=ort[n]; shock(c,X,Y,e,GOLD,300) if e<1 else None; sparks(c,X,Y,e,len(n),50) if e<1 else None; lab[n]=[min(W-215,max(215,X)),min(1215,bbox(P[n])[3]+62)]
                a_,b_=lab[A],lab[B]
                if abs(a_[1]-b_[1])<95 and abs(a_[0]-b_[0])<430: (a_ if a_[1]<b_[1] else b_)[1]-=100
        else:
            dk=(1 if (i==0 or u>.10) else u/.10)*(1-sm((u-HIDE+.10)/.16))
            if dk>0:
                q=u/HIDE; ri=1 if i%2==0 else -1; X=(W*.40+q*W*.62) if i==0 else (-140+q*(W+280)); X=X if ri>0 else W-X; Y=1190-60*math.sin(math.pi*q)
                g=C.RadialGradient(X,Y-250,90,X,Y-250,620); g.add_color_stop_rgba(0,.02,.03,.10,.15*dk); g.add_color_stop_rgba(.55,.01,.02,.07,.45*dk); g.add_color_stop_rgba(1,.005,.01,.04,.80*dk); c.set_source(g); c.paint()
                if u<HIDE-.02:
                    dieb(c,X,Y,1.45,t+.06,ri,1,'?')
                    for s_ in (0,1): # zwei verdeckte Flaggen kreisen ueber ihm
                        an=q*7+math.pi*s_; fx,fy=X+230*math.cos(an),Y-690+70*math.sin(an); c.new_path(); c.arc(fx,fy,62,0,7); c.set_source_rgb(*(GOLD if s_ else LC[2])); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(8); c.stroke(); text(c,'?',fx,fy+30,84,(.05,.08,.18))
            if 0<u-HIDE+.05<.22: c.set_source_rgba(1,.96,.85,.5*(1-(u-HIDE+.05)/.22)); c.paint()
        g=C.LinearGradient(0,1230,0,H); g.add_color_stop_rgba(0,.01,.02,.07,0); g.add_color_stop_rgba(.45,.01,.02,.07,.72); g.add_color_stop_rgba(1,.01,.02,.07,.94); c.set_source(g); c.rectangle(0,1230,W,H-1230); c.fill(); TX,TY=205,1560
        if u>=HIDE-.02:
            s_=u-HIDE; dieb(c,TX,TY+(1-back(s_/.3))*420,.72,t,1,0,2 if not loes else 0,1)
            if .35<s_<1.95: blase(c,SAY[i],TX+105,TY-250,min((s_-.35)/.25,(1.95-s_)/.15))
            if not loes: ring(c,840,1450,-r/SEEK,max(1,int(math.ceil(-r-.0001))),r=92)
        for n in lab:
            if lab[n][0]<430 and lab[n][1]>1110: lab[n][0]=430   # nicht hinter den Waschbaeren
            pill(c,SHOW.get(n,n),*lab[n],58,flagcode=FN[n],sc=back((r-FL)/.25))
        c.set_source(TOP); c.rectangle(0,0,W,560); c.fill(); last=i==2 and r>FL
        ti,su,co=(('Did you get all 3?','Comment your score!',GOLD) if last else (f'{SHOW.get(A,A)} + {SHOW.get(B,B)}','Did you see it?',GREEN)) if loes else (HOOK[i] if u<HIDE+1.4 else 'Which TWO got swapped?',f'LEVEL {i+1}: {LV[i]}',LC[i])
        v3.head(c,ti,su,co,last); v3.dots(c,[FN[p[0]] for p in PA],i+(1 if loes else 0),i)
        if last: brand(c,1640)
    m0=v2.music; v2.music=lambda _:m0(S['mus'])
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,2*RD+HIDE+SEEK+FL,'8',k,st and [0,.4]+[i*RD+q for i in range(3) for q in (1.3,4.9,HIDE+SEEK+.27,HIDE+SEEK+1.2)])
    v2.music=m0
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: run(k,s)
