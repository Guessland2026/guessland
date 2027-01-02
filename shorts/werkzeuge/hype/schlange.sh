# arbeitet schlange.txt ab (je Zeile eine Nummer), ein Film nach dem anderen
touch fertig.txt; while true; do n=$(grep -vxFf fertig.txt schlange.txt 2>/dev/null | head -1); [ -z "$n" ] && { [ -f stopp ] && exit; sleep 5; continue; }; while pgrep -f "bash bau.sh" >/dev/null; do sleep 3; done; bash bau.sh $n >> schlange.log 2>&1; echo $n >> fertig.txt; done
