"""Recount for: plot
usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]
Decodes each sheet with targets/kodst1920/key.tsv (parsed with QUOTE_NONE) plus values.tsv, recounts every share in the paper,
and runs a control of 2,000 random digit orders. With 'fit' it also re-derives each digit order with the target's own fit.py
(all 10! permutations; margin and ten shuffled controls), which takes about 30 s a sheet.
Counting tiers: key A/B; C = key grade-C value that fits every use; P = value that also makes sense in an independent telegram
(incl. values of other solvers, credited in values.tsv); S = value known from this paper's texts only, forced by the word.
A group lost on the sheet (?) and a unit with no value count as unread."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
K={r['unit']:r for r in csv.DictReader([l for l in open(os.path.join(R,'targets/kodst1920/key.tsv'),encoding='utf-8') if l[0]!='#'],delimiter='\t',quoting=csv.QUOTE_NONE) if r['unit']}
V={}
for l in open(os.path.join(H,'values.tsv'),encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0].isdigit(): V[p[0]]=(p[1],p[2])
S=[];cur=None
for l in open(os.path.join(H,'transcriptions.txt'),encoding='utf-8'):
    if l.startswith('@'): n,pg,tau=l[1:].split()[:3]; cur=[n,pg,tau,[]]; S.append(cur)
    elif not l.startswith('#') and cur: cur[3]+=l.split()
def tier(u):
    r=K.get(u) or {}
    if r.get('grade') in('A','B') and r.get('value'): return 'AB'
    if u in V: return V[u][1]
    return None
def val(u):
    if u in V: return V[u][0]
    r=K.get(u) or {}; return r.get('value') or '['+u+']'
tot={'n':0,'AB':0,'C':0,'P':0,'S':0}
print('sheet            page units  keyA/B    +C    +P    +S  read     %  %noS   random max (>=real of 2000)')
rnd=random.Random(1920)
for n,pg,tau,g in S:
    body=g[1:]; u=[''.join('?' if c=='?' else tau[int(c)] for c in x) for x in body]
    c={k:0 for k in('AB','C','P','S')}
    for x in u:
        t=tier(x)
        if t in c: c[t]+=1
    rd=sum(c.values()); N=len(u)
    real=c['AB']; best=0; ge=0; digs=list('0123456789')
    for _ in range(2000):
        rnd.shuffle(digs); t2=''.join(digs)
        h=sum(1 for x in body if '?' not in x and tier(''.join(t2[int(ch)] for ch in x))=='AB')
        best=max(best,h); ge+=h>=real
    print(f"{n:16s} {pg:>4s} {N:5d} {c['AB']:7d} {c['C']:5d} {c['P']:5d} {c['S']:5d} {rd:5d} {rd/N:6.1%} {(rd-c['S'])/N:6.1%}   {best} ({ge}/2000)")
    tot['n']+=N
    for k in c: tot[k]+=c[k]
t=tot; rd=t['AB']+t['C']+t['P']+t['S']
print(f"ALL                   {t['n']:5d} {t['AB']:7d} {t['C']:5d} {t['P']:5d} {t['S']:5d} {rd:5d} {rd/t['n']:6.1%} {(rd-t['S'])/t['n']:6.1%}   key A/B alone {t['AB']/t['n']:.1%}")
if len(sys.argv)>2 and sys.argv[2]=='fit':
    sys.path.insert(0,os.path.join(R,'targets/kodst1920')); sys.dont_write_bytecode=True
    import fit
    lp,cnt=fit.frame_logp()
    for n,pg,tau,g in S:
        gs=[x for x in g[1:] if x.isdigit()]
        t2,sc,m=fit.search(gs,lp); r=random.Random(1920)
        nl=max(float(fit.totals([''.join(r.sample(x,4)) for x in gs],lp).max()) for _ in range(10))
        print(f"fit {n:16s} p.{pg}: order {t2} (sheet uses {tau}{' same' if t2==tau else ' DIFFERENT'}) score {sc:.1f} margin {m:.1f} above best shuffled {sc-nl:.1f} {'PASS' if len(gs)>=8 and m>=12 and sc-nl>=15 else 'FAIL'}")
