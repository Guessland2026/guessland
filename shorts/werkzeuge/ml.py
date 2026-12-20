import sys; from lib import *; import geo,cv2
from shapely import affinity
from shapely.ops import unary_union
G=geo.load('50m')
CC={'France':'fr','Germany':'de','Spain':'es','Italy':'it','United Kingdom':'gb','Poland':'pl','Japan':'jp','Norway':'no','Sweden':'se','Finland':'fi','Portugal':'pt','Greece':'gr','Romania':'ro','Turkey':'tr','Ukraine':'ua','Austria':'at','Switzerland':'ch','Ireland':'ie','Iceland':'is','Hungary':'hu','Denmark':'dk','Netherlands':'nl','Belgium':'be','Egypt':'eg','Mexico':'mx','India':'in','Thailand':'th','South Korea':'kr','New Zealand':'nz','Cuba':'cu','Kenya':'ke','Peru':'pe','Colombia':'co','Nigeria':'ng','South Africa':'za','Pakistan':'pk','Iran':'ir','Saudi Arabia':'sa','Vietnam':'vn','Philippines':'ph','Morocco':'ma','Croatia':'hr','Czechia':'cz','Bulgaria':'bg','Madagascar':'mg','Argentina':'ar','Chile':'cl','Uruguay':'uy','Ecuador':'ec','Bangladesh':'bd','Greenland':'gl','Australia':'au','Malaysia':'my'}
COL=[(.93,.36,.27),(.98,.74,.25),(.25,.70,.40),(.36,.68,.90),(.62,.45,.85),(.95,.55,.30),(.30,.75,.70),(.90,.45,.60)]
V=dict(
 au=('Australia','Australia','au',['India','Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Greece','Portugal','Austria','Ireland','Iceland'],1),
 br=('Brazil','Brazil','br',['Mexico','Turkey','France','Spain','Germany','Sweden','Japan','Italy','United Kingdom','Poland','Romania','Greece','Portugal','Ireland'],2),
 us=('United States of America','the mainland USA','us',['Peru','Egypt','Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Greece','Portugal','Ireland','Austria'],3),
 ru=('Russia','Russia','ru',['India','Mexico','Iran','Egypt','Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Thailand','Nigeria','South Africa','Greece'],4),
 cn=('China','China','cn',['India','Iran','Egypt','Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Greece','Portugal','Ireland'],5),
 gl=('Greenland','Greenland','gl',['France','Germany','Spain','Italy','United Kingdom','Poland','Greece','Portugal','Ireland','Austria','Iceland','Switzerland','Denmark','Netherlands','Belgium'],6),
 ca=('Canada','Canada','ca',['Mexico','Egypt','Turkey','France','Spain','Germany','Japan','Italy','United Kingdom','Poland','Greece','Portugal','Ireland','Romania'],7),
 dz=('Algeria','Algeria','dz',['Spain','Germany','Italy','United Kingdom','Poland','Romania','Greece','Portugal','Austria','Ireland','Switzerland','Netherlands','Belgium','Denmark'],8),
 ar=('Argentina','Argentina','ar',['Turkey','France','Spain','Germany','Italy','United Kingdom','Poland','Greece','Portugal','Austria','Ireland'],9),
 cd=('Dem. Rep. Congo','DR Congo','cd',['France','Germany','Spain','Poland','Italy','United Kingdom','Romania','Portugal','Greece','Austria','Ireland','Switzerland'],10))
