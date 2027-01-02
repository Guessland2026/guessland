# ueb.sh <nr>: Uebersicht des fertigen Films (1 Bild je 0,8 s), Dauer, Lautheit
ffmpeg -v error -y -i f$1.mp4 -vf "fps=1.25,scale=158:-1,tile=12x6" -frames:v 1 blatt_$1.jpg; ffprobe -v error -show_entries format=duration,size -of csv=p=0 f$1.mp4; ffmpeg -i f$1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
