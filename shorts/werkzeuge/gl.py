import sys,random; from lib import *; import geo,arena
from shapely.geometry import Polygon,box
CODE={'France':'fr','Germany':'de','Spain':'es','Italy':'it','Poland':'pl','Japan':'jp','Norway':'no','Brazil':'br','Argentina':'ar','Mexico':'mx','India':'in','Egypt':'eg','Kenya':'ke','Peru':'pe','Thailand':'th','South Korea':'kr','Turkey':'tr','Portugal':'pt','Ukraine':'ua','Romania':'ro','Iran':'ir','Nigeria':'ng','Colombia':'co','Saudi Arabia':'sa','Mongolia':'mn','Paraguay':'py','Laos':'la','Zambia':'zm','Kazakhstan':'kz','Hungary':'hu','Austria':'at','Bolivia':'bo','Vietnam':'vn','South Africa':'za','Sweden':'se','Greece':'gr','Uruguay':'uy','Nepal':'np','Chad':'td','Ecuador':'ec','Canada':'ca','USA':'us','England':'gb-eng','Morocco':'ma','Australia':'au','New Zealand':'nz','Netherlands':'nl','Belgium':'be','Croatia':'hr','Denmark':'dk'}
Z=dict(z1=['Spain','Thailand','Paraguay'],z2=['Turkey','Peru','Laos'],z3=['Vietnam','Romania','Zambia'],z4=['Mexico','Kenya','Nepal'],z5=['Sweden','Iran','Uruguay'],z6=['South Korea','Colombia','Chad'],z7=['Egypt','Poland','Bolivia'],z8=['Argentina','Saudi Arabia','Hungary'],z9=['Germany','Nigeria','Mongolia'],zz=['Greece','Ecuador','Austria'])
B=dict(b1=(['Brazil','Argentina','Germany'],11),b2=(['Japan','Mexico','Italy'],22),b3=(['USA','Canada','Australia'],33),b4=(['England','France','Spain'],44),b5=(['Netherlands','Belgium','Croatia'],55),b6=(['Morocco','Portugal','South Korea'],66),b7=(['Mexico','USA','Brazil'],77),b8=(['Sweden','Norway','Denmark'],88),b9=(['Germany','Italy','France'],99),bb=(['Colombia','Peru','Argentina'],111))
BGS=['karte','vulkan','wasserfall','stadt','aurora','wueste','ballon']
def bgof(i): return bg_img(R+f'img/{BGS[i%len(BGS)]}.jpg',.42,blur=1.2)
G=None
def zoom(k,stills=None):
    global G
    G=G or geo.load('50m'); idx=list(Z).index(k); names=Z[k]; bg=bgof(idx); RD=8.4; TI=1.4; dur=TI+3*RD+2.6; lv=['EASY','MEDIUM','HARD']; X0,Y0,S=60,440,960; sc=[]
    for n in names:
        g,c0=geo.shape(G[n],700); a,b,c_,d=g.bounds; size=max(c_-a,d-b); far=size*2.3; big=max(geo.polys(g),key=lambda p:p.area); co=np.array(big.exterior.coords); rnd=random.Random(k+n);
        # Start: markantes Grenzstueck
        p0=co[rnd.randrange(len(co))]; ctr=((a+c_)/2,(b+d)/2); L=[]
        for m,r in G.items():
            ps=[]
            for q in r:
                if len(q)<4: continue
                la,lo=math.radians(q[:,1].mean()),math.radians(q[:,0].mean()-c0[0]); f0=math.radians(c0[1])
                if math.sin(f0)*math.sin(la)+math.cos(f0)*math.cos(la)*math.cos(lo)<-.1: continue
                z=geo.laea(q,*c0)
                if z[:,0].max()<ctr[0]-far or z[:,0].min()>ctr[0]+far or z[:,1].max()<ctr[1]-far or z[:,1].min()>ctr[1]+far: continue
                if np.abs(np.diff(z,axis=0)).max()>4000: continue
                ps.append(z)
            if ps: L.append((m==n,ps))
        L.sort(key=lambda x:x[0]); sc.append((n,L,p0,ctr,size))
    ev=[(0,'whoosh',.8)]
    for i in range(3):
        t=TI+i*RD; ev+=[(t,'whoosh',.6)]+[(t+1+j,'tick',1.1) for j in range(5)]+[(t+6,'ding',1),(t+6,'boom',.5)]
    def mapd(c,s,u):
        n,L,p0,ctr,size=s; e=u*u*(3-2*u); w=size*.16*(1.45/.16)**e; q=(w-size*.16)/(size*1.29); x=p0[0]+(ctr[0]-p0[0])*q; y=p0[1]+(ctr[1]-p0[1])*q; f=S/w
        c.save(); rr(c,X0,Y0,S,S,40); c.clip(); c.set_source_rgb(.05,.14,.27); c.paint()
        for me,ps in L:
            for z in ps:
                X=X0+S/2+(z[:,0]-x)*f; Y=Y0+S/2+(z[:,1]-y)*f
                if X.max()<X0 or X.min()>X0+S or Y.max()<Y0 or Y.min()>Y0+S: continue
                step=max(1,int(len(X)/900)); c.move_to(X[0],Y[0])
                for a,b in zip(X[1::step],Y[1::step]): c.line_to(a,b)
                c.close_path()
            c.set_source_rgb(*(GOLD if me else (.22,.34,.50))); c.fill_preserve(); c.set_source_rgba(*((.08,.1,.2) if me else (.62,.74,.88)),.9); c.set_line_width(4 if me else 2.5); c.stroke()
        c.restore(); rr(c,X0,Y0,S,S,40); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
    def draw(c,t):
        c.set_source_surface(bg,0,0); c.paint(); i=int((t-TI)//RD)
        if t<TI:
            header(c,'gl','Guess before it zooms out','3 countries. Level 3 is brutal'); mapd(c,sc[0],0); p=back(t/.4); text(c,'Name the gold country',W/2,1530,66*max(.1,p),WHITE,outline=10); return
        if i>2:
            header(c,'gl','How many did you get?','0, 1, 2 or all 3?',GOLD); q=t-TI-3*RD; mapd(c,sc[2],1)
            for j in range(3): sprite(c,flag(CODE[names[j]],180),W/2+(j-1)*230,1210,max(.01,back((q-j*.12)/.4)))
            endcard(c,'gl',q-.35,1530) if q>.35 else None; return
        u=t-TI-i*RD; n=names[i]; header(c,'gl','Which country is this?',f'Level {i+1} of 3 - {lv[i]}',[GREEN,GOLD,RED][i]); mapd(c,sc[i],min(1,u/5.8))
        if u<6:
            left=max(0,1-u/6); rr(c,X0,1440,S,26,13); c.set_source_rgba(1,1,1,.18); c.fill()
            if left>.03: rr(c,X0,1440,S*left,26,13); c.set_source_rgb(*GOLD); c.fill()
            k_=6-int(u); f=u%1; text(c,str(min(5,k_)),W/2,1600,130*(1.2-.2*ease(f*3)),WHITE,outline=10)
        else: pill(c,n,W/2,1530,76,flagcode=CODE[n],sc=back((u-6)/.4))
    render(f'/home/claude/prod/out/gl_{k}.mp4',dur,draw,ev,400+idx*7,stills and [.8,TI+1.2,TI+3.5,TI+7,TI+RD+3,TI+2*RD+7,dur-.5]); print(k,round(dur,1),flush=True)
def battle(k,stills=None):
    names,seed=B[k]; idx=list(B).index(k); bg=bgof(idx+3); N=11; r=33; X0,Y0,X1,Y1=50,400,1030,1330; TI=2.0
    best=None
    for s in range(seed*100,seed*100+400):
        g=np.random.default_rng(s); P=[];T=[]
        cs=[(270,620),(810,620),(540,1110)]; g.shuffle(cs)
        for a in range(3):
            for j in range(N):
                for _ in range(500):
                    p=np.array(cs[a])+g.uniform(-190,190,2)
                    if X0+r<p[0]<X1-r and Y0+r<p[1]<Y1-r and all(np.hypot(*(p-q))>2*r+1 for q in P): break
                P.append(p); T.append(a)
        P=np.array(P); T=np.array(T); an=g.uniform(0,2*np.pi,len(P)); Vv=np.stack([np.cos(an),np.sin(an)],1)*430; F=[(P.copy(),T.copy())]; E=[]; dt=1/60; win=None
        for f in range(60*34):
            P=P+Vv*dt
            for ax,(lo,hi) in enumerate(((X0+r,X1-r),(Y0+r,Y1-r))):
                m=P[:,ax]<lo; P[m,ax]=lo; Vv[m,ax]=abs(Vv[m,ax]); m=P[:,ax]>hi; P[m,ax]=hi; Vv[m,ax]=-abs(Vv[m,ax])
            D=P[:,None]-P[None]; d=np.sqrt((D**2).sum(2)); ii,jj=np.where(np.triu(d<2*r,1))
            for i,j in zip(ii,jj):
                n=D[i,j]/max(d[i,j],1e-6); o=(2*r-d[i,j])/2; P[i]+=n*o; P[j]-=n*o; v=np.dot(Vv[i]-Vv[j],n)
                if v<0: Vv[i]-=v*n; Vv[j]+=v*n
                if T[i]!=T[j]:
                    w=T[i] if (T[i]+1)%3==T[j] else T[j]; l=j if w==T[i] else i; T[l]=w; E.append((f*dt,l))
            sp=np.linalg.norm(Vv,axis=1,keepdims=True); tgt=430+min(1,f/900)*260; Vv=Vv/np.maximum(sp,1)*tgt
            F.append((P.copy(),T.copy()))
            if len(set(T))==1: win=T[0]; F.append((P.copy(),T.copy())); break
        if win is None: continue
        L=len(F)/60
        if not 14<=L<=23: continue
        # Fuehrungswechsel = spannend
        cn=np.array([[np.sum(t==a) for a in range(3)] for _,t in F]); lead=cn.argmax(1); ch=np.sum(np.diff(lead)!=0); low=cn[:,win].min(); sc=ch*1.0+(6-min(low,6))*2
        if best is None or sc>best[0]: best=(sc,F,E,win,cn,s)
        if s>seed*100+45 and best: break
    sc,F,E,win,cn,s=best; L=len(F)/60; dur=TI+L+3.6; print(k,'seed',s,'len',round(L,1),'winner',names[win],'min',cn[:,win].min(),'score',sc,flush=True)
    ev=[(0,'whoosh',.8)]+[(.65*j,'tick',1) for j in range(3)]; last=-1
    for t,_ in E:
        if t-last>.07: ev.append((TI+t,'pop',.55)); last=t
    ev+=[(TI+L,'boom',.9),(TI+L+.05,'ding',1)]; hit={}
    COL=[(.98,.80,.25),(.45,.80,1),(.96,.42,.42)]
    def balls(c,f):
        P,T=F[f]
        for i,(p,a) in enumerate(zip(P,T)):
            h=[f/60-t for t,l in E if l==i and 0<=f/60-t<.3]; z=1+(.45*(1-h[-1]/.3) if h else 0); k_=CODE[names[a]]; arena.F[k_]=(names[a],COL[a]); v_=(p-F[max(0,f-1)][0][i])*60
            if h: sprite(c,arena.soft(200,COL[a],1),p[0],p[1],1,1-h[-1]/.3)
            arena.draw_ball(c,k_,p[0],p[1],r+3,v_[0],v_[1],z)
    def bar(c,f):
        x=60
        for a in range(3):
            w=960*cn[f][a]/(3*N)
            if w>1: c.rectangle(x,1362,w,44); c.set_source_rgb(*COL[a]); c.fill();
            x+=w
        for a in range(3):
            X=W/2+(a-1)*310; al=1 if cn[f][a] else .3; sprite(c,flag(CODE[names[a]],84),X-50,1475,1,al); text(c,str(cn[f][a]),X+12,1500,72,WHITE,False,al,align=-1)
    def rule(c,y):
        x=W/2-400
        for a in range(3):
            X=W/2+(a-1)*320; sprite(c,flag(CODE[names[a]],62),X-92,y); text(c,'beats',X,y+11,32,GOLD,False); sprite(c,flag(CODE[names[(a+1)%3]],62),X+92,y)
    def draw(c,t):
        c.set_source_surface(bg,0,0); c.paint(); f=int(min(max(0,(t-TI)*60),len(F)-1)); fin=t>=TI+L
        if not fin: header(c,'gl','One touch and you switch!','Who takes over everyone?')
        else: header(c,'gl',f'{names[win]} takes it all!','Was that your pick?',GREEN)
        rr(c,X0-8,Y0-8,X1-X0+16,Y1-Y0+16,30); c.set_source_rgba(.03,.06,.14,.80); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke(); balls(c,f); bar(c,f)
        if t<TI:
            rr(c,120,750,840,260,40); c.set_source_rgba(.03,.06,.14,.93); c.fill(); text(c,'Pick your country!',W/2,880,84,GOLD,maxw=760); text(c,str(3-int(t/.67)),W/2,975,74,WHITE,False)
        if not fin: rule(c,1585)
        else:
            q=t-TI-L; arena.F[CODE[names[win]]]=(names[win],COL[win]); arena.draw_ball(c,CODE[names[win]],W/2,860,220,z=max(.01,back(q/.5))); arena.confetti(c,q)
            if q>1.3: endcard(c,'gl',q-1.3,1530,'Subscribe for the next battle')
    arena.output(f'gl_{k}',dur,draw,ev,'GL Musik 7 Laenderduell A.mp3',stills and [1,TI+L*.4,TI+L*.85,dur-.5])
if __name__=='__main__':
    s=('-s' in sys.argv) or None
    for k in [a for a in sys.argv[1:] if a!='-s'] or [*Z,*B]: (zoom if k[0]=='z' else battle)(k,s)
