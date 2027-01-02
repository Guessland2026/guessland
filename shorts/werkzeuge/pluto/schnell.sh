# schnell.sh <nr>: ein Film auf beiden Kernen
n=$1; export NODE_PATH=$(npm root -g) SKAL=.9 MSA=0
node shot.cjs f$n e && python3 ton.py $n; (node shot.cjs f$n r 0 .5 > log_${n}a 2>&1) & node shot.cjs f$n r .5 1 > log_${n}b 2>&1; wait; bash bau.sh $n > bau_$n.log 2>&1
