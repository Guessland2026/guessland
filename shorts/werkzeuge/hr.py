import sys; import numpy as np; from lib import *
# Behauptung, Antwort, Ereignisse (Jahr, Anzeige, Text, Icon), Klammern (i,j,Text,Farbe), Fazit, Unterzeile
V=dict(
 cleo=(['Cleopatra lived closer','to the pyramids','than to the iPhone'],False,
   [(-2560,'2560 BC','Great Pyramid built','pyramid'),(-50,'69-30 BC','Cleopatra lives','👑'),(2007,'2007','First iPhone','📱')],
   [(0,1,'About 2,500 years',RED),(1,2,'About 2,000 years',GREEN)],'She was closer to the iPhone!','By more than 400 years'),
 rex=(['T. rex could have','hunted a Stegosaurus'],False,
   [(-150,'150 million years ago','Stegosaurus','🦴'),(-67,'67 million years ago','T. rex','🦖'),(0,'Today','You, on your phone','📱')],
   [(0,1,'About 83 million years',RED),(1,2,'About 67 million years',GREEN)],'T. rex is closer to YOU!','They never met'),
 oxf=(['Oxford University','is older than','the Aztec capital'],True,
   [(1096,'1096','Teaching at Oxford','🎓'),(1325,'1325','Tenochtitlan is founded','pyramid'),(1521,'1521','The Aztec capital falls','⚔️')],
   [(0,1,'229 years earlier',GREEN)],'Oxford came first!','Students before the Aztec capital'),
 gogh=(['Van Gogh was alive','when Nintendo','was founded'],True,
   [(1853,'1853','Van Gogh is born','🎨'),(1889,'1889','Nintendo is founded','🎮'),(1890,'1890','Van Gogh dies','🕯️')],
   [(0,2,'His lifetime',GREEN)],'Nintendo is that old!','It started with playing cards'),
 fax=(['A samurai could','have sent a fax','to Abraham Lincoln'],True,
   [(1843,'1843','Early fax machine patented','📠'),(1865,'1865','Lincoln dies','🎩'),(1868,'1868','Samurai era ends','⚔️')],
   [(0,1,'22 years of overlap',GREEN)],'In theory: yes!','All three existed at once'),
 mam=(['Mammoths were still','alive when the Great','Pyramid was built'],True,
   [(-8000,'About 8000 BC','Most mammoths are gone','🦣'),(-2560,'2560 BC','Great Pyramid built','pyramid'),(-2000,'About 2000 BC','Last island mammoths','🦣')],
   [(1,2,'Centuries later!',GREEN)],'Mammoths saw that age!','On Wrangel Island, off Siberia'),
 harv=(['Harvard is older','than the law','of gravity'],True,
   [(1636,'1636','Harvard is founded','🎓'),(1687,'1687','Newton publishes gravity','🍎'),(1776,'1776','USA declares independence','📜')],
   [(0,1,'51 years earlier',GREEN)],'Harvard came first!','And 140 years before the USA'),
 tube=(['The London Underground','opened during the','American Civil War'],True,
   [(1861,'1861','US Civil War begins','⚔️'),(1863,'1863','London Underground opens','🚇'),(1865,'1865','US Civil War ends','🕊️')],
   [(0,2,'Four years of war',GREEN)],'Same time, two worlds!','The first trains ran on steam'),
 vik=(['Columbus was the','first European to','reach America'],False,
   [(1021,'1021','Vikings in Newfoundland','🪓'),(1492,'1492','Columbus lands','⛵'),(1776,'1776','USA declares independence','📜')],
   [(0,1,'471 years earlier',RED)],'The Vikings were first!','Their camp was found in Canada'),
 rom=(['The Roman Empire','was completely gone','by the year 500'],False,
   [(-27,'27 BC','Augustus, first emperor','👑'),(476,'476','The West falls','🔥'),(1453,'1453','Constantinople falls','⚔️')],
   [(1,2,'977 more years',RED)],'The East lived on!','Until 39 years before Columbus'))
