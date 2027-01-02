"""python3 raus_pluto.py <nr>: Pluto-Video ins Repo, plan.json auf gebaut, Link pruefen"""
import sys,json,subprocess,shutil,os,time
R='/home/claude/g';H='/home/claude/nd';n=int(sys.argv[1])
def sh(c):
    r=subprocess.run(c,shell=True,cwd=R,capture_output=True,text=True)
    if r.returncode: sys.exit(c+'\n'+r.stdout+r.stderr)
    return r.stdout.strip()
FUSS='\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>'
p=f'{R}/shorts/hype/plan.json';P=f'shorts/hype/{n}_gravity.mp4';W=f'{R}/shorts/werkzeuge/pluto';os.makedirs(W,exist_ok=True)
sh('git pull --rebase -q'); os.makedirs(W,exist_ok=True); shutil.copy(f'{H}/f{n}.mp4',f'{R}/{P}')
for f in ['pluto.js','texte_pluto.py','neuton.py','raus_pluto.py','wart.sh','h.js','figur.js','stimme.py','ton.py','klang.py','schnell.sh',f'f{n}.js','LIESMICH.md']: shutil.copy(f'{H}/{f}' if f!='LIESMICH.md' else f'{H}/LIES_pluto.md',f'{W}/{f}')
sh(f'git add --sparse {P} shorts/werkzeuge/pluto'); sh(f'git commit -qm "Pluto-Video {n} fertig (GravityCheck3D){FUSS}"'); sh('git pull --rebase -q && git push -q origin shorts-videos'); c=sh(f'git log -1 --format=%H -- {P}')
L=f'https://raw.githubusercontent.com/guessland2026/guessland/{c}/{P}'
J=json.load(open(p)); v=next(q for q in J['videos'] if q['nr']==n); v['datei']=L; v['status']='gebaut'
json.dump(J,open(p,'w'),ensure_ascii=False,indent=1); sh('git add --sparse shorts/hype/plan.json'); sh(f'git commit -qm "Pluto-Video {n} in plan.json{FUSS}"'); sh('git pull --rebase -q && git push -q origin shorts-videos')
for _ in range(12):
    h=subprocess.run(f'curl -sIL -m 30 {L} | grep -E "^HTTP" | tail -1',shell=True,capture_output=True,text=True).stdout.strip()
    if '200' in h: break
    time.sleep(5)
print(h,L)
