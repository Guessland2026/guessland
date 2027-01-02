# los.sh <film>: Stand nach ../s_<film> einfrieren und hinten anstellen
n=$1; d=/home/claude/s_$n; mkdir -p $d; rm -rf $d/fr_$n; cp *.js *.cjs *.py *.sh *.json vo_$n.wav $d/; for q in t k fl node_modules; do ln -sfn $PWD/$q $d/$q; done; echo $n >> /home/claude/sreihe.txt
