"""Run from the root with a dated episode folder as argument."""
import json,sys,math,wave,subprocess,tempfile
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont
root=Path(sys.argv[1])
plan=json.loads((root/'plan.json').read_text())
geo=json.loads(Path('assets/earth.json').read_text())
W,H,F=720,1280,24
white='#f7faff'
@lru_cache(None)
def font(size):
 return ImageFont.truetype('DejaVuSans-Bold.ttf',size)
def text(x,y,s,size,col=white,width=580):
 while font(size).getlength(s)>width:size-=1
 d.text((x,y),s,font=font(size),anchor='mm',fill=col)
def rect(box,c,r=18):d.rounded_rectangle(box,r,fill=c)
def lines(s,y):
 for i,line in enumerate(s.split('|')): text(336,y+i*72,line,60)
def polygons(name):
 g=geo[name]
 return [p[0] for p in g['coordinates']] if g['type']=='MultiPolygon' else [g['coordinates'][0]]
def shape(name,scale):
 ps=polygons(name)
 xy=np.array(sum(ps,[]))
 mid=(xy.max(0)+xy.min(0))/2
 aspect=np.array([math.cos(math.radians(mid[1])),-1])
 k=scale*420/max(np.ptp(xy,axis=0)*abs(aspect))
 for p in ps:
  a=(np.array(p)-mid)*aspect*k+[336,598]
  d.polygon(list(map(tuple,a+[0,9])),fill='#076f96')
  d.polygon(list(map(tuple,a)),fill=accent,outline=white,width=2)
def sound(path,idx):
 sr=44100
 out=np.zeros(sr*16)
 def note(t,hz,vol,duration):
  x=np.arange(int(sr*duration))/sr
  y=np.sin(2*np.pi*hz*x)*vol*np.minimum(1,x*90)*np.exp(-5*x/duration)
  j=int(t*sr); out[j:j+len(y)]+=y[:len(out)-j]
 for i in range(32):
  b=[146.83,110,130.81,164.81][(i//8+idx)%4]
  note(i/2,b,.16,.48)
  note(i/2+.24,b*[2,3,4,3,5,4,3,4][(i+idx)%8],.07,.26)
 for t in [[3,8,13],[4,8,12],[5,10]][idx]:
  for j,h in enumerate([587,740,880]):note(t+.11*j,h,.15,.65)
 out[-4410:]*=np.linspace(1,0,4410)
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,sr,0,'NONE','NONE'));w.writeframes((out*32000).astype('<i2').tobytes())
def makeMap(cities):
 global project
 lon=[c[1] for c in cities];lat=[c[2] for c in cities]
 scale=min(490/max(1,np.ptp(lon)),220/max(1,np.ptp(lat)))
 def project(x,y):return (298+(x-np.mean(lon))*scale,175-(y-np.mean(lat))*scale)
 m=Image.new('RGB',(596,350),'#0c3150');q=ImageDraw.Draw(m)
 for name in geo:
  for p in polygons(name):
   q.polygon([project(x,y) for x,y in p],fill='#277568',outline='#459586')
 for y in range(0,350,35):q.line((0,y,596,y),fill='#497d86')
 return m
for idx,(key,brand,icon,accent,rgb) in enumerate([
 ('guessland','GUESSLAND','icon','#52e5ff',[4,83,151]),
 ('history','HISTORY ROYALE','HistoryRoyale_Logo','#ffcd70',[116,41,53]),
 ('maplies','MAP LIES','MapLies_Logo','#86f4bd',[12,87,91])]):
 target=root/(key+'.mp4')
 if target.exists(): continue
 data=plan[key]
 logo=Image.open('assets/'+icon+'.png').convert('RGBA').resize((66,66))
 y,x=np.mgrid[:H,:W]
 bg=Image.fromarray((np.array([6,13,32])+np.exp(-((x-330)**2+(y-590)**2)/250000)[:,:,None]*rgb).astype('uint8'))
 grid=ImageDraw.Draw(bg,'RGBA')
 for i in range(0,H,60):
  grid.line((0,i,W,i),fill=(255,255,255,12));grid.line((i,0,i,H),fill=(255,255,255,12))
 bg.paste(logo,(55,106),logo)
 d=ImageDraw.Draw(bg)
 text(340,140,brand,29,accent,405)
 if idx==2:
  cities=data['cities']; m=makeMap(cities); north=max(cities,key=lambda c:c[2])
 with tempfile.TemporaryDirectory() as tmp:
  audio=Path(tmp)/'track.wav';sound(audio,idx)
  video=Path(tmp)/'out.mp4'
  enc=subprocess.Popen(['ffmpeg','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(F),'-i','-','-i',str(audio),'-c:v','libx264','-preset','veryfast','-threads','2','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(video)],stdin=subprocess.PIPE)
  for frame in range(16*F):
   t=frame/F;im=bg.copy();d=ImageDraw.Draw(im)
   if idx==0:
    j=min(2,int(t/5));u=t-5*j;name=data['places'][j]
    text(336,240,'NAME THE COUNTRY',51)
    text(336,312,f'ROUND   {j+1}  /  3',28,accent)
    shape(name,1-.16*math.exp(-6*u)+.022*math.sin(4*u))
    text(336,902,str(math.ceil(3-u)) if u<3 else name,72,'#ffe178')
    text(336,991,'How many did you get?' if t>=13 else 'Three seconds per outline',29)
   if idx==1:
    tag,title,top,num,month,caption=data['cards'][int(t/4)]
    text(336,227,tag.upper(),26,accent);lines(title,305)
    y0=485+int(60*math.exp(-9*(t%4)))
    rect((105,y0,567,y0+362),'#fff4df',28)
    rect((105,y0,567,y0+85),'#bc383d',23)
    text(336,y0+43,top,32)
    text(336,y0+203,num,146,'#391824',412)
    text(336,y0+313,month,30,'#922b3a')
    text(336,951,caption,37,accent)
   if idx==2:
    lines('Which city is|farther north?',262)
    a,b=cities
    im.paste(m,(38,458))
    for j,(label,lon,lat) in enumerate(cities):
     xx,yy=project(lon,lat);xx+=38;yy+=458
     c=['#ffce60','#a1fff1'][j]
     if t>=5:d.line((38,yy,38+596*min(1,(t-5)*2),yy),fill=c,width=3)
     r=9+int(3*math.sin(t*5))
     d.ellipse((xx-r,yy-r,xx+r,yy+r),fill=c,outline='white',width=2)
     text(max(140,min(525,xx)),yy+(-58 if j else 58),label,32,c,203)
     text(185+j*300,865,label if t<5 else f'{label}  {abs(lat):.1f}°'+('N' if lat>=0 else 'S'),27,c,275)
    text(336,947,'Choose now' if t<5 else north[0]+' wins!',50)
    text(336,1014,'Compare the latitudes' if t<10 else f'About {round(abs(a[2]-b[2])*111.2)} km farther north',30,accent)
   rect((58,1083,615,1093),'#34455d',5)
   rect((58,1083,60+int(555*t/16),1093),accent,5)
   enc.stdin.write(im.tobytes())
  enc.stdin.close()
  if enc.wait():raise RuntimeError('Render failed')
  subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
  target.write_bytes(video.read_bytes())
  print(target,flush=True)
