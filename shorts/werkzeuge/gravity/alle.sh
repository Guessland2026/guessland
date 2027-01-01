export NODE_PATH=$(npm root -g) FPS=30
while read n m s; do node shot.cjs $n r 0 .5 >l1_$n 2>&1 </dev/null & node shot.cjs $n r .5 1 >l2_$n 2>&1 </dev/null; wait; python3 mux.py $n $m $s /home/claude/grav/$n.mp4 </dev/null && echo FERTIG $n; done <<< "$1"
