# blatt.sh <skript> [anteil] [szenen...]: ein Standbild je Szene als Uebersicht
export NODE_PATH=$(npm root -g) OHNE=1; n=$1; shift; rm -f m_${n}_*.jpg; node shot.cjs $n m "$@"
montage m_${n}_*.jpg -tile 6x -geometry 330x587+3+3 blatt_$n.jpg 2>/dev/null || { k=$(ls m_${n}_*.jpg|wc -l); ffmpeg -v error -y -pattern_type glob -i "m_${n}_*.jpg" -vf "scale=330:-1,tile=6x$(( (k+5)/6 )):padding=4" -frames:v 1 blatt_$n.jpg; }
