"""Sportkanal „GOAT Vault": Legenden-Videos mit gemalten Hintergruenden (ohne echte Gesichter).
python3 v8.py bolt [-s]   Bilder: /home/claude/prod/sport/<name>/1..4.jpg"""
import sys,random; from lib import *; import v2
from PIL import ImageFilter
from v2 import fin,HD
OUT='/home/claude/prod/x'; IMG='/home/claude/prod/sport'
def laden(k):
    n=len([f for f in os.listdir(f'{IMG}/{k}') if f.endswith('.jpg')]); L=[]
    for i in range(1,n+1):
        im=Image.open(f'{IMG}/{k}/{i}.jpg').convert('RGBA'); s=W*HD*1.06/im.width
        L.append(pil2surf(im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2))))
    return L
def bild(c,s,p,art=0,u=9,off=0,a=1):
    """Comicbild mit Kamerafahrt (4 Arten), Zoom-Schlag am Szenenanfang"""
    z,x,y=((1.02+.10*p,0,-30*p),(1.13-.10*p,0,0),(1.10,44-88*p,0),(1.10,-44+88*p,0))[art%4]
    k=max(0,1-u/.35)**2; z+=.10*k
    if off==0 and art==0 and a==1: z=.99+.02*p+.10*k; y=0
    sh=9*max(0,1-abs(u-1.3)/.18); x+=sh*math.sin(u*90); y+=sh*math.cos(u*77)
    z/=1.05*HD; c.save(); c.translate(W/2+x+off,150+y+420*(1-(1.05*HD)*z)); c.scale(z,z); c.set_source_surface(s,-s.get_width()/2,0); c.paint_with_alpha(a); c.restore()
R=random.Random(7); P=[(R.random()*W,R.random()*H,R.uniform(2,7),R.uniform(40,150),R.random()*6.3) for _ in range(70)]
def staub(c,t):
    """goldener Staub in zwei Tiefen"""
    for x,y,r,v,f in P:
        X=x+30*math.sin(t*.9+f); Y=(y-v*t)%H; al=(.35+.3*math.sin(t*2.5+f))*(.6 if r>4.5 else 1)
        for rr_,q in ((r*3,al*.18),(r,al)): c.new_path(); c.arc(X,Y,rr_,0,7); c.set_source_rgba(1,.83,.45,q); c.fill()
def strahl(c,t):
    """wandernder Lichtstrahl"""
    x=-500+((t*.33)%1.6)*(W+1000); c.save(); c.set_operator(C.OPERATOR_ADD); c.translate(x,0); c.rotate(.32)
    g=C.LinearGradient(-190,0,190,0); g.add_color_stop_rgba(0,1,.85,.55,0); g.add_color_stop_rgba(.5,1,.85,.55,.10); g.add_color_stop_rgba(1,1,.85,.55,0); c.set_source(g); c.rectangle(-190,-300,380,H+600); c.fill(); c.restore()
def kranz(c,y,t,a):
    """Strahlen hinter dem Urteil"""
    c.save(); c.translate(W/2,y); c.rotate(t*.25)
    for i in range(16):
        c.rotate(math.pi/8); c.move_to(0,0); c.line_to(620,-55); c.line_to(620,55); c.close_path()
    g=C.RadialGradient(0,0,40,0,0,620); g.add_color_stop_rgba(0,1,.8,.3,.34*a); g.add_color_stop_rgba(1,1,.8,.3,0); c.set_source(g); c.fill(); c.restore()
def gross(c,s,y,size,sc,t,maxw=W-110):
    """grosse Zahl: Goldverlauf, Schein, wandernder Glanz"""
    while tw(c,s,size)>maxw: size-=2
    c.save(); c.translate(W/2,y-size*.34); c.scale(sc,sc); c.translate(-W/2,-(y-size*.34)); font(c,True,size); x=W/2-c.text_extents(s)[4]/2
    c.set_line_join(C.LINE_JOIN_ROUND)
    for lw,al in ((60,.10),(40,.16)): c.move_to(x,y); c.text_path(s); c.set_source_rgba(1,.75,.2,al); c.set_line_width(lw); c.stroke()
    c.move_to(x,y); c.text_path(s); c.set_source_rgba(0,.02,.08,1); c.set_line_width(22); c.stroke()
    c.move_to(x,y); c.text_path(s); g=C.LinearGradient(0,y-size*.75,0,y)
    g.add_color_stop_rgb(0,1,1,.93); g.add_color_stop_rgb(.55,1,.84,.34); g.add_color_stop_rgb(1,.86,.56,.08); c.set_source(g); c.fill_preserve(); c.clip()
    gx=-300+((t*.55)%1)*(W+600); g=C.LinearGradient(gx-110,0,gx+110,80); g.add_color_stop_rgba(0,1,1,1,0); g.add_color_stop_rgba(.5,1,1,1,.75); g.add_color_stop_rgba(1,1,1,1,0); c.set_source(g); c.paint(); c.restore()
def balken(c,i,n,p):
    w=(W-120-(n-1)*10)/n
    for j in range(n):
        x=60+j*(w+10); rr(c,x,66,w,12,6); c.set_source_rgba(1,1,1,.25); c.fill()
        f=1 if j<i else (p if j==i else 0)
        if f>.04: rr(c,x,66,w*f,12,6); c.set_source_rgb(*GOLD); c.fill()
def schatten(c):
    for y0,y1,a0,a1 in ((0,420,1,0),(1120,1600,0,.96),(1599,H,.96,1)):
        g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,.01,.02,.07,a0); g.add_color_stop_rgba(1,.01,.02,.07,a1); c.set_source(g); c.rectangle(0,y0,W,y1-y0); c.fill()
def zeile(c,s,y,size,col,u,at):
    if u>at:
        a=ease((u-at)/.3); text(c,s,W/2,y+(1-a)*40,size,col,a=a,maxw=W-100,outline=12 if a>.9 else 0)
