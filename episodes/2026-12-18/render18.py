"""From repository root: python episodes/2026-12-18/render18.py INTER_TTF FRAUNCES_TTF"""
import math,json,sys,subprocess as sp,numpy as np,wave
from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
from functools import lru_cache
from math import sin,cos,pi
root=Path(__file__).parent
geo=json.load(open('assets/earth.json'))
gold='#ffc83d';teal='#5fdccb';white='#fff8e9';ink='#0e1830'
@lru_cache(None)
def font(b,s):return ImageFont.truetype(sys.argv[b+1],s)
def label(y,t,s=44,c=white,b=0,x=344,w=580):
 while font(b,s).getlength(t)>w:s-=1
 d.text((x,y),t,font=font(b,s),anchor='mm',fill=c,stroke_width=1,stroke_fill=ink)
def dot(x,y,r,c,o=None):d.ellipse((x-r,y-r,x+r,y+r),c,o,3)
def polys(n):
 g=geo[n];return [v[0] for v in g['coordinates']] if g['type']=='MultiPolygon' else [g['coordinates'][0]]
def beat(i):
 sr=48000;a=np.zeros(24*sr);rng=np.random.default_rng(i)
 for j in range(192):
  x=np.arange(6000)/sr;v=rng.normal(0,.032,len(x))*np.exp(-80*x)
  if j%16 in (0,6,11):v+=.4*np.sin(2*pi*(55*x-1.5*np.exp(-50*x)))*np.exp(-20*x)
  if j%8==4:v+=rng.normal(0,.08,len(x))*np.exp(-35*x)
  if j%4==0:v+=.08*np.sin(2*pi*x*[220,261.63,329.63,392,440,329.63,261.63,196][(i+j//4)%8])*np.exp(-24*x)
  a[j*6000:j*6000+6000]=v
 with wave.open('music.wav','wb') as f:f.setparams((1,2,sr,0,'NONE',''));f.writeframes((a*31000).astype('<i2').tobytes())
caps=[('Portugal','Lisbon'),('Norway','Oslo'),('Peru','Lima'),('Kenya','Nairobi'),('Oman','Muscat')]
names=['Nero','Trajan','Augustus','Hadrian']
def frame(t,i):
 im=bg.copy();global d;d=ImageDraw.Draw(im)
 d.line((60,174,60+570*t/24,174),gold,5)
 for j in range(24):dot((j*167)%720,(53*j-24*t)%1280,2,'#77717a')
 if t>=21.4:
  r=int(123+5*sin(6*t));mask=Image.new('L',(2*r,2*r));ImageDraw.Draw(mask).ellipse((0,0,2*r-1,2*r-1),255)
  im.paste(ImageOps.fit(logo,mask.size),(344-r,478-r),mask)
  label(714,['Comment your score!','Did you guess Brazil?','Who fights next?'][i],47,white,1)
  label(825,'SUBSCRIBE',56,gold);return im
 if i==0:
  k=min(4,int(t/4.25));u=t-k*4.25;n,c=caps[k]
  label(245,'Five capitals',72,gold,1);label(336,'ROUND  '+str(k+1)+'   /   5',29,teal)
  dot(344,601,208,'#122e48',white);d.arc((121,378,567,824),-90,-90+360*max(0,1-u/3),gold,10)
  p=np.array(max(polys(n),key=len));p[:,0]*=cos(p[:,1].mean()*pi/180)
  p=(p-(p.max(0)+p.min(0))/2)*[1,-1];p=p*(163+6*sin(5*u))/np.linalg.norm(p,axis=1).max()+[344,601]
  d.polygon(list(map(tuple,p)),teal)
  label(878,n,60,white,1);label(974,('CAPITAL?    '+str(3-int(u))) if u<3 else c.upper(),56,gold)
 elif i==1:
  label(243,'France borders…',62,gold,1)
  label(325,'BRAZIL?' if t<6 else 'BRAZIL!',54,teal)
  panel=Image.new('RGB',(600,464),'#0c2a4a');q=ImageDraw.Draw(panel)
  f=min(1,max(0,(t-4)/7));f=f*f*(3-2*f);zoom=3.5*24**f
  def proj(x,y):return (300+(x+20+33*f)*zoom,224-(y-20+16*f)*zoom)
  for n in geo:
   for p in polys(n):
    if not any(-100<x<50 and -60<y<75 for x,y in p):continue
    q.polygon([proj(x,y) for x,y in p],gold if n=='France' else teal if n=='Brazil' else '#35557a','#0c2a4a')
  im.paste(panel,(44,390))
  if t<4:
   for a,b,name in [(2,46,'FRANCE'),(-51,-12,'BRAZIL')]:
    x,y=proj(a,b);label(390+y,name,23,white,0,44+x)
  if t>=11:
   label(543,'French Guiana',28,white,0,368);label(762,'BRAZIL',30,white,0,410)
  label(910,('An ocean apart?' if t<4 else 'Zoom into South America' if t<11 else 'French Guiana is part of France.' if t<16 else 'It borders Suriname, too.'),40,white,1)
  label(992,'GOLD   •   FRANCE      /      MINT   •   BRAZIL',22,gold)
 else:
  label(242,'Last emperor in?',60,gold,1);label(321,'ROME   /   ARENA SIMULATION',26)
  for x in [33,642]:
   for h in range(4):d.line((x+h*8,370,x+h*8,925),'#784535',4)
  angle=0.67*t;gap=0.39
  d.arc((104,369,584,849),math.degrees(angle+gap),math.degrees(angle+2*pi-gap),gold,12)
  for k,n in enumerate(names):
   leave=[5,10,15,20][k];u=t-leave if k<3 else min(-2,t-leave)
   if u>.14:continue
   theta=angle+max(0,-u-.65)*(pi/10)
   r=(145+19*sin(3*t+k*1.8)) if u< -1 else 145+19*sin(3*t+k*1.8)+(95-19*sin(3*t+k*1.8))*(u+1) if u<0 else 240+350*u
   x=344+r*cos(theta);y=609+r*sin(theta)
   dot(x,y,42,['#7d2418','#24475d','#633952','#14544c'][k],gold);dot(x,y,24,'#efb884')
   for a in [-1,1]:
    dot(x+a*9,y,3,ink)
    for h in range(4):dot(x+a*(25-h*3),y-6*h,5,gold)
   d.arc((x-8,y+3,x+8,y+13),0,180,ink,2);label(y+56,n,21,white,0,x)
  label(925,['Pick your champion','Nero is out!','Trajan is out!','Augustus is out!','Hadrian wins!'][sum(t>=a for a in [5,10,15,16.7])],49,gold,1)
  if t>=17:label(998,'He ordered a wall across northern Britain.',27)
 return im
for i,n in enumerate(['Guessland','MapLies','HistoryRoyale']):
 if (root/(n+'.mp4')).exists():continue
 logo=Image.open('assets/'+['icon','MapLies_Logo','HistoryRoyale_Logo'][i]+'.png').convert('RGB')
 y,x=np.mgrid[:1280,:720];bg=Image.fromarray(np.uint8(np.array([[14,24,48],[7,23,43],[27,16,23]][i])+np.exp(-((x-344)**2+(y-610)**2)/144000)[:,:,None]*[[2,46,65],[6,45,75],[94,39,13]][i]))
 beat(i)
 proc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s','720x1280','-pix_fmt','rgb24','-r','30','-i','-','-i','music.wav','-af','loudnorm=I=-14:TP=-2:LRA=7','-ar','48000','-c:a','aac','-b:a','160k','-vf','scale=1080:1920','-c:v','libx264','-threads','3','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(root/(n+'.mp4'))],stdin=sp.PIPE)
 for j in range(720):proc.stdin.write(frame(j/30,i).tobytes())
 proc.stdin.close();assert proc.wait()==0
# Draft mastering after render: ffmpeg -i INPUT -c:v copy -af 'volume=12.2dB,aresample=192000,alimiter=limit=0.59:attack=1:release=4:level=false:latency=true,aresample=48000' -b:a 192k -movflags +faststart OUTPUT.mp4
