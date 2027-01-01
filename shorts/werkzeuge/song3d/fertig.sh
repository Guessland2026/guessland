# fertig.sh <skript> "<Ausgabename>": Luecken pruefen, stummes Video bauen (Adrian legt das Original drueber)
set -e; n=$1; d=fr_${n}_ohne
python3 - "$n" <<'P'
import sys,json,os
n=sys.argv[1];D,C=json.load(open(f'schnitte_{n}.json'));N=round(D*24);h={int(f[:5]) for f in os.listdir(f'fr_{n}_ohne')};m=[i for i in range(N) if i not in h]
if m: print('FEHLEN',m[:20],len(m));sys.exit(1)
P
ffmpeg -v error -y -framerate 24 -i $d/%05d.jpg -c:v libx264 -preset medium -crf 19 -maxrate 21M -bufsize 42M -vf "unsharp=5:5:0.45:3:3:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$2"
