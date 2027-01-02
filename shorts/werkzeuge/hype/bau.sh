# bau.sh <nr>: Bilder rechnen, Ton mischen, Video bauen -> f<nr>.mp4
export NODE_PATH=$(npm root -g); n=$1; export SKAL=${SK:-.9} MSA=${MSAA:-0}
node shot.cjs f$n e && python3 ton.py $n || exit 1
node shot.cjs f$n r 0 1 > log_$n 2>&1 || { echo FEHLER $n; tail -3 log_$n; exit 1; }
D=$(python3 -c "import json;print(json.load(open('zeit_$n.json'))['D'])")
ffmpeg -v error -y -framerate 24 -i fr_f$n/%05d.jpg -i ton_$n.wav -c:v libx264 -preset medium -crf 21 -maxrate 9M -bufsize 18M -vf "unsharp=5:5:0.35:3:3:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -t $D -movflags +faststart f${n}_neu.mp4 && mv f${n}_neu.mp4 f$n.mp4 && echo "FERTIG $n $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 f$n.mp4)"
