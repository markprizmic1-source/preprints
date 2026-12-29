"""Recount for Prizmic 2026, five Kod St I telegrams of February 1920 (Kod St I, CAW-WBH I.301.8.652/2 pp. 43-54, 57). usage: python3 -I check.py CYPHERSOLVER_CLONE
Needs transcriptions.txt and values.tsv beside this file. Tests every digit order against targets/kodst1920/fit.py (needs numpy)."""
import sys,csv,os,random
R=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(R,'targets/kodst1920')); sys.dont_write_bytecode=True
import fit
def tsv(p): return list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv')}; V={r['unit']:r for r in tsv(H+'/values.tsv')}
PR=R+'/research/kodst1920_key_proposals_2026-12/'; N={r['unit'] for r in tsv(PR+'new_key_rows.tsv')}; GC={r['unit'] for r in tsv(PR+'grade_c_promotions.tsv')}
OLD={'0710','5002','3829','6918','5538','8819','7045','0634','1650','2215','9659'}   # batch 8 / batch 10 lists
lp,_=fit.frame_logp(); D={}; cur=None; T={}
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l.startswith('@'): cur,o=l[1:].split()[:2]; D[cur]=(o,[])
    elif l.strip() and l[0]!='#': D[cur][1].extend(l.split())
def cl(p,i,u):
    if '?' in u: return 'copy'                       # hole filled by the sister copies
    if p=='p47' and u=='3828': return 'open'         # value known elsewhere, does not fit here
    if (p,u) in(('p54','9801'),('p54','6887'),('p53','1919')): return 'copy' # clerk's slip, two sister copies agree
    if u in V and V[u]['grade'] in 'AB': return 'own'   # values.tsv goes before the key (version 2)
    k=K.get(u)
    if k and k['value'] and k['grade'] in 'AB': return 'pub'
    if u in V: return 'own' if V[u]['grade'] in 'AB' else 'open'
    if u in OLD or u in N: return 'other'
    if k and k['value']: return 'Cp' if u in GC else 'C'
    return 'open'
print('page units order       margin above | random-order control: best key-A/B count of 2000 random orders (orders >= real) | published A/B | +other lists | +own A/B | +C with agp1p7 evidence | +rest of C | open')
for p,(o,t) in D.items():
    g=t[1:]; q=[x for x in g if x.isdigit()]; tau,sc,m=fit.search(q,lp); r=random.Random(1920)
    nul=max(float(fit.totals([''.join(r.sample(x,4)) for x in q],lp).max()) for _ in range(10)); assert tau==o,(p,tau,o)
    u=[''.join(o[int(c)] if c.isdigit() else '?' for c in x) for x in g]; c=[cl(p,i,x) for i,x in enumerate(u)]; n=len(u); f=lambda *k:sum(x in k for x in c)
    a=[f('pub'),f('pub','other','copy'),f('pub','other','copy','own'),f('pub','other','copy','own','Cp'),n-f('open')]
    rr=random.Random(7); best=0; ge=0
    for _ in range(2000):
        z=list('0123456789'); rr.shuffle(z); z=''.join(z)
        h=sum(1 for x in g if x.isdigit() and (lambda w:(K.get(w) or {}).get('grade','') in('A','B') and K[w]['value'])(''.join(z[int(ch)] for ch in x)))
        best=max(best,h); ge+=h>=a[0]
    T[p]=(n,a); print(p,n,o,f'{m:.1f} {sc-nul:.1f} | rnd {best} ({ge}/2000) |',' | '.join(f'{x} ({x/n:.1%})' for x in a),'|',' '.join(x for x,y in zip(u,c) if y=='open'))
MAIN={'9244':'p44','9245 Riga':'p47','9245 front':'p48','9246':'p49','9247':'p54','9270':'p57'}  # fullest copy of each text
print('\nfullest copy of each text:'); S=[0]*6
for k,p in MAIN.items():
    n,a=T[p]; S=[S[0]+n]+[x+y for x,y in zip(S[1:],a)]; print(k,p,n,' | '.join(f'{x/n:.1%}' for x in a))
print('all',S[0],' | '.join(f'{x} ({x/S[0]:.1%})' for x in S[1:]))