def build(k):
    key,name,code,lst,seed=V[k]; rings=G[key]
    if k=='us': rings=[r for r in rings if r[:,0].mean()>-126 and r[:,1].mean()<49.5 and r[:,0].mean()<-60]
    cont,_=geo.shape(rings,400 if k!='ru' else 900); x0,y0,x1,y1=cont.bounds; S=min(1010/(x1-x0),930/(y1-y0)); ox=W/2-(x0+x1)/2*S; oy=900-(y0+y1)/2*S
    q=affinity.affine_transform(cont,[S,0,0,S,ox,oy]); D=4;
    def ras(g,w=W//D,h=H//D,dx=0,dy=0):
        m=np.zeros((h,w),np.uint8)
        for p in geo.polys(g):
            cv2.fillPoly(m,[np.round((np.array(p.exterior.coords)+[dx,dy])/D).astype(np.int32)],255)
            for i in p.interiors: cv2.fillPoly(m,[np.round((np.array(i.coords)+[dx,dy])/D).astype(np.int32)],0)
        return m
    free=ras(q)>0; placed=[]
    for nm in lst:
        g,_=geo.shape(G[nm],350); g=affinity.scale(g,S,S,origin=(0,0)); a,b,c_,d=g.bounds; g=affinity.translate(g,-a,-b); w=int((c_-a)/D)+3;h=int((d-b)/D)+3
        m=(ras(g,w,h,D,D)>0); core=m.astype(np.float32)
        if h>free.shape[0] or w>free.shape[1]: continue
        bad=cv2.filter2D((~free).astype(np.float32),-1,core,anchor=(0,0),borderType=cv2.BORDER_CONSTANT)[:free.shape[0]-h+1,:free.shape[1]-w+1]
        tol=core.sum()*.004; ys,xs=np.where(bad<=tol)
        if len(ys)==0: continue
        # moeglichst eng an Rand/Nachbarn: Kontakt der aufgeweiteten Form maximieren
        ring=cv2.dilate(np.pad(m.astype(np.uint8),3),np.ones((5,5),np.uint8)).astype(np.float32); con=cv2.filter2D((~free).astype(np.float32),-1,ring,anchor=(0,0),borderType=cv2.BORDER_CONSTANT);
        sc=con[np.maximum(ys-3,0),np.maximum(xs-3,0)]; i=int(np.argmax(sc)); y,x=ys[i],xs[i]; free[y:y+h,x:x+w]&=~m
        gg=affinity.translate(g,(x+1)*D,(y+1)*D); placed.append((nm,gg))
    return name,code,q,placed,seed
def path(c,g):
    for p in geo.polys(g):
        for r in [p.exterior,*p.interiors]:
            z=list(r.coords); c.move_to(*z[0]); [c.line_to(*u) for u in z[1:]]; c.close_path()
def make(k,stills=None):
    name,code,q,pl,seed=build(k); n=len(pl); print(k,n,[p[0] for p in pl],flush=True)
    T0=3.2; step=min(1.25,15/n); Te=T0+n*step+.4; dur=Te+4.2; bg=bg_flat((8,36,66),(6,24,48)); base=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(base); c.set_source_surface(bg,0,0); c.paint()
    path(c,q); c.set_source_rgb(.20,.33,.50); c.fill_preserve(); c.set_source_rgb(.75,.85,.95); c.set_line_width(3); c.stroke()
    import random;
    items=[]
    for i,(nm,g) in enumerate(pl):
        a,b,c_,d=g.bounds; w=int(c_-a)+12;h=int(d-b)+12; s=C.ImageSurface(C.FORMAT_ARGB32,w,h); cc=C.Context(s); cc.translate(6-a,6-b); path(cc,g); cc.set_source_rgb(*COL[i%8]); cc.fill_preserve(); cc.set_source_rgb(1,1,1); cc.set_line_width(2.5); cc.stroke()
        pt=max(geo.polys(g),key=lambda p:p.area);
        from shapely import maximum_inscribed_circle as mic
        ln=mic(pt,tolerance=2); ce=ln.coords[0]; rad=ln.length; items.append((nm,s,(a+c_)/2,(b+d)/2,ce,rad))
    ev=[(0,'whoosh',.7),(T0-.3,'whoosh',.5)]+[(T0+i*step+.22,'pop',.8) for i in range(n)]+[(Te,'boom',.7),(Te+.05,'ding',.8)]
    short=name.replace('the mainland ','')
    layer=C.ImageSurface(C.FORMAT_ARGB32,W,H); st={'n':0}
    def put(cc,i,p=1):
        nm,s,x,y,ce,rad=items[i]; e=back(p); fx=x+(0 if p>=1 else (W/2-x)*.0); fy=y-(1-ease(p))*500; sc=1+(1-ease(p))*.6
        sprite(cc,s,fx,fy,sc,min(1,p*3))
        if p>=.6:
            d=int(max(26,min(84,rad*1.25))); sprite(cc,flag(CC[nm],d),ce[0],ce[1],back((p-.6)/.4) if p<1 else 1)
    def draw(c,t):
        i=int(max(0,(t-T0)/step)); i=min(i,n);
        if i<st['n']: st['n']=0; l=C.Context(layer); l.set_operator(C.OPERATOR_CLEAR); l.paint()
        l=C.Context(layer)
        done=lambda j:t>=T0+j*step+.45
        while st['n']<n and done(st['n']): put(l,st['n']); st['n']+=1
        c.set_source_surface(base,0,0); c.paint(); c.set_source_surface(layer,0,0); c.paint()
        cnt=st['n']; cur=None
        if cnt<n and t>=T0+cnt*step: put(c,cnt,(t-T0-cnt*step)/.45); cur=cnt
        elif cnt>0: cur=cnt-1
        if t<T0: header(c,'ml',f'Inside {name}?','How many countries fit? Guess now!')
        elif t<Te: header(c,'ml',f'Inside {name}?','True size, no stretching')
        else: header(c,'ml',f'{n} countries fit inside!','And there is still space left',TEAL)
        if t<T0:
            pill(c,f'{short} at true size',W/2,1455,50,flagcode=code,sc=back(t/.5));
            k_=3-int(t/ (T0/3)); text(c,str(max(1,k_)),W/2,960,230*(1.15-.15*ease((t%(T0/3))*3)),GOLD,outline=16)
        elif t<Te+1.2:
            text(c,str(min(n,cnt)),W/2-20,1500,150,GOLD,align=1,outline=10); text(c,'countries',W/2+10,1490,56,align=-1,outline=8)
            if cur is not None and t<Te: pill(c,'+ '+items[cur][0],W/2,1590,46,flagcode=CC[items[cur][0]])
        if t>Te+1.2: endcard(c,'ml',t-Te-1.2,1520)
    render(f'/home/claude/prod/out/ml_{k}.mp4',dur,draw,ev,200+seed,stills and [1,T0+step*3.3,Te-.1,Te+2.5]); return n
if __name__=='__main__':
    os.makedirs('out',exist_ok=True); s=('-s' in sys.argv) or None
    for k in [a for a in sys.argv[1:] if a!='-s'] or V: make(k,s)
