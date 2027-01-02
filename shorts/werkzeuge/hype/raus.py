"""python3 raus.py <nr> <daten.json>: fertige Langfassung ins Repo, NUR datei und status in plan.json, Link pruefen, NUR datei in daten.json"""
import sys,json,subprocess,shutil,os,time
R='/home/claude/sv';H='/home/claude/hype';n=int(sys.argv[1])
def sh(c):
    r=subprocess.run(c,shell=True,cwd=R,capture_output=True,text=True)
    if r.returncode: sys.exit(c+'\n'+r.stdout+r.stderr)
    return r.stdout.strip()
FUSS='\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01BE2QB1D6MkQjVJbRRF53n1'
p=f'{R}/shorts/hype/plan.json'; k=next(q for q in json.load(open(p))['videos'] if q['nr']==n)['kanal']; P=f'shorts/hype/{n}_{k}.mp4'
sh('git pull --rebase -q'); shutil.copy(f'{H}/f{n}.mp4',f'{R}/{P}'); W=f'{R}/shorts/werkzeuge/hype'; os.makedirs(W+'/teile',exist_ok=True)
for f in sorted(os.listdir(H)):
    if f.endswith(('.js','.py','.sh','.cjs','.md')) or f in('texte.json','louisiana.json','ec.json'): shutil.copy(f'{H}/{f}',W)
for f in os.listdir(H+'/teile'): shutil.copy(f'{H}/teile/{f}',W+'/teile')
shutil.copy(f'{H}/t/formen.json',W+'/t')
sh(f'git add --sparse {P} shorts/werkzeuge/hype'); sh(f'git commit -qm "Hype-Video {n} ({k}), Langfassung fertig{FUSS}"'); sh('git pull --rebase -q && git push -q origin shorts-videos'); c=sh(f'git log -1 --format=%H -- {P}')
L=f'https://raw.githubusercontent.com/guessland2026/guessland/{c}/{P}'
J=json.load(open(p)); v=next(q for q in J['videos'] if q['nr']==n); assert v['status'] in('offen','gebaut'); v['datei']=L; v['status']='gebaut'
T=[q['titel'] for q in J['videos'] if q['status']!='ersetzt']; assert len(T)==len(set(T)),'Titel doppelt'
json.dump(J,open(p,'w'),ensure_ascii=False,indent=1); json.load(open(p)); sh('git add --sparse shorts/hype/plan.json'); sh(f'git commit -qm "Hype-Video {n} in plan.json{FUSS}"'); sh('git pull --rebase -q && git push -q origin shorts-videos')
for _ in range(12):
    h=subprocess.run(f'curl -sIL -m 30 {L} | grep -E "^HTTP" | tail -1',shell=True,capture_output=True,text=True).stdout.strip()
    if '200' in h: break
    time.sleep(5)
D=json.load(open(sys.argv[2])); next(q for q in D['videos'] if q['nr']==n)['datei']=L; json.dump(D,open(sys.argv[2],'w'),ensure_ascii=False,indent=1); print(h,L)
