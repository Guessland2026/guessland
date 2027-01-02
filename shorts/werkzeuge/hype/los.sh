# los.sh <nr>: Stand einfrieren nach ../r_<nr> und hinten anstellen (ein Film nach dem anderen, waehrend hier weitergebaut wird)
n=$1; d=/home/claude/r_$n; mkdir -p $d; cp *.wav *.js *.cjs *.py *.sh *.json $d/; rm -rf $d/t; cp -r t $d/t; ln -sfn $PWD/node_modules $d/node_modules; echo $n >> /home/claude/reihe.txt
