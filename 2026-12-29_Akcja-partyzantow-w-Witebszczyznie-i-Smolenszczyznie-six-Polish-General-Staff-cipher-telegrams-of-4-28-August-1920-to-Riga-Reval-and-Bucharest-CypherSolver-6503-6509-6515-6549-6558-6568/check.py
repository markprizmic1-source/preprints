"""Recounts every number in the paper. Run: KODST=path/to/cyphersolver/targets/kodst1920 python3 check.py  (NumPy; some minutes)"""
import os,sys,csv,random,re
KD=os.environ.get('KODST','cyphersolver/targets/kodst1920'); H=os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode=True; sys.path.insert(0,KD); import fit
rd=lambda p:list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in rd(KD+'/key.tsv') if r['unit']}; V={r['unit']:r for r in rd(H+'/values.tsv')}
T={}
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    if l[0]=='@': k=l[1:].split()[0]; T[k]=[]
    else: T[k]+=l.split()
SEG=[]
for l in open(H+'/orders.tsv',encoding='utf-8'):
    if l.startswith('#'): continue
    c=l.split(); a=int(c[2]) if len(c)>2 else 1; b=int(c[3]) if len(c)>3 and c[3]!='-' else None; o=int(c[4]) if len(c)>4 else 0
    s=''.join(T[c[0].split('.')[0]][a:b])[o:]; SEG.append((c[0],c[1],[s[i:i+4] for i in range(0,len(s)-3,4)]))
def tier(u):
    if u in V: return V[u]['tier']
    r=K.get(u) or {}
    return 'P' if r.get('value') and r['grade'] in 'AB' else 'U'
val=lambda u:(V[u]['value'] if u in V else (K.get(u) or {}).get('value') if tier(u)=='P' else f'<{u}>')+('?' if tier(u)=='C' else '')
AB={u for u,r in K.items() if r.get('value') and r['grade'] in 'AB'}
dec=lambda tau,gs:[''.join(tau[int(x)] for x in g) for g in gs]
lp,c=fit.frame_logp()
import numpy as np
_P=fit.perms(); COL=[_P[:,d].astype(np.int16) for d in range(10)]; LP=lp.astype(np.float32)
def totals(gs):  # same sum as fit.totals, column-wise for speed
    t=np.zeros(len(COL[0]),np.float32)
    for g in gs:
        a,b,c_,d=(COL[int(x)] for x in g); i=a*1000; i=i+b*100; i+=c_*10; i+=d; t+=LP[i]
    return t
def search(gs):  # same as fit.search
    t=totals(gs); i=int(np.argmax(t)); df=np.zeros(len(t),bool)
    for d in sorted({int(x) for g in gs for x in g}): df|=COL[d]!=COL[d][i]
    j=int(np.argmax(np.where(df,t,-np.inf))); return ''.join(str(int(c[i])) for c in COL),float(t[i]),float(t[i]-t[j])
print('FITS: search over all 10! digit orders; rule margin >= 12 and >= 15 above the best of 10 shuffled texts; then 2000 random orders'); D={}
for k,want,gs in SEG:
    tau,sc,m=search(gs); r=random.Random(1920)
    mx=max(float(totals([''.join(r.sample(g,4)) for g in gs]).max()) for _ in range(10))
    real=sum(u in AB for u in dec(want,gs)); rr=[]
    for _ in range(2000):
        d=list('0123456789'); r.shuffle(d); rr.append(sum(u in AB for u in dec(d,gs)))
    print(f"{k:10s} n={len(gs):3d} order={want} margin={m:.1f} above_null={sc-mx:.1f} keyAB={real} random_max={max(rr)} (>=real {sum(x>=real for x in rr)}/2000)"+('' if tau==want else f'  SEARCH GIVES {tau}')+('' if m>=12 and sc-mx>=15 else '  FAILS THE RULE'),flush=True)
    D.setdefault(k.split('.')[0],[]).extend(dec(want,gs))
for r in rd(H+'/emendations.tsv'):  # clerk's slips and filler units, listed with reasons
    us=D[r['text']]; i=int(r['unit'])-1; assert us[i]==r['decoded'],(r,us[i])
    if r['read_as']=='-': us[i]=None
    else: us[i]=r['read_as']
D={k:[u for u in us if u] for k,us in D.items()}
W={}
for s in open(H+'/texts.md',encoding='utf-8').read().split('\n## ')[1:]:
    p=[l for l in s.split('\n') if l.startswith('PL:')][0][3:]; w=[x for x in p.split() if re.search(r'\w|\[',x)]
    W[s.split(' |')[0]]=(len(w),sum('[' in x for x in w),sum('(?)' in x and '[' not in x for x in w))
print('COUNTS  P key A/B; X earlier work; N new, two or more places or outside support; S new, one place, fixed by spelling or print; C conjecture; U open. Words with a hole or a conjecture count as unread.')
tot=dict.fromkeys('PXNSCU',0); tw=[0,0,0]
for k,us in D.items():
    q={t:sum(tier(u)==t for u in us) for t in 'PXNSCU'}; n=len(us); r=n-q['C']-q['U']; w=W[k]
    for t in q: tot[t]+=q[t]
    tw=[a+b for a,b in zip(tw,w)]
    print(f"{k:7s} units {r}/{n} ({100*r/n:.1f}%) key alone {100*q['P']/n:.1f}% {q}; words {w[0]-w[1]-w[2]}/{w[0]} ({100*(w[0]-w[1]-w[2])/w[0]:.1f}%)")
n=sum(tot.values()); r=n-tot['C']-tot['U']
print(f"ALL units {r}/{n} ({100*r/n:.1f}%), key A/B alone {100*tot['P']/n:.1f}%, with earlier work {100*(tot['P']+tot['X'])/n:.1f}%, new N {100*tot['N']/n:.1f}%, new S {100*tot['S']/n:.1f}%, without S {100*(r-tot['S'])/n:.1f}%; {tot}; words {tw[0]-tw[1]-tw[2]}/{tw[0]} ({100*(tw[0]-tw[1]-tw[2])/tw[0]:.1f}%), conjectures {tw[2]}")
print('READINGS, unit by unit')
for k,us in D.items(): print(f'[{k}]',' | '.join(val(u) for u in us))
print('CONTROL: the correction in 6568 applied to dispatch 38301 (old catalogue 9328), order 5436729180')
g=[];
for l in open(H+'/t9328.txt',encoding='utf-8'):
    if l[0]!='@': g+=l.split()
print('group 15 of the sheet:',g[14]); b=g[1:]; tau='5436729180'
def st(gs,o):
    s=''.join(gs)[o:]; us=dec(tau,[s[i:i+4] for i in range(0,len(s)-3,4)]); return float(sum(lp[int(u)] for u in us)),sum(u in AB for u in us),len(us)
for n,gs in (('as sent',b),('group 15 left out',b[:13]+b[14:])):
    r=[st(gs,o) for o in range(4)]; o=max(range(4),key=lambda i:r[i][0]); print(f"{n}: best cut offset {o}, frequency score {r[o][0]:.1f}, key A/B units {r[o][1]}/{r[o][2]}")
