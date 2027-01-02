# nachb.sh <nr> <szene...>: nur diese Szenen neu rechnen (aktuellen Stand uebernehmen, Bilder loeschen, neu anstellen). Der Film darf gerade nicht laufen.
n=$1; shift; d=/home/claude/r_$n; cp f$n.js neu.js h.js start.js $d/; python3 - $n "$@" <<'P'
import sys,json,os
n,*ids=sys.argv[1:];d=f'/home/claude/r_{n}/';Z=json.load(open(d+f'zeit_{n}.json'));S=Z['S'];k=0
for i,s in enumerate(S):
    if s['id'] in ids:
        a=int(s['t']*24)-1;b=int((S[i+1]['t'] if i+1<len(S) else Z['D'])*24)+2
        for j in range(max(0,a),b):
            p=d+f'fr_f{n}/{j:05d}.jpg'
            if os.path.exists(p): os.remove(p);k+=1
print(n,'geloescht',k)
P
cd /home/claude; grep -vx $n erledigt.txt > e.tmp; cat e.tmp > erledigt.txt; grep -qx $n reihe.txt || echo $n >> reihe.txt
