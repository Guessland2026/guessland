# fertig.sh <skript> "<Ausgabename>": Luecken pruefen, leise Effekte, Video bauen
set -e; n=$1; d=fr_${n}_ohne
python3 - "$n" <<'P'
import sys,json,os,numpy as np,wave
n=sys.argv[1];D,C=json.load(open(f'schnitte_{n}.json'));N=round(D*24);h={int(f[:5]) for f in os.listdir(f'fr_{n}_ohne')};m=[i for i in range(N) if i not in h]
if m: print('FEHLEN',m[:20],len(m));sys.exit(1)
src=open('../g/shorts/werkzeuge/lib.py').read();a=src.index('def _add');ns={'np':np,'SR':44100};exec("def _env(n,d): return np.exp(-np.arange(n)/SR/d)",ns);exec(src[a:src.index('def mit_riser')],ns);sf=ns['sfx']
x=np.zeros(int(D*44100)+1)
for t in C[1:]:
    for k,g,o in(('whoosh',.35,-.18),('boom',.22,0)):
        z=sf(k)*g;j=max(0,int((t+o)*44100));z=z[:len(x)-j];x[j:j+len(z)]+=z
x=np.tanh(x)*.8
with wave.open(f'{n}.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(44100);w.writeframes((x*32000).astype('<i2').tobytes())
P
ffmpeg -v error -y -framerate 24 -i $d/%05d.jpg -i $n.wav -c:v libx264 -preset veryfast -crf 18 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "volume=0.8" -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$2"
