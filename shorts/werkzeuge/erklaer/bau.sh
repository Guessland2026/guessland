# bau.sh <film>: Bilder rechnen, Ton mischen, Video bauen -> <film>.mp4. Loescht man einzelne Bilder in fr_<film>/, wird nur der Rest neu gerechnet.
export NODE_PATH=$(npm root -g); n=$1; export SKAL=${SK:-.8}
node shot.cjs $n e && python3 ton.py $n || exit 1
node shot.cjs $n r 0 1 > log_$n 2>&1 || { echo FEHLER $n; tail -3 log_$n; exit 1; }
F=$(python3 -c "import json;z=json.load(open('zeit_$n.json'));print(z['F'],z['D'])"); set -- $F
ffmpeg -v error -y -framerate $1 -i fr_$n/%05d.jpg -i ton_$n.wav -c:v libx264 -preset medium -crf 20 -maxrate 10M -bufsize 20M -vf "unsharp=5:5:0.35:3:3:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -t $2 -movflags +faststart neu_$n.mp4 && mv neu_$n.mp4 $n.mp4 && echo "FERTIG $n $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $n.mp4)"
