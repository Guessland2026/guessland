# beat.sh <video> <musik.mp3> <start s> <tempofaktor> <ausgabe>: eigener Beat unter die Effekte
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -v error -y -i "$1" -ss $3 -i "$2" -filter_complex "[1:a]atempo=$4,atrim=0:$D,afade=t=in:d=0.05,afade=t=out:st=$(python3 -c "print($D-.7)"):d=0.7,volume=0.9[m];[0:a]volume=1.1,aresample=44100[e];[m][e]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -ar 48000 -c:a aac -b:a 192k -t $D -movflags +faststart "$5"
