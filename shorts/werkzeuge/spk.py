import subprocess,cairocffi as C
from lib import *
M='/mnt/user-data/uploads/Movies/';F={1:M+'Sparky Folge 1 Wimbledon final.mp4',2:M+'Sparky Folge 2 100 Meter v3.mp4',3:M+'Sparky Folge 3 Skifliegen final.mp4'}
# (Folge, Schnittteile, Hook-Zeilen)
J={'s1a':(1,[(9.083,50.91)],['He has never','played tennis']),'s2a':(2,[(10,45.875)],['They laughed','at the toaster']),'s3a':(3,[(11.458,16.458),(25.667,49.417)],['He only came to','shovel the snow']),
 's1b':(1,[(14.083,50.91)],['Robot vs champion','Wimbledon final']),'s2b':(2,[(18,45.875)],['Watch the','little robot']),'s3b':(3,[(26.5,49.417)],['This was NOT','planned'])}
for k,(n,seg,hk) in J.items():
    s=C.ImageSurface(C.FORMAT_ARGB32,1080,1920);c=C.Context(s)
    for i,l in enumerate(hk): text(c,l,540,330+i*118,104,WHITE if i==0 else GOLD,True,maxw=960,outline=20)
    s.write_to_png(f'{k}.png'); f='';
    for i,(a,b) in enumerate(seg): f+=f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b-a-.06}:d=0.06[a{i}];'
    f+=''.join(f'[v{i}][a{i}]' for i in range(len(seg)))+f"concat=n={len(seg)}:v=1:a=1[v][a];[v][1:v]overlay=0:0:enable='lt(t,2.6)'[o]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',F[n],'-i',f'{k}.png','-filter_complex',f,'-map','[o]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/{k}.mp4'],check=True); print(k,flush=True)
