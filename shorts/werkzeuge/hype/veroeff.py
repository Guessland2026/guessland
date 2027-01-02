"""python3 veroeff.py <nr>: Video ins Repo, Eintrag in plan.json, Link pruefen, daten.json fuer die Seite schreiben"""
import sys,json,subprocess,shutil,os,time
R='/home/claude/sv';H='/home/claude/hype';n=int(sys.argv[1])
def sh(c): 
    r=subprocess.run(c,shell=True,cwd=R,capture_output=True,text=True)
    if r.returncode: sys.exit(c+'\n'+r.stdout+r.stderr)
    return r.stdout.strip()
FUSS='\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01BE2QB3f38ujg4uyPbTKq1x'
A="You're so cooked that ";E='\n\nDid you spot Gary the goose? He is in every scene.\nOriginal 3D animation, AI voice.'
Q={1:('guessland','you flew to Australia and landed in Austria 🐄 #shorts','Australia or Austria: which one would you land in by accident?',['guessland','australia','austria','geography','funny animation','raccoon','3d animation','gary the goose']),
2:('maplies',"you're Italy and you forgot Sicily 🥾 #shorts",'Italy went shopping and left Sicily behind. Which country would forget something too?',['map lies','italy','sicily','geography','funny maps','3d animation','gary the goose']),
3:('historyroyale','you invaded the frozen food aisle 🧊 #shorts','Napoleon vs. the self checkout: who wins next time?',['history royale','napoleon','history','funny history','self checkout','3d animation','gary the goose']),
4:('gravity','you flew to the moon because the fridge was empty 🧀 #shorts','Would you take a bite of the moon?',['gravity check','moon','space','funny space','astronaut','3d animation','gary the goose']),
5:('guessland','you stole the equator 🌍 #shorts','What would you do with forty thousand kilometers of equator?',['guessland','equator','earth','geography','penguin','raccoon','3d animation','gary the goose']),
6:('maplies','you washed the world map and Greenland shrank 🧺 #shorts',"Did you know Africa is about 14 times bigger than Greenland? Most maps don't show that.",['map lies','greenland','new zealand','world map','mercator','geography','3d animation','gary the goose']),
7:('historyroyale','you surrendered to a robot vacuum 🤖 #shorts','Napoleon or the robot vacuum: whose side are you on?',['history royale','napoleon','robot vacuum','history','funny history','3d animation','gary the goose']),
8:('gravity','you unplugged gravity to charge your phone 🔌 #shorts','Gravity or phone battery: which one would you unplug?',['gravity check','gravity','physics','zero gravity','funny science','3d animation','gary the goose']),
9:('guessland','you went for a swim in the Sahara 🏜️ #shorts','The Sahara covers about nine million square kilometers. Where would you put your towel?',['guessland','sahara','desert','geography','camel','funny animation','raccoon','3d animation','gary the goose']),
10:('maplies',"you're Italy and you went on a date with a boot 🥾 #shorts",'Italy, Louisiana and an upside down New Zealand: which one looks most like a boot?',['map lies','italy','louisiana','new zealand','geography','funny maps','3d animation','gary the goose']),
11:('historyroyale','you rode into battle on a carousel 🎠 #shorts','Will Napoleon ever catch the pig?',['history royale','napoleon','carousel','history','funny history','3d animation','gary the goose']),
12:('gravity','you adopted a black hole named Kevin 🕳️ #shorts','What should Kevin eat next?',['gravity check','black hole','space','physics','funny space','astronaut','3d animation','gary the goose']),
13:('guessland','you fixed the Leaning Tower of Pisa 🗼 #shorts','What would you straighten next?\nThe tilt of the Earth really is why we have seasons.',['guessland','leaning tower of pisa','italy','geography','earth','seasons','raccoon','3d animation','gary the goose']),
14:('maplies','you hung the world upside down 🙃 #shorts','North up is only a habit: space has no up. Would you hang your map this way?',['map lies','world map','upside down map','geography','penguin','polar bear','3d animation','gary the goose']),
15:('historyroyale','you brought a cannon to mini golf ⛳ #shorts','Napoleon needs 812 shots, Gary needs one. What is your record?',['history royale','napoleon','mini golf','cannon','history','funny history','3d animation','gary the goose']),
16:('gravity','you gave Saturn a bath 🪐 #shorts','Saturn really is less dense than water. Jupiter is not. Which planet would you put in the tub?',['gravity check','saturn','jupiter','planets','space','physics','funny science','3d animation','gary the goose'])}
k,t,b,tags=Q[n]; P=f'shorts/hype/{n}_{k}.mp4'
sh('git pull --rebase -q'); shutil.copy(f'{H}/f{n}.mp4',f'{R}/{P}')
W=f'{R}/shorts/werkzeuge/hype'
for f in sorted(os.listdir(H)):
    if f.endswith(('.js','.py','.sh','.cjs','.md')) or f in('texte.json','louisiana.json'):
        if f not in('h_alt.js','f8t.js','patch.py'): shutil.copy(f'{H}/{f}',W)
