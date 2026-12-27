# warte.sh N: wartet bis Zeile N in alle.log, macht dann Uebersicht a.jpg
n=$1; for i in $(seq 1 114); do [ $(grep -c "FERTIG\|FEHLER" alle.log) -ge $n ] && break; sleep 5; done
l=$(grep "FERTIG\|FEHLER" alle.log | sed -n ${n}p); [ -z "$l" ] && { ls -d fr_*_ohne; for d in $(ls -td fr_*_ohne|head -1); do ls $d|wc -l; done; date; exit; }
echo "$l"; o=$(echo "$l"|sed 's/^FERTIG //;s/ [0-9]* s$//'); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$o.mp4"); echo $d
ffmpeg -v error -y -i "$o.mp4" -vf "fps=20/$d,scale=180:-1,tile=10x2" -frames:v 1 a.jpg; ls -la "$o.mp4"; date
