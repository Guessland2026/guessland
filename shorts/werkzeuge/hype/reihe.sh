# arbeitet /home/claude/reihe.txt ab, immer nur ein Film
cd /home/claude; touch reihe.txt erledigt.txt; while true; do n=$(grep -vxFf erledigt.txt reihe.txt | head -1); [ -z "$n" ] && { sleep 5; continue; }; (cd r_$n && bash bau.sh $n && cp f$n.mp4 /home/claude/hype/) >> reihe.log 2>&1; echo $n >> erledigt.txt; done
