# blatt2.sh <nr> <von s>: 48 Bilder ab Zeit (2 je Sekunde) und Lautheit
ffmpeg -v error -y -ss $2 -i f$1.mp4 -vf "fps=2,scale=200:-1,tile=12x4" -frames:v 1 blatt_$1.jpg; ffmpeg -i f$1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
