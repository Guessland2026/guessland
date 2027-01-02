# Standbilder: b.sh <film> s|m <...>; Ergebnis bl.jpg
export NODE_PATH=$(npm root -g); n=$1;k=$2; shift 2; rm -f st_${n}_*.jpg m_${n}_*.jpg; timeout 500 node shot.cjs $n $k "$@" && montage $(ls -v ${k/s/st}_${n}_*.jpg) -resize ${B:-480}x -tile ${K:-4}x -geometry +4+4 bl_$n.jpg