# (Bild, Dauer, Kopfzeile, grosse Zahl, Zaehlziel, Nachkommastellen, Zeile1, Zeile2)
S=dict(bolt=[
 (5,3.8,'Usain Bolt: still unbeaten','{} s',9.58,2,'100 metres','the world record'),
 (1,3.8,'Berlin, 16 August 2009','−{} s',0.11,2,'off the old record','which was also HIS'),
 (2,3.8,'Top speed','{}+ km/h',44,0,'Faster than the limit','in a 30 km/h zone'),
 (3,3.8,'Four days later','{} s',19.19,2,'200 metres','another world record'),
 (1,3.8,'Three Olympics in a row','{}x',3,0,'won 100 m AND 200 m','2008 · 2012 · 2016'),
 (4,3.8,'Olympic gold medals','{}',8,0,'plus 11 World titles','and he is 1.95 m tall'),
 (3,4.4,'Our verdict','GOAT',None,0,'the fastest man ever','Who is YOUR sport GOAT?'),
 ],
jordan=[
 (5,3.8,'Michael Jordan: Air Jordan','{}x',6,0,'NBA champion','and 6 times Finals MVP'),
 (2,3.8,'Most Valuable Player','{}x',5,0,'season MVP','between 1988 and 1998'),
 (3,3.8,'Scoring machine','{}x',10,0,'NBA scoring champion','an NBA record'),
 (4,3.8,'Career average','{}',30.1,1,'points per game','still the NBA record'),
 (1,3.8,'Above the rim','{}x',2,0,'Slam Dunk champion','taking off at the free-throw line'),
 (3,3.8,'For his country','{}x',2,0,'Olympic gold','1984 and 1992'),
 (2,4.4,'Our verdict','GOAT',None,0,'of basketball','Who is YOUR sport GOAT?'),
],
rossi=[
 (1,3.8,'Valentino Rossi: The Doctor','#{}',46,0,'one number','one legend'),
 (2,3.8,'World titles','{}x',9,0,'world champion','125 · 250 · 500 · MotoGP'),
 (3,3.8,'The premier class','{}x',7,0,'king of the top class','2001 to 2005, 2008, 2009'),
 (4,3.8,'Grand Prix wins','{}',115,0,'race victories','89 of them in the top class'),
 (5,3.8,'Always up there','{}',199,0,'top-class podiums','more than anyone'),
 (2,4.4,'Our verdict','GOAT',None,0,'of motorcycle racing','Who is YOUR sport GOAT?'),
],
phelps=[
 (1,3.8,'Michael Phelps: pure gold','{}',23,0,'Olympic gold medals','no one has ever won more'),
 (3,3.8,'His collection','{}',28,0,'Olympic medals','across four Games'),
 (4,3.8,'Beijing 2008','{}',8,0,'golds at one Olympics','a record'),
 (2,3.8,'All on his own','{}',13,0,'individual Olympic golds','no relay needed'),
 (5,3.8,'World records','{}',39,0,'world records set','29 solo, 10 in relays'),
 (2,4.4,'Is he the GOAT','GOAT?',None,0,'of swimming?','Comment below!'),
],
top5=[
 (5,3.8,'Fastest humans ever: #5','{} s',9.74,2,'Justin Gatlin','Doha, 2015'),
 (4,3.8,'#4','{} s',9.72,2,'Asafa Powell','Lausanne, 2008'),
 (3,3.8,'#2 (tie)','{} s',9.69,2,'Yohan Blake','Lausanne, 2012'),
 (2,3.8,'#2 (tie)','{} s',9.69,2,'Tyson Gay','Shanghai, 2009'),
 (1,3.8,'#1','{} s',9.58,2,'Usain Bolt','still the world record'),
 (1,4.4,'Is Bolt the GOAT','GOAT?',None,0,'of sprinting?','Comment below!'),
],
messi=[
 (1,3.8,'Messi or Ronaldo?','VS',None,0,'the eternal debate','We have a clear answer'),
 (5,3.8,"Ballon d'Or",'8 : 5',None,0,'Messi ahead','the all-time record'),
 (3,3.8,'World Cup','1 : 0',None,0,'Messi won it in 2022','Ronaldo never has'),
 (5,3.8,'World Cup Golden Ball','{}x',2,0,'best player of the tournament','2014 and 2022, a first'),
 (2,3.8,'The year 2012','{}',91,0,'goals in one year','a world record'),
 (3,3.8,'Trophy cabinet','{}',47,0,'team titles','for club and country'),
 (1,4.4,'Our verdict','MESSI',None,0,'Is he the GOAT of football?','Comment below!'),
],
littler=[
 (1,3.8,'Luke Littler: darts wonder','{}x',2,0,'world champion','2025 and 2026'),
 (3,3.8,'Youngest ever','{}',17,0,'years old','youngest world champion'),
 (2,3.8,'Big titles','{}',14,0,'major titles','third on the all-time list'),
 (4,3.8,'Perfection','{}',6,0,'nine-darters','the perfect leg in darts'),
 (5,3.8,'And today?','{}',19,0,'years old','just getting started'),
 (3,4.4,'Is he the GOAT','GOAT?',None,0,'of darts?','Comment below!'),
],
curry=[
 (2,3.8,'Stephen Curry: king of threes','{}+',4000,0,'three-pointers made','the most in NBA history'),
 (1,3.8,'One single season','{}',402,0,'three-pointers','2015-16, a record'),
 (3,3.8,'Unstoppable','{}',268,0,'games in a row','with at least one three'),
 (5,3.8,'Champion','{}x',4,0,'NBA titles','2015, 2017, 2018, 2022'),
 (4,3.8,'Most Valuable Player','{}x',2,0,'season MVP','2016: the only unanimous one'),
 (2,4.4,'Is he the GOAT','GOAT?',None,0,'of shooting?','Comment below!'),
],
federer=[
 (1, 3.8, 'Roger Federer: the maestro', '{}', 20, 0, 'Grand Slam titles', 'the first man to reach 20'),
 (2, 3.8, 'King of Wimbledon', '{}', 8, 0, 'Wimbledon titles', "a men's record"),
 (3, 3.8, 'No. 1 without a break', '{}', 237, 0, 'weeks in a row', 'more than four years'),
 (4, 3.8, 'Title machine', '{}', 103, 0, 'career titles', 'only Connors won more'),
 (5, 3.8, 'Season finals', '{}', 6, 0, 'ATP Finals titles', 'best against the best'),
 (1, 4.4, 'Is he the GOAT', 'GOAT?', None, 0, 'of tennis?', 'Comment below!'),
],
serena=[
 (1,3.8,'Serena Williams: the queen','{}',23,0,'Grand Slam singles titles','the most in the Open Era'),
 (2,3.8,'World No. 1','{}',319,0,'weeks at the top','186 of them in a row'),
 (3,3.8,'Wimbledon','{}x',7,0,'Wimbledon champion','plus 7x Australian Open'),
 (4,3.8,'With her sister Venus','14-0',None,0,'Grand Slam doubles finals','never lost one'),
 (4,3.8,'Olympic gold medals','{}',4,0,'one in singles','three in doubles'),
 (5,3.8,'Australian Open 2017','#23',None,0,'she won it','while pregnant'),
 (1,4.4,'Our verdict: yes','GOAT?',None,0,'Is she the GOAT of tennis?','Tell us in the comments!'),
],
premier=[
 (1,3.8,'Premier League goal kings','TOP 4',None,0,'the all-time scorers','Who can catch number one?'),
 (4,3.8,'#4','{}',193,0,'Mohamed Salah','for Chelsea and Liverpool'),
 (3,3.8,'#3','{}',208,0,'Wayne Rooney','and that overhead kick'),
 (2,3.8,'#2','{}',213,0,'Harry Kane','in just 320 games'),
 (1,3.8,'#1','{}',260,0,'Alan Shearer','the record to beat'),
 (5,3.8,'The hunter','{}',127,0,'Erling Haaland','in only 148 games'),
 (5,4.4,'Will Haaland break it?','YES',None,0,'our verdict','Do you agree? Comment!'),
],
guess1=[
 (1,3.8,'Guess the legend #1','?',None,0,'Who am I?','Five clues. Think fast!'),
 (4,3.8,'Clue 1','{}',9,0,'Olympic gold medals','plus one silver'),
 (2,3.8,'Clue 2','{}',4,0,'golds at one Games','Los Angeles 1984'),
 (3,3.8,'Clue 3','{}x',4,0,'long jump gold in a row','1984 · 1988 · 1992 · 1996'),
 (3,3.8,'Clue 4','{}',65,0,'long jump wins in a row','an incredible streak'),
 (2,3.8,'Last clue','{} s',9.86,2,'100 m world record','Tokyo, 1991'),
 (5,4.4,'It is Carl Lewis!','GOAT?',None,0,'Is he the GOAT of athletics?','Comment below!'),
],
kipchoge=[
 (1,3.8,'Eliud Kipchoge: marathon king','{}',11,0,'major marathon wins','5x Berlin · 4x London'),
 (2,3.8,'2003: aged just 18','{}',5000,0,'metres: world champion','long before his marathons'),
 (3,3.8,'Olympic marathon gold','{}x',2,0,'Olympic champion','Rio 2016 · Tokyo 2021'),
 (5,3.8,'Berlin Marathon','{}x',5,0,'Berlin winner','no man has won it more'),
 (5,3.8,'Berlin, 2022','2:01:09',None,0,'a world record back then','at 37 years old'),
 (4,3.8,'Vienna, 2019','1:59:40',None,0,'first ever under 2 hours','in a special, unofficial race'),
 (1,4.4,'Our verdict: yes','GOAT?',None,0,'Is he the GOAT of the marathon?','Tell us in the comments!'),
],
darts=[
 (1,3.8,'Van Gerwen or Littler?','VS',None,0,'the big darts debate','We have an answer'),
 (2,3.8,'World titles: van Gerwen','{}',3,0,'world championships','2014 · 2017 · 2019'),
 (2,3.8,'Premier League','{}',7,0,'titles for van Gerwen','the all-time record'),
 (3,3.8,'World titles: Littler','{}',2,0,'world championships','2025 · 2026'),
 (3,3.8,'Youngest champion ever','{}',17,0,'years old','Littler in January 2025'),
 (4,3.8,'2025 world final','7-3',None,0,'Littler beat van Gerwen','the big showdown'),
 (1,4.4,'Our verdict','LITTLER',None,0,'the better player today','Darts GOAT already? Comment!'),
],
ali=[
 (1,3.8,'Muhammad Ali: The Greatest','{}',56,0,'professional wins','37 of them by knockout'),
 (2,3.8,'Rome 1960','GOLD',None,0,'Olympic champion','before he turned pro'),
 (5,3.8,'1964: world champion','{}',22,0,'years old','he shocked Sonny Liston'),
 (3,3.8,'1965: the famous photo','KO 1',None,0,'first round','in the Liston rematch'),
 (4,3.8,'Rumble in the Jungle','1974',None,0,'he beat George Foreman','and took the title back'),
 (5,3.8,'Three-time champion','{}',19,0,'title defences','first to win it 3 times'),
 (1,4.4,'Our verdict: yes','GOAT?',None,0,'Is he the GOAT of boxing?','Comment below!'),
],
schu=[
 (1,3.8,'Michael Schumacher','{}x',7,0,'Formula 1 world champion','1994 · 1995 · 2000 to 2004'),
 (4,3.8,'The Ferrari years','{}',5,0,'titles in a row','2000 to 2004'),
 (3,3.8,'Race wins','{}',91,0,'Grand Prix victories','and that famous jump'),
 (5,3.8,'Fast in any weather','{}',68,0,'pole positions','plus 155 podiums'),
 (2,3.8,'The year 2004','{}',13,0,'wins in one season','out of 18 races'),
 (4,3.8,'The year 2002','17/17',None,0,'races on the podium','every single one'),
 (1,4.4,'Our verdict: yes','GOAT?',None,0,'Is he the GOAT of Formula 1?','Tell us in the comments!'),
],
bannister=[
 (1,3.8,'Roger Bannister: the mile','4:00',None,0,'the magic barrier','the record was 4:01.3'),
 (2,3.8,'Oxford, 6 May 1954','3:59.4',None,0,'first mile ever','under four minutes'),
 (4,3.8,'And on the side?','{}',25,0,'years old','and a medical student'),
 (3,3.8,'The record only lasted','{}',46,0,'days','John Landy ran 3:57.9'),
 (1,3.8,'The Miracle Mile, 1954','3:58.8',None,0,'he beat John Landy','in Vancouver'),
 (3,3.8,'The mile record today','3:42.66',None,0,'Josh Kerr','London, July 2026'),
 (2,4.4,'Our verdict: a legend','GOAT?',None,0,'Is he the GOAT of the mile?','Tell us in the comments!'),
],
schuham=[
 (3,3.8,'Schumacher or Hamilton?','VS',None,0,'the great F1 debate','We have an answer'),
 (1,3.8,'World titles','7 : 7',None,0,'Schumacher : Hamilton','dead level'),
 (5,3.8,'Titles in a row','5 : 4',None,0,'Schumacher : Hamilton','point for Schumacher'),
 (2,3.8,'Race wins','91 : 106',None,0,'Schumacher : Hamilton','point for Hamilton'),
 (3,3.8,'Pole positions','68 : 104',None,0,'Schumacher : Hamilton','point for Hamilton'),
 (4,3.8,'Podiums','155 : 208',None,0,'Schumacher : Hamilton','point for Hamilton'),
 (2,4.4,'Our verdict','HAMILTON',None,0,'Is he the GOAT of Formula 1?','Tell us in the comments!'),
],
pele=[
 (1,3.8,'Pelé: the king of football','{}',3,0,'World Cups won','the only player ever'),
 (3,3.8,'Sweden 1958','{}',17,0,'years old','youngest world champion ever'),
 (4,3.8,'1958 semi-final','{}',3,0,'goals against France','youngest World Cup hat-trick'),
 (2,3.8,'For Brazil','{}',77,0,'goals','in 92 internationals'),
 (4,3.8,'The whole career','{}',1279,0,'goals','the Guinness figure'),
 (5,3.8,'Mexico 1970','#3',None,0,'his third World Cup','1958 · 1962 · 1970'),
 (2,4.4,'Our verdict: a true king','GOAT?',None,0,'Is he the GOAT of football?','Tell us in the comments!'),
],
ahonen=[
 (1,3.8,'Guess the ski jumper','?',None,0,'Who am I?','Five clues. Think fast!'),
 (2,3.8,'Clue 1','{}x',2,0,'Olympic silver','but never Olympic gold'),
 (4,3.8,'Clue 2','{}',36,0,'World Cup wins','and 108 podiums'),
 (1,3.8,'Clue 3','{}x',5,0,'world champion','2 solo · 3 with the team'),
 (2,3.8,'Clue 4','{}x',2,0,'overall World Cup winner','2004 and 2005'),
 (3,3.8,'Last clue','{}x',5,0,'Four Hills winner','the all-time record'),
 (5,4.4,'Ahonen: our Four Hills king','GOAT?',None,0,'Is he the GOAT of ski jumping?','Tell us in the comments!'),
],
records=[
 (4,3.8,'May never be broken','TOP 5',None,0,'sport records','Which one is the safest?'),
 (1,3.8,'#5 Rafael Nadal','{}',14,0,'French Open titles','112 wins, only 4 losses'),
 (2,3.8,'#4 Wilt Chamberlain','{}',100,0,'points in one game','NBA, 1962'),
 (3,3.8,'#3 Cy Young','{}',511,0,'career wins','baseball'),
 (4,3.8,'#2 Wayne Gretzky','{}',2857,0,'NHL points','1,963 of them assists'),
 (5,3.8,'#1 Don Bradman','{}',99.94,2,'Test batting average','cricket'),
 (5,4.4,'Our verdict','BRADMAN',None,0,'the safest record of all','Which falls first? Comment!'),
],
taylor=[
 (1,3.8,'Phil Taylor: The Power','{}',16,0,'world championships','a record'),
 (4,3.8,'A late starter','{}',29,0,'years old','at his first world title'),
 (2,3.8,'Unbeatable','{}',8,0,'PDC world titles in a row','1995 to 2002'),
 (2,3.8,'World Matchplay','{}x',16,0,'champion','in Blackpool'),
 (3,3.8,'Perfect legs','{}',11,0,'televised nine-darters','two in ONE match, 2010'),
 (5,3.8,'Major titles','{}',87,0,'major titles','a record'),
 (5,4.4,'Our verdict: yes','GOAT',None,0,'Is he the GOAT of darts?','Tell us in the comments!'),
],
 woods=[
 (1,3.8,'Tiger Woods','{}',15,0,'major titles','only Jack Nicklaus has more'),
 (2,3.8,'The Masters, 1997','{}',12,0,'shots ahead at just 21','a Masters record'),
 (4,3.8,'PGA Tour wins','{}',82,0,'career victories','tied for the most ever'),
 (3,3.8,'World No. 1','{}',683,0,'weeks at the top','more than any golfer'),
 (3,3.8,'Never missed a cut','{}',142,0,'cuts in a row','1998 to 2005'),
 (1,3.8,'The Masters, 2019','#15',None,0,'the great comeback','first major in 11 years'),
 (2,4.4,'Our verdict: yes','GOAT?',None,0,'Is he the GOAT of golf?','Tell us in the comments!'),
],
trio=[
 (1,3.8,'Federer, Nadal or Djokovic?','BIG 3',None,0,'who is the greatest?','We have an answer'),
 (2,3.8,'Grand Slams: Federer','{}',20,0,'singles titles','8 of them at Wimbledon'),
 (3,3.8,'Grand Slams: Nadal','{}',22,0,'singles titles','14 of them in Paris'),
 (4,3.8,'Grand Slams: Djokovic','{}',24,0,'singles titles','10 Australian Opens'),
 (4,3.8,'Weeks at No. 1','{}',428,0,'for Djokovic','Federer 310 · Nadal 209'),
 (4,3.8,'Head to head','BOTH',None,0,'Djokovic leads head to head','31-29 Nadal · 27-23 Federer'),
 (4,4.4,'Our verdict','DJOKOVIC',None,0,'Is he the GOAT of tennis?','Tell us in the comments!'),
],
fourhills=[
 (1,3.8,'The Four Hills Tournament','{}',4,0,'hills, one title','Germany and Austria'),
 (2,3.8,'A winter classic','1953',None,0,'the first edition','held every year since'),
 (3,3.8,'All four in one season','{}',3,0,'jumpers ever did it','Hannawald was first, 2002'),
 (1,3.8,'The other two','2 more',None,0,'Stoch 2018','Kobayashi 2019'),
 (4,3.8,'Most overall titles','{}x',5,0,'Janne Ahonen','the all-time record'),
 (2,3.8,'Winner 2026','PREVC',None,0,'Domen Prevc','from Slovenia'),
 (3,4.4,'Who wins this year?','GOAT?',None,0,'Who is your ski jump GOAT?','Tell us in the comments!'),
],
top10=[
 (1,2.6,'Sport records','TOP 10',None,0,'of all time','Which is number one?'),
 (2,2.8,'#10 Pelé','{}',3,0,'World Cups won','the only player'),
 (3,2.8,'#9 Novak Djokovic','{}',24,0,'Grand Slam titles',"a men's tennis record"),
 (4,2.8,'#8 Michael Phelps','{}',23,0,'Olympic golds','swimming'),
 (5,2.8,'#7 Usain Bolt','{} s',9.58,2,'100 metres','since 2009'),
 (6,2.8,'#6 Rafael Nadal','{}',14,0,'French Open titles','on clay'),
 (7,2.8,'#5 Domen Prevc','{} m',254.5,1,'longest ski jump','Planica, 2025'),
 (8,2.8,'#4 Wilt Chamberlain','{}',100,0,'points in one game','NBA, 1962'),
 (9,2.8,'#3 Cy Young','{}',511,0,'career wins','baseball'),
 (10,2.8,'#2 Wayne Gretzky','{}',2857,0,'NHL points','ice hockey'),
 (11,2.8,'#1 Don Bradman','{}',99.94,2,'Test batting average','cricket'),
 (11,3.8,'Our verdict','BRADMAN',None,0,'the greatest record of all','What is YOUR number one?'),
],
skifly=[
 (1,3.8,'The longest ski jumps ever','{} m',254.5,1,'the world record','How did we get here?'),
 (2,3.8,'Planica, 1936','{} m',101.5,1,'Sepp Bradl','first ever over 100 m'),
 (3,3.8,'Planica, 1994','{} m',203,0,'Toni Nieminen','first ever over 200 m'),
 (4,3.8,'Vikersund, 2017','{} m',253.5,1,'Stefan Kraft','a record for 8 years'),
 (1,3.8,'Planica, 2025','{} m',254.5,1,'Domen Prevc','the official record'),
 (4,3.8,'Iceland, 2024','{} m',291,0,'Ryoyu Kobayashi','unofficial special jump'),
 (3,4.4,'Will 260 m fall?','260?',None,0,'What do you think?','Tell us in the comments!'),
],
messifull=[
 (1,3.8,'Lionel Messi: the full story','{}x',8,0,"Ballon d'Or winner",'a record'),
 (2,3.8,'2012','{}',91,0,'goals in one year','a record'),
 (2,3.6,'His career','{}+',930,0,'senior goals','and 420+ assists'),
 (3,3.6,'Team trophies','{}',47,0,'trophies won','for club and country'),
 (4,3.8,'Qatar 2022','{}',2,0,'goals in the final','World Champion'),
 (1,3.6,'World Cup 2026','{}',8,0,'goals, and another final','still unstoppable'),
 (4,4.4,'Our verdict','MESSI',None,0,'the GOAT of football','Is he yours? Tell us in the comments!'),
],
carlsen=[
 (1,3.8,'Magnus Carlsen: chess GOAT?','{}',21,0,'world titles','classical, rapid, blitz'),
 (3,3.6,'Classical World Champion','{}x',5,0,'2013 to 2021','then he gave up the crown'),
 (2,3.6,'Fast chess','{}',10,0,'World Blitz titles','plus 6 in rapid'),
 (1,3.6,'Peak rating','{}',2882,0,'points','reached in 2014'),
 (2,3.6,'Unbeaten run','{}',125,0,'classical games','without a single loss'),
 (4,3.8,'New York, 2024','JEANS',None,0,'fined for his trousers','he came back and won anyway'),
 (3,4.4,'Our verdict','GOAT',None,0,'Is he the GOAT of chess?','Tell us in the comments!'),
],
goatvote=[
 (1,4.0,'The GOAT of all sports?','VOTE',None,0,'four legends','only one can win'),
 (2,4.2,'Michael Jordan','{}x',6,0,'NBA champion','and 6x Finals MVP'),
 (3,4.2,'Usain Bolt','{} s',9.58,2,'100 metres','world record since 2009'),
 (4,4.2,'Wayne Gretzky','{}',2857,0,'NHL points','more than anyone'),
 (5,4.2,'Lionel Messi','{}x',8,0,"Ballon d'Or",'and World Champion'),
 (5,4.6,'Our vote','MESSI',None,0,'Who gets YOUR vote?','Tell us in the comments!'),
],
gretzky=[
 (1,3.8,'Wayne Gretzky: The Great One','{}',2857,0,'NHL points','nobody is close'),
 (2,3.8,'The crazy fact','{}',1963,0,'assists alone','more than anyone else has points'),
 (4,3.6,'1981-82','{}',92,0,'goals in one season','still the record'),
 (1,3.6,'1985-86','{}',215,0,'points in one season','still the record'),
 (3,3.6,'With Edmonton','{}x',4,0,'Stanley Cup winner','1984 to 1988'),
 (2,3.6,'Most Valuable Player','{}x',9,0,'Hart Trophy','his number 99 is retired'),
 (4,4.4,'Our verdict','GOAT',None,0,'Is he the GOAT of ice hockey?','Tell us in the comments!'),
],
dartsfinals=[
 (1,3.4,'Best World Darts finals','TOP 5',None,0,'of all time','Which is number one?'),
 (3,3.6,'#5 · 2026','7-1',None,0,'Littler beats Van Veen','average 106.02'),
 (1,3.6,'#4 · 2024','7-4',None,0,'Humphries beats Littler','a star is born'),
 (4,3.6,'#3 · 2025','7-3',None,0,'Littler beats Van Gerwen','youngest champion ever, at 17'),
 (2,4.0,'#2 · 2023','9',None,0,'darts: the perfect leg','Michael Smith, 2023'),
 (1,4.0,'#1 · 2007','7-6',None,0,'Van Barneveld beats Taylor','averages 100.93 and 100.86'),
 (3,4.4,'Your number one?','VOTE',None,0,'Which final was the best?','Tell us in the comments!'),
],
legend2=[
 (1,3.6,'Guess the legend #2','WHO?',None,0,'five clues','comment before the end'),
 (1,3.6,'Clue 1','{}',377,0,'weeks as world number one','a record'),
 (2,3.6,'Clue 2','4x',None,0,'or more at EVERY Grand Slam','unique in tennis'),
 (2,3.6,'Clue 3','6-0 6-0',None,0,'a French Open final','won in 34 minutes'),
 (3,3.8,'Clue 4 · 1988','GOLDEN',None,0,'all four majors','plus Olympic gold'),
 (4,3.8,'It is ...','STEFFI GRAF',None,0,'22 Grand Slam titles','107 singles titles'),
 (4,4.2,'Our question','GOAT?',None,0,'Is she the GOAT of tennis?','Tell us in the comments!'),
],
hannawald=[
 (1,3.8,'Sven Hannawald: all four hills','{} of 4',4,0,'wins in one Four Hills','the first ever, 2001/02'),
 (3,3.6,'30 December 2001','WIN 1',None,0,'Oberstdorf','the start'),
 (2,3.6,'1 January 2002','WIN 2',None,0,'Garmisch-Partenkirchen','New Year, new win'),
 (2,3.6,'4 January 2002','WIN 3',None,0,'Innsbruck','one to go'),
 (4,3.8,'6 January 2002','WIN 4',None,0,'Bischofshofen','history after 50 years'),
 (1,3.6,'Also in 2002','GOLD',None,0,'Olympic team champion','in Salt Lake City'),
 (4,4.4,'Our verdict','LEGEND',None,0,'Is he the GOAT of ski jumping?','Tell us in the comments!'),
],
merckx=[
 (1,3.8,'Eddy Merckx: the Cannibal','{}',525,0,'career wins','he wanted them all'),
 (2,3.6,'Tour de France','{}x',5,0,'overall winner','34 stage wins'),
 (3,3.6,'Giro d\'Italia','{}x',5,0,'overall winner','plus the Vuelta once'),
 (1,3.6,'World Champion','{}x',3,0,'road race','1967 · 1971 · 1974'),
 (3,3.6,'The Monuments','{}',19,0,'wins in the biggest classics','he won all five of them'),
 (4,3.8,'Hour record, 1972','{} km',49.431,3,'in Mexico City','in just one hour'),
 (2,4.4,'Our verdict','GOAT',None,0,'Is he the GOAT of cycling?','Tell us in the comments!'),
],
cheetah=[
 (1,3.6,'Sprinter vs cheetah','100 m',None,0,'Who wins?','and by how much?'),
 (3,3.8,'Usain Bolt','{} s',9.58,2,'the human world record','Berlin 2009'),
 (2,3.8,'Sarah the cheetah','{} s',5.95,2,'same distance','Cincinnati Zoo, 2012'),
 (3,3.6,'Bolt\'s top speed','{} km/h',44,0,'at his peak in 2009','incredible for a human'),
 (2,3.6,'Cheetah top speed','{} km/h',98,0,'timed by radar','more than twice as fast'),
 (4,3.8,'The gap','{} s',3.63,2,'Cheetah wins','it is not even close'),
 (1,4.4,'Still the human GOAT','BOLT',None,0,'Is he the GOAT of sprinting?','Tell us in the comments!'),
],
ronaldo=[
<<<<<<< Updated upstream
 (1,3.8,'Ronaldo: the goal machine','{}+',990,0,'career goals','for club and country'),
 (2,3.8,'For Portugal','{}',146,0,'international goals','a world record · 234 caps'),
 (3,3.8,'Champions League','{}',140,0,'goals','the all-time record'),
 (1,3.6,'Real Madrid','{}',450,0,'goals in 438 games','more than one a game'),
 (4,3.6,'European nights','{}x',5,0,'Champions League winner',"and 5x Ballon d'Or"),
 (2,3.8,'World Cups','{}',6,0,'tournaments with a goal','the first man ever'),
 (3,4.4,'Our verdict','LEGEND',None,0,'but our GOAT is Messi','Who is YOUR GOAT? Comment!'),
=======
 (1, 3.8, 'Cristiano Ronaldo: goal machine', '{}+', 990, 0, 'career goals', 'and counting'),
 (2, 3.8, "Ballon d'Or", '{}x', 5, 0, 'best player', '2008 to 2017'),
 (3, 3.8, 'For Portugal', '{}', 146, 0, 'international goals', 'in 234 games'),
 (4, 3.8, 'Champions League', '{}x', 5, 0, 'winner', 'the biggest club prize'),
 (4, 3.8, 'With Portugal', '{}', 3, 0, 'trophies', 'Euro 2016 + 2 Nations Leagues'),
 (2, 3.6, 'His weapon', 'JUMP', None, 0, 'unstoppable in the air', 'one of the greatest ever'),
 (1, 4.4, 'Our verdict', 'LEGEND', None, 0, 'but our GOAT is Messi', 'Who is yours? Comment!'),
],
nadal=[
 (1, 3.8, 'Rafael Nadal: king of clay', '{}x', 14, 0, 'French Open champion', 'a record'),
 (2, 3.8, 'On clay', '{}', 81, 0, 'wins in a row', 'an Open Era record'),
 (4, 3.8, 'Grand Slams', '{}', 22, 0, 'singles titles', '14 of them in Paris'),
 (3, 3.8, 'World number one', '{}', 209, 0, 'weeks at the top', 'five year-end No. 1'),
 (2, 3.8, 'Career', '{}', 92, 0, 'singles titles', 'on tour'),
 (4, 3.8, 'Olympics', '{}x', 2, 0, 'gold medals', 'singles and doubles'),
 (3, 4.4, 'Our verdict', 'GOAT', None, 0, 'Is he the GOAT of tennis?', 'Tell us in the comments!'),
],
pelmar=[
 (4, 3.8, 'Pelé or Maradona?', 'VS', None, 0, 'two magicians', 'only one can win'),
 (1, 3.8, 'Pelé', '{}x', 3, 0, 'World Cup winner', 'the only player ever'),
 (1, 3.8, 'Pelé in 1958', '{}', 17, 0, 'years old', 'youngest World Cup winner'),
 (2, 3.8, 'Pelé for Brazil', '{}', 77, 0, 'goals', 'in 92 games'),
 (3, 3.8, 'Maradona in 1986', '{}', 5, 0, 'goals and 5 assists', 'he carried Argentina'),
 (3, 3.8, 'Maradona for Argentina', '{}', 34, 0, 'goals', 'in 91 games'),
 (2, 4.4, 'Our verdict', 'PELÉ', None, 0, 'three World Cups decide', 'Who is yours? Comment!'),
],
dartsrec=[
 (1, 3.4, 'Top 5 darts records', 'TOP 5', None, 0, 'legendary moments', 'Which is number one?'),
 (2, 3.8, '#5 · 1990', '9', None, 0, 'darts at the World Championship', 'Paul Lim did it first'),
 (2, 3.8, '#4 · 1984', '{}', 1984, 0, 'first nine-darter on TV', 'by John Lowe'),
 (1, 3.8, '#3 · 2024', '{}', 16, 0, 'years old, nine-darter on TV', 'Luke Littler'),
 (2, 3.8, '#2 · 2010', '2x', None, 0, 'nine-darters in ONE match', 'Phil Taylor'),
 (3, 3.8, '#1', '{}', 16, 0, 'world titles', 'Phil Taylor'),
 (3, 4.4, 'Your number one?', 'VOTE', None, 0, 'Is Taylor the darts GOAT?', 'Tell us in the comments!'),
],
fhranked=[
 (1, 3.6, 'Four Hills winners ranked', 'TOP', None, 0, 'most overall titles', 'counted up to 2026'),
 (2, 3.8, 'Three titles each', '{}x', 3, 0, 'Recknagel · Wirkola', 'Stoch · Kobayashi'),
 (3, 3.8, 'Number 2', '{}x', 4, 0, 'Jens Weissflog', '1984 to 1996'),
 (1, 3.8, 'Number 1', '{}x', 5, 0, 'Janne Ahonen', 'the all-time record'),
 (2, 3.8, 'All four in one season', '{}', 3, 0, 'jumpers ever', 'Hannawald · Stoch · Kobayashi'),
 (3, 3.8, 'The first to do it', '2002', None, 0, 'Sven Hannawald', 'four out of four'),
 (2, 4.4, 'Your favourite?', 'GOAT?', None, 0, 'Who is your ski jump GOAT?', 'Tell us in the comments!'),
],
height=[
 (1, 3.6, 'Athletes ranked by height', 'HOW TALL?', None, 0, 'shortest to tallest', 'guess the last one'),
 (1, 3.8, 'Simone Biles', '{} m', 1.42, 2, 'gymnastics', '11 Olympic medals'),
 (1, 3.8, 'Lionel Messi', '{} m', 1.7, 2, 'football', "8 Ballons d'Or"),
 (1, 3.8, 'Michael Phelps', '{} m', 1.93, 2, 'swimming', '23 Olympic golds'),
 (3, 3.8, 'Usain Bolt', '{} m', 1.95, 2, 'sprint', '9.58 seconds'),
 (2, 3.8, 'Gheorghe Muresan', '{} m', 2.31, 2, 'basketball', 'among the tallest in NBA history'),
 (1, 4.4, 'And you?', '? m', None, 0, 'How tall are you?', 'Tell us in the comments!'),
],
biles=[
 (1, 3.8, 'Simone Biles', '{}', 11, 0, 'Olympic medals', '7 of them gold'),
 (4, 3.8, 'World Championships', '{}', 30, 0, 'medals', '23 of them gold'),
 (1, 3.8, 'So good that', '{}', 5, 0, 'skills carry her name', 'nobody did them before'),
 (3, 3.8, 'Olympic gold', '{}x', 7, 0, 'champion', 'on the biggest stage'),
 (2, 3.8, 'Height', '{} m', 1.42, 2, 'small in size', 'huge in the air'),
 (2, 3.8, 'Her vault', 'BILES II', None, 0, 'one of the hardest vaults', 'named after her'),
 (4, 4.4, 'Our verdict', 'GOAT', None, 0, 'Is she the GOAT of gymnastics?', 'Tell us in the comments!'),
],
legend3=[
 (1, 3.8, 'Guess the legend #3', 'WHO?', None, 0, 'five clues', 'comment before the end'),
 (1, 3.8, 'Clue 1', '{}', 683, 0, 'weeks as world number one', 'a record'),
 (2, 3.8, 'Clue 2', '{}', 82, 0, 'tour wins', 'tied for the record'),
 (3, 3.8, 'Clue 3', '{}x', 15, 0, 'major champion', 'on the biggest days'),
 (3, 3.8, 'Clue 4', '4 of 4', None, 0, 'held all four majors', 'at the same time'),
 (4, 3.8, 'It is ...', 'TIGER WOODS', None, 0, '5 green jackets', '1997 to 2019'),
 (4, 4.2, 'Our question', 'GOAT?', None, 0, 'Is he the GOAT of golf?', 'Tell us in the comments!'),
],
marquez=[
 (1, 3.8, 'Marc Márquez: comeback king', '{}x', 10, 0, 'world champion', 'all classes'),
 (1, 3.8, 'Premier class', '{}x', 8, 0, 'MotoGP champion', '2013 to 2026'),
 (2, 3.8, '2013', '{}', 20, 0, 'years old', 'youngest premier class champion'),
 (3, 3.8, '2020', 'CRASH', None, 0, 'broken arm', 'three operations'),
 (2, 3.8, '2025', 'BACK', None, 0, 'champion again', 'six years after his last title'),
 (4, 3.8, '2026', 'AGAIN', None, 0, 'another title', 'from 102 points behind'),
 (4, 4.4, 'Our verdict', 'GOAT', None, 0, 'Is he the GOAT of MotoGP?', 'Tell us in the comments!'),
],
kobe=[
 (1, 3.8, 'Kobe Bryant: Mamba mentality', '{}', 81, 0, 'points in one game', 'January 2006'),
 (4, 3.8, 'Champion', '{}x', 5, 0, 'NBA titles', 'all with the Lakers'),
 (2, 3.8, 'Career', '{}', 33643, 0, 'points', 'regular season'),
 (1, 3.8, 'All-Star', '{}x', 18, 0, 'selections', 'every fan knew him'),
 (3, 3.8, 'The Mamba mentality', '{}x', 2, 0, 'Finals MVP', '2009 and 2010'),
 (2, 3.8, 'For his country', '{}x', 2, 0, 'Olympic gold', '2008 and 2012'),
 (4, 4.4, 'Our verdict', 'LEGEND', None, 0, 'Is he the GOAT of basketball?', 'Tell us in the comments!'),
],
phelpsbolt=[
 (3, 3.8, 'Phelps or Bolt?', 'VS', None, 0, 'water against track', 'only one can win'),
 (1, 3.8, 'Michael Phelps', '{}', 23, 0, 'Olympic golds', 'a record'),
 (1, 3.8, 'Michael Phelps', '{}', 28, 0, 'Olympic medals', 'in four Games'),
 (2, 3.8, 'Usain Bolt', '{}', 8, 0, 'Olympic golds', 'sprint only'),
 (2, 3.8, 'Usain Bolt', '{} s', 9.58, 2, '100 metres', 'world record since 2009'),
 (2, 3.8, 'Usain Bolt', '{} s', 19.19, 2, '200 metres', 'world record since 2009'),
 (3, 4.4, 'Our verdict', 'PHELPS', None, 0, 'Do you agree?', 'Tell us in the comments!'),
],
comaneci=[
 (1, 3.8, 'Nadia Comaneci: the perfect 10', '{}', 10, 0, 'the first ever', 'Olympic gymnastics'),
 (2, 3.8, 'Montreal 1976', '1.00', None, 0, 'said the scoreboard', 'it could not show a 10'),
 (3, 3.8, 'Not just once', '{}x', 7, 0, 'a perfect 10', 'in Montreal alone'),
 (4, 3.8, 'Olympic career', '{}', 9, 0, 'medals', '5 of them gold'),
 (3, 3.8, 'Uneven bars', 'PERFECT', None, 0, 'where it happened', '18 July 1976'),
 (2, 3.8, 'History', '1976', None, 0, 'the sport changed forever', 'nobody had seen it before'),
 (4, 4.4, 'Our verdict', 'GOAT', None, 0, 'Is she the GOAT of gymnastics?', 'Tell us in the comments!'),
],
brady=[
 (1, 3.8, 'Tom Brady', '{}x', 7, 0, 'Super Bowl champion', 'more than anyone'),
 (2, 3.8, 'Seven rings', '{}x', 5, 0, 'Super Bowl MVP', 'on the biggest night'),
 (4, 3.8, 'The surprise', '{}', 199, 0, 'his draft pick', '198 players went before him'),
 (1, 3.8, 'Passing yards', '{}', 89214, 0, 'regular season yards', 'over 50 miles'),
 (4, 3.8, 'Touchdowns', '{}', 649, 0, 'touchdown passes', 'regular season'),
 (3, 3.8, 'Playoffs', '{}', 88, 0, 'more touchdown passes', 'when it mattered most'),
 (3, 4.4, 'Our verdict', 'GOAT', None, 0, 'Is he the GOAT of football?', 'Tell us in the comments!'),
],
comebacks=[
 (1, 3.4, 'Top 5 comebacks in sport', 'TOP 5', None, 0, 'never give up', 'Which is number one?'),
 (5, 3.8, '#5 · 2016', '3-1', None, 0, 'Cavaliers were down', 'and won the NBA Finals'),
 (6, 3.8, '#4 · 2025', '6 years', None, 0, 'after his last MotoGP title', 'Marc Márquez is champion'),
 (2, 3.8, '#3 · 2019', '11 years', None, 0, 'without a major', 'then Tiger won the Masters'),
 (4, 3.8, '#2 · 2005', '0-3', None, 0, 'Liverpool at half time', 'they won the Champions League'),
 (3, 3.8, '#1 · 1976', '6 weeks', None, 0, 'after a fiery crash', 'Niki Lauda raced again'),
 (3, 4.4, 'Your number one?', 'VOTE', None, 0, 'Which comeback was the best?', 'Tell us in the comments!'),
],
lebron=[
 (1, 3.8, 'LeBron James: points king', 'NO. 1', None, 0, 'all-time NBA scorer', 'nobody scored more'),
 (4, 3.8, 'Champion', '{}x', 4, 0, 'NBA titles', 'with three teams'),
 (4, 3.8, 'Finals MVP', '{}x', 4, 0, 'best of the Finals', 'every title'),
 (1, 3.8, 'Season MVP', '{}x', 4, 0, 'most valuable player', '2009 to 2013'),
 (3, 3.8, 'All-Star', '{}x', 22, 0, 'selections', 'a record'),
 (2, 3.8, '2016', '3-1', None, 0, 'down in the Finals', 'and he still won'),
 (4, 4.4, 'Our verdict', 'GOAT?', None, 0, 'Is he the GOAT of basketball?', 'Tell us in the comments!'),
>>>>>>> Stashed changes
],
)
def video(k,st):
    L=S[k]; B=laden(k); T0=list(np.cumsum([0]+[s[1] for s in L])); DUR=T0[-1]; ev=[(0,'boom',.8)]; v2.SONG='/home/claude/prod/goat.mp3'
    for i,s in enumerate(L):
        if i: ev.append((T0[i],'whoosh',.7))
        if s[4] is not None: ev+=[(T0[i]+.25+j*.18,'tick',.5) for j in range(5)]
        ev.append((T0[i]+1.25,'boom' if i==len(L)-1 else 'ding',.7))
    def frame(c,t):
        i=max(j for j in range(len(L)) if t>=T0[j]); u=t-T0[i]; img,d,kopf,fmt,ziel,nk,z1,z2=L[i]
        c.set_source_rgb(.012,.02,.07); c.paint(); q=ease(u/.26)
        if i and q<1:
            old=L[i-1]; bild(c,B[old[0]-1],1,i-1,9,-W*q)
            for g_,al in ((150,.22),(80,.35),(0,1)): bild(c,B[img-1],0,i,u,(W+g_)*(1-q),al)
        else: bild(c,B[img-1],u/d,i,u)
        schatten(c); strahl(c,t); staub(c,t); balken(c,i,len(L),u/d)
        if ziel is None: kranz(c,1330,t,ease((u-.2)/.6))
        pill(c,kopf,W/2,185,52,bg=GOLD,sc=back(u/.35))
        num=fmt if ziel is None else fmt.format(f'{ziel*ease((u-.2)/1.05):.{nk}f}')
        pop=back(u/.35) if ziel is None else 1+.16*max(0,1-abs(u-1.34)/.14)
        gross(c,num,1400,270 if ziel is None else 215,max(.01,pop),t)
        zeile(c,z1,1525,74,WHITE,u,.55); zeile(c,z2,1620,62,GOLD,u,1.15)
        text(c,'GOAT VAULT',W/2,1790,32,(.85,.87,.92),False)
        if i and u<.12: c.set_source_rgba(1,.93,.75,(1-u/.12)*.35); c.paint()
    v2.BILDRATE=60
    fin(f'{OUT}/{k}.mp4',DUR,frame,ev,T0[-2]+1.25,'6',k,st and [T0[i]+2.2 for i in range(len(L))])
if __name__=='__main__':
    s=('-s' in sys.argv) or None; os.makedirs(OUT,exist_ok=True)
    for k in [a for a in sys.argv[1:] if a!='-s']: video(k,s)
