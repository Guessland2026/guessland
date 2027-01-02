"""mach.py <nr>: baut f<nr>.js aus der Kurzfassung und teile/vor<nr>.js, teile/sz<nr>.js
Szenen in sz ueberschreiben gleichnamige der Kurzfassung. Kopf von sz: // ERSETZT a b c = ton-Zeilen dieser Szenen weglassen; // TAUSCH alt => neu"""
import sys,re,json
def teile(s):
    o=[];d=0;q=None;a=0
    for i,c in enumerate(s):
        if q:
            if c==q and s[i-1]!='\\': q=None
            continue
        if c in '"\'`': q=c
        elif c in '([{': d+=1
        elif c in ')]}': d-=1
        elif c==';' and d==0: o.append(s[a:i+1]); a=i+1
    if s[a:].strip(): o.append(s[a:])
    return o
for n in sys.argv[1:]:
    k=int(n)-20; s=open(f'f{k}.js').read(); ids={x['id'] for x in json.load(open('texte.json'))[n]}
    vor=open(f'teile/vor{n}.js').read(); sz=open(f'teile/sz{n}.js').read()
    weg=set(); ers=[]
    for z in sz.split('\n'):
        if z.startswith('// ERSETZT'): weg|=set(z.split()[2:])
        if z.startswith('// TAUSCH '): ers.append(z[10:].split(' => '))
    s=s.replace(f'/zeit_{k}.json',f'/zeit_{n}.json')
    s=s.replace(f'start({k})',f'start({n})')
    alt=re.search(r'const \{(T,V,[^}]*)\}=h;',s); da=[q.strip() for q in alt[1].split(',')]
    for q in 'T,V,stoff,leucht,glas,mesh,kug,box,zyl,kap,tor,dreh,gr,setz,cl,ez,sm,mix,back,aus,feder,sin,cam,zw,ab,bis,schlauch,form,wack,fell,lw'.split(','):
        if q not in da and not re.search(r'(const |,)%s=(?!=)'%q,s[:s.index('h.film(Z')]) : da.append(q)
    s=s.replace(alt[0],'const {'+','.join(da)+'}=h;',1)
    for a,b in ers:
        assert a in s,('fehlt',a); s=s.replace(a,b)
    IMP="const X=await import('./lang.js')"+('' if re.search(r'import \{[^}]*\bN\b',s) else ",N=await import('./neu.js')")+';\n'
    L=[]
    for z in s.split('\n'):
        if re.match(r'(for\(.*?\))?ton\(',z):
            o=[]
            for t in teile(z):
                m=re.search(r"ton\('(\w+)'",t)
                if m and (m[1] not in ids or m[1] in weg): continue
                o.append(t)
            z=''.join(o)
        L.append(z)
    s='\n'.join(L); a=s.index('h.film(Z,{'); e=s.rindex('\n});') if '\n});' in s else s.rindex('\n},{v2')
    s=s[:a]+IMP+vor+'\n'+s[a:e]+'\n // ---- neue Szenen der Langfassung ----\n'+sz+'\n},{v2:true});\n'+s[e:].split('\n',2)[2] if s[e:].count('\n')>1 else s[:a]+IMP+vor+'\n'+s[a:e]+'\n // ---- neue Szenen der Langfassung ----\n'+sz+'\n},{v2:true});\n'
    open(f'f{n}.js','w').write(s); print('f'+n,len(s))
