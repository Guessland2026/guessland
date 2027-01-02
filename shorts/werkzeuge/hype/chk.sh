cp $1.js /tmp/$1.mjs; node --check /tmp/$1.mjs 2>&1 | head -4 | cut -c1-3000 | python3 -c "
import sys
L=sys.stdin.read().split('\n')
if len(L)>2:
  p=L[2].find('^'); print(L[0]); print(L[1][max(0,p-150):p+60])"