BG=None; GLANZ=None
_ST={}
def _stempel(wort,col):
    """Gummistempel mit abgenutzter Farbe (27.12.2026)"""
    if wort not in _ST:
        sf=C.ImageSurface(C.FORMAT_ARGB32,760,340); c=C.Context(sf); c.translate(380,170)
        rr(c,-340,-130,680,260,46); c.set_source_rgba(1,.96,.86,.97); c.fill()
        rr(c,-340,-130,680,260,46); c.set_source_rgb(*col); c.set_line_width(22); c.stroke()
        rr(c,-308,-98,616,196,26); c.set_line_width(7); c.stroke()
        text(c,wort,0,58,168,col,False,maxw=570)
        g=np.random.default_rng(7); c.set_operator(C.OPERATOR_DEST_OUT)
        for _ in range(650): c.new_path(); c.arc(g.uniform(-350,350),g.uniform(-140,140),g.uniform(1,4.5),0,7); c.set_source_rgba(0,0,0,g.uniform(.3,.9)); c.fill()
        _ST[wort]=sf
    return _ST[wort]
def stempel(c,ans,u,y=1372):
    """knallt nach u=0 auf die Buehne: Anflug, Druckwelle, Funken"""
    col=(.10,.55,.28) if ans else (.80,.16,.11); hell=GREEN if ans else RED; hit=.16
    if u<0: return
    p=min(1,u/hit); sc=1+2.2*(1-p)**2
    if u>=hit:
        q=(u-hit)/.55
        if q<1:
            c.save(); c.translate(W/2,y); c.scale(1,.55); c.new_path(); c.arc(0,0,200+560*ease(q),0,7); c.set_source_rgba(*hell,(1-q)*.8); c.set_line_width(34*(1-q)+4); c.stroke(); c.restore()
            g=np.random.default_rng(11)
            for i in range(46):
                a=g.uniform(0,6.283); d=300+g.uniform(150,520)*ease(q); r=g.uniform(5,13)*(1-q)
                c.new_path(); c.arc(W/2+math.cos(a)*d,y+math.sin(a)*d*.55+260*q*q,r,0,7); c.set_source_rgba(*(GOLD if i%2 else hell),1-q*.6); c.fill()
    c.save(); c.translate(W/2,y); c.rotate(-.13); c.scale(sc,sc)
    rr(c,-322,-106,680,260,46); c.set_source_rgba(0,0,0,.35*p); c.fill()
    c.set_source_surface(_stempel('TRUE!' if ans else 'FALSE!',col),-380,-170); c.paint_with_alpha(min(1,p*1.6)); c.restore()
def ruettel(t):
    u=t-.16
    if not 0<=u<.3: return 0,0
    a=22*(1-u/.3); return a*math.sin(u*95),a*math.cos(u*77)
