"""Recounts every number in the paper on dispatch 38301 (Kod St I, CAW-WBH I.301.8.640, part 6, PDF pp. 46-47).
Run: git clone https://github.com/dbourdeau/cyphersolver ; KODST=cyphersolver/targets/kodst1920 python3 check.py   (NumPy; under 2 minutes)"""
import os,sys,csv,random,re
KD=os.environ.get('KODST','cyphersolver/targets/kodst1920'); H=os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode=True; sys.path.insert(0,KD); import fit, numpy as np
rd=lambda p:list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in rd(KD+'/key.tsv') if r['unit']}; V={r['unit']:r for r in rd(H+'/values.tsv')}
AB={u for u,r in K.items() if r.get('value') and r['grade'] in 'AB'}
T={}
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    if l[0]=='@': k=l[1:].split()[0]; T[k]=[]
    else: T[k]+=l.split()
O=[l.split('\t') for l in open(H+'/orders.tsv',encoding='utf-8') if not l.startswith('#')]
cut=lambda g,o=0:(lambda s:[s[i:i+4] for i in range(0,len(s)-3,4)])(''.join(g)[o:])
dec=lambda tau,gs:[''.join(tau[int(x)] for x in g) for g in gs]
tier=lambda u:V[u]['tier'] if u in V else 'P' if u in AB else 'U'
val=lambda u:(V[u]['value'] or f'<{u}>' if u in V else K[u]['value'] if u in AB else f'<{u}>')+('?' if tier(u)=='C' else '')
lp,_=fit.frame_logp(); score=lambda us:float(sum(lp[int(u)] for u in us))
P=fit.perms(); COL=[P[:,d].astype(np.int16) for d in range(10)]; LP=lp.astype(np.float32)
def totals(gs):  # same sum as fit.totals, column-wise for speed
    t=np.zeros(len(COL[0]),np.float32)
    for g in gs:
        a,b,c,d=(COL[int(x)] for x in g); i=a*1000; i=i+b*100; i+=c*10; i+=d; t+=LP[i]
    return t
def search(gs):
    t=totals(gs); i=int(np.argmax(t)); df=np.zeros(len(t),bool)
    for d in sorted({int(x) for g in gs for x in g}): df|=COL[d]!=COL[d][i]
    return ''.join(str(int(c[i])) for c in COL),float(t[i]),float(t[i]-np.max(np.where(df,t,-np.inf)))
print('COPIES'); f,s=T['9328'],T['9328s']; n=len(s)-1
print(f"groups with the indicator: full {len(f)}, short {len(s)}; the first {n} agree: {f[:n]==s[:n]}; group 14 = {f[13]}, group 15 = {f[14]}")
print('THE DOUBLED GROUP: with it and without it, every cut offset, order 5436729180 (frequency score; key A/B units)')
tau=O[0][1]
for name,g in (('as typed',f[1:]),('group 15 left out',f[1:14]+f[15:])):
    print(f"  {name}: "+'; '.join(f"offset {o}: {score(us):.1f}, {sum(u in AB for u in us)}/{len(us)}" for o in range(4) for us in [dec(tau,cut(g,o))]))
    print('    code digits before / after the place, cut from the start: '+' '.join(dec(tau,cut(g))[:22]))
D={}
print('FITS: search over all 10! digit orders, no plaintext; rule: margin >= 12 and >= 15 above the best of 10 shuffled texts; then 2000 random orders')
for k,want,om,pencil in O:
    g=T[k][1:int(om)-1]+T[k][int(om):]; gs=cut(g); tau,sc,m=search(gs); r=random.Random(1920)
    mx=max(float(totals([''.join(r.sample(x,4)) for x in gs]).max()) for _ in range(10)); D[k]=us=dec(want,gs); real=sum(u in AB for u in us); rr=[]
    for _ in range(2000):
        d=list('0123456789'); r.shuffle(d); rr.append(sum(u in AB for u in dec(d,gs)))
    print(f"{k}: units {len(gs)} (pencil count on the sheet {pencil.strip()}), digits over {len(''.join(g))%4}, order {tau} {'= stated' if tau==want else 'DIFFERS'}, margin {m:.1f}, above null {sc-mx:.1f}, key A/B {real}, best random {max(rr)} (>= real {sum(x>=real for x in rr)}/2000)")
us=D['9328']; print('short copy = units 1-93 of the full text:',D['9328s']==us[:93])
q={t:sum(tier(u)==t for u in us) for t in 'PXNSCU'}; n=len(us); r=n-q['C']-q['U']; pc=lambda x:f"{x} ({100*x/n:.1f}%)"
p=[l for l in open(H+'/texts.md',encoding='utf-8') if l.startswith('PL:')][0][3:]; w=[x for x in p.split() if re.search(r'\w|\[',x)]; bad=[x for x in w if '[' in x]
print('COUNTS  P key A/B; X earlier work; N new, two or more telegrams; S new, one place, fixed by spelling; C conjecture; U open')
print(f"units read {r}/{n} ({100*r/n:.1f}%): key alone {pc(q['P'])}, with earlier work {pc(q['P']+q['X'])}, new N {pc(q['N'])}, new S {pc(q['S'])}; {q}")
print(f"words read {len(w)-len(bad)}/{len(w)} ({100*(len(w)-len(bad))/len(w):.1f}%); not read: {' '.join(bad)}")
sh=w[:next(i for i,x in enumerate(w) if x.startswith('asygnow'))+1]; b2=[x for x in sh if '[' in x]; print(f"short copy: words {len(sh)-len(b2)}/{len(sh)}")
print('READING, unit by unit'); print(' | '.join(val(u) for u in us))
