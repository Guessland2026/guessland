# v.sh <nr> <anteile> [szenennummern]: schnelle Vorschau
n=$1;a=$2;shift 2; python3 mach.py $n && bash chk.sh f$n; export SKAL=.5 MSA=0 K=${K:-8} B=${B:-240}; timeout 560 bash b.sh f$n m $a "$@"; ls -la bl_f$n.jpg
