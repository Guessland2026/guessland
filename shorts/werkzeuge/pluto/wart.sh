# wart.sh <vorher> <nr...>: wartet auf fertiges Video und rechnet dann die naechsten
v=$1; shift; while pgrep -f "bau.sh $v" >/dev/null; do sleep 5; done; for n in "$@"; do while [ ! -f go_$n ]; do sleep 5; done; bash bau.sh $n > bau_$n.log 2>&1; done