shutil.copy(f'{H}/t/formen.json',W+'/t')
sh(f'git add --sparse {P} shorts/werkzeuge/hype'); sh(f'git commit -qm "Hype-Video {n} ({k}) fertig{FUSS}"'); sh('git pull --rebase -q; git push -q origin shorts-videos'); c=sh(f'git log -1 --format=%H -- {P}')
L=f'https://raw.githubusercontent.com/guessland2026/guessland/{c}/{P}'
p=f'{R}/shorts/hype/plan.json'; J=json.load(open(p)); i=0 if (n-1)%8<4 else 1;tag=3+(n-1)//8; zeit=J['slots'][k][i]
v={'nr':n,'kanal':k,'publish_at':f'2027-01-{tag:02d}T{zeit}:00+01:00','song':'Voyage Voyage (Electro Edit)','start':'0:00','titel':A+t,'beschreibung':b+E,'tags':tags,'datei':L,'status':'gebaut','video':''}
assert len(v['titel'])<=90,len(v['titel']); J['videos']=sorted([q for q in J['videos'] if q['nr']!=n]+[v],key=lambda q:q['nr'])
json.dump(J,open(p,'w'),ensure_ascii=False,indent=1); json.load(open(p)); sh('git add --sparse shorts/hype/plan.json'); sh(f'git commit -qm "Hype-Video {n} in plan.json{FUSS}"'); sh('git pull --rebase -q; git push -q origin shorts-videos')
for _ in range(12):
    h=subprocess.run(f'curl -sIL -m 30 {L} | grep -E "^HTTP" | tail -1',shell=True,capture_output=True,text=True).stdout.strip()
    if '200' in h: break
    time.sleep(5)
N={'guessland':('Guessland','#0a5cff','#ffffff'),'maplies':('Map Lies','#007a45','#ffffff'),'historyroyale':('History Royale','#7a1020','#ffffff'),'gravity':('GravityCheck3D','#ffb400','#111111')}
FI={1:'Der Waschbär will nach Australien',2:'Italien vergisst Sizilien',3:'Napoleon erobert die Tiefkühlabteilung',4:'Newt fliegt für einen Snack zum Mond',5:'Der Waschbär klaut den Äquator',6:'Italien wäscht die Weltkarte',7:'Napoleon gegen den Saugroboter',8:'Newt zieht den Stecker der Schwerkraft',9:'Der Waschbär geht in der Sahara baden',10:'Italien hat ein Date mit einem Stiefel',11:'Napoleon reitet auf dem Karussell in die Schlacht',12:'Newt adoptiert ein Schwarzes Loch',13:'Der Waschbär stellt den Turm von Pisa gerade',14:'Italien hängt die Welt verkehrt herum auf',15:'Napoleon bringt eine Kanone zum Minigolf',16:'Newt badet den Saturn'}
D=json.load(open(sys.argv[2])); e=next((q for q in D['videos'] if q['nr']==n),None)
if not e:
    e={'nr':n,'kanal':N[k][0],'figur':FI[n],'farbe':N[k][1],'schrift':N[k][2],'song':'Voyage Voyage (Electro Edit)','von':'Desireless, DJ Allan Back, DJ WS','start':'0:00','termin':f"{['So','Mo','Di','Mi','Do','Fr','Sa'][(tag-3)%7]}, {tag}.1., {zeit}",'datei':''}; D['videos'].append(e)
e['datei']=L; D['videos'].sort(key=lambda q:q['nr']); json.dump(D,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print(h,L,len(v['titel']))
