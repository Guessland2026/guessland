# alle.sh: arbeitet warteschlange.txt ab (Zeilen: skript|Ausgabename), 2 Prozesse je Film
export NODE_PATH=$(npm root -g) OHNE=1 SKAL=1 MSA=0; touch erledigt.txt
while true; do z=""; while IFS= read -r l; do [ -n "$l" ] && ! grep -qxF "$l" erledigt.txt && { z="$l"; break; }; done < warteschlange.txt
 [ -z "$z" ] && { sleep 10; [ -f stopp ] && exit; continue; }
 n=${z%%|*}; o=${z#*|}; a=$(date +%s); rm -rf fr_${n}_ohne
 node shot.cjs $n r 0 .5 > log_${n}_1 2>&1 & p=$!; sleep 4; node shot.cjs $n r .5 1 > log_${n}_2 2>&1; wait $p
 if bash fertig.sh $n "$o.mp4" > log_${n}_f 2>&1; then echo "FERTIG $o $(( $(date +%s)-a )) s"; else echo "FEHLER $o"; tail -3 log_${n}_f; fi
 echo "$z" >> erledigt.txt; done