def make(k,stills=None):
    global BG
    BG=BG or bg_img(R+'img/wikinger.jpg',.40,blur=3)
    cl,ans,E,BRK,fin,sub=V[k]; seed=sum(map(ord,k)); TQ=2.6; TC=TQ+3.6; TA=TC+1.5; st=2.0; TB=TA+len(E)*st; TF=TB+len(BRK)*1.8+.3; dur=TF+4.6
    ev=[(0,'boom',.6)]+[(TQ+i*1.2,'tick',1.2) for i in range(3)]+[(TQ+i*1.2+.6,'tick',.6) for i in range(3)]+[(TC,'ding' if ans else 'wrong',1),(TC+.16,'boom',1.1)]+[(TA+i*st,'pop',.9) for i in range(len(E))]+[(TB+i*1.8,'whoosh',.7) for i in range(len(BRK))]+[(TF,'ding',.9)]
    Y0,Y1=655,1345; a,b=E[0][0],E[-1][0]; ys=[Y0+(e[0]-a)/(b-a)*(Y1-Y0) for e in E]; cy=list(ys)
    for i in range(1,len(cy)): cy[i]=max(cy[i],cy[i-1]+225)
    if cy[-1]>Y1-0:
        cy[-1]=Y1
        for i in range(len(cy)-2,-1,-1): cy[i]=min(cy[i],cy[i+1]-225)
    LX=170
    def draw(c,t):
        BG(c,t) if callable(BG) else (c.set_source_surface(BG,0,0),c.paint())
        if t<TA:
            header(c,'hr','True or false?','Lock in your answer' if t<TC else ('It is TRUE' if ans else 'It is FALSE'),GOLD if t<TC else (GREEN if ans else RED))
            c.save(); c.translate(*ruettel(t-TC))
            s=.86+.14*back(t/.45); c.save(); c.translate(W/2,760); c.scale(max(.01,s),max(.01,s)); hh=len(cl)*100+110; rr(c,-490,-hh/2,980,hh,40); c.set_source_rgba(.96,.91,.80,.97); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke()
            if GLANZ: GLANZ(c,-490,-hh/2,980,hh,40,t,-.3)
            for i,l in enumerate(cl): text(c,l,0,-hh/2+130+i*100,80,(.16,.09,.04),maxw=900)
            c.restore()
            for j,(lab,col,xx) in enumerate((('TRUE',GREEN,290),('FALSE',RED,790))):
                ok=(j==0)==ans; q=back((t-.5-j*.15)/.4); al=1
                if t>=TC: q=1+.12*math.sin(min(1,(t-TC)/.3)*math.pi)+.1 if ok else .85; al=1 if ok else .28
                c.save(); c.translate(xx,1130); c.scale(max(.01,q),max(.01,q)); rr(c,-200,-80,400,160,40); c.set_source_rgba(*col,al); c.fill(); text(c,lab,0,28,78,WHITE,False,al); c.restore()
            if TQ<=t<TC: n=3-int((t-TQ)/1.2); f=((t-TQ)%1.2)/1.2; text(c,str(n),W/2,1440,210*(1.2-.2*ease(f*3)),GOLD,outline=12)
            elif t<TQ:
                for i,(e) in enumerate(E): sprite(c,emoji(e[3],130),W/2+(i-1)*210,1390,max(.01,back((t-.9-i*.15)/.4)))
            stempel(c,ans,t-TC); c.restore()
            return
        header(c,'hr','FALSE' if not ans else 'TRUE','Here is the timeline' if t<TF else 'Did you get it right?',GOLD)
        g=ease((t-TA)/(len(E)*st)*1.15); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(LX,Y0); c.line_to(LX,Y0+(Y1-Y0)*max(g,.001)); c.set_source_rgba(1,1,1,.85); c.set_line_width(12); c.stroke()
        for i,(yr,lab,tx,ic) in enumerate(E):
            p=back((t-TA-i*st)/.45)
            if t<TA+i*st: continue
            c.move_to(LX,ys[i]); c.curve_to(LX+60,ys[i],LX+30,cy[i],LX+120,cy[i]); c.set_source_rgba(*GOLD,.9); c.set_line_width(5); c.stroke(); c.arc(LX,ys[i],18,0,7); c.set_source_rgb(*GOLD); c.fill()
            c.save(); c.translate(LX+110,cy[i]); c.scale(max(.01,p),max(.01,p)); rr(c,0,-92,740,184,30); c.set_source_rgba(.05,.08,.18,.94); c.fill_preserve(); c.set_source_rgba(*GOLD,.8); c.set_line_width(3); c.stroke(); sprite(c,emoji(ic,120),95,0); text(c,lab,180,-12,58,GOLD,align=-1,maxw=530); text(c,tx,180,52,42,WHITE,False,align=-1,maxw=530); c.restore()
        for j,(i0,i1,tx,col) in enumerate(BRK):
            t0=TB+j*1.8
            if t<t0: continue
            p=ease((t-t0)/.7); x=LX-62; y0=ys[i0]; y1=y0+(ys[i1]-y0)*p; c.move_to(x+34,y0); c.line_to(x,y0); c.line_to(x,y1); c.line_to(x+34,y1); c.set_source_rgb(*col); c.set_line_width(13); c.stroke()
            my=(cy[i0]+cy[i1])/2 if i1-i0==1 and cy[i1]-cy[i0]>250 else cy[i1]+145; pill(c,tx,600,my,42,col,WHITE,sc=back((t-t0-.3)/.4),serif=False)
        if t>=TF:
            q=back((t-TF)/.4); c.save(); c.translate(W/2,468); c.scale(max(.01,q),max(.01,q)); rr(c,-500,-72,1000,144,34); c.set_source_rgb(*(GREEN if ans else RED)); c.fill(); text(c,fin,0,-2,58,WHITE,maxw=940); text(c,sub,0,50,38,WHITE,False,maxw=940); c.restore()
        if t>=TF+1.9: endcard(c,'hr',t-TF-1.9,1552)
    render(f'/home/claude/prod/out/hr_{k}.mp4',dur,draw,ev,300+seed,stills and [1.8,TC+.6,TB-.1,TF+1.5]); print(k,round(dur,1),flush=True)
if __name__=='__main__':
    s=('-s' in sys.argv) or None
    for k in [a for a in sys.argv[1:] if a!='-s'] or V: make(k,s)
