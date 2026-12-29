"""9453 with its first group kept: the one margin above 12 in check67.py. Full search, shuffle control, and the key grade A/B hits of its best order against 2000 random orders.
   KODST=cyphersolver/targets/kodst1920 python3 check9453.py"""
import sys,random,csv
import os
KODST=os.environ.get('KODST','cyphersolver/targets/kodst1920'); sys.path.insert(0,KODST); import fit
lp,_=fit.frame_logp()
g=[]; on=False
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sheets.txt')):
    if l.startswith('[9453'): on=True; continue
    if l.startswith('['): on=False
    if on: g+=l.split()
tau,score,m=fit.search(g,lp)
rnd=random.Random(1920); null=max(float(fit.totals([''.join(rnd.sample(u,4)) for u in g],lp).max()) for _ in range(10))
KEY={r['unit']:r['grade'] for r in csv.DictReader([l for l in open(os.path.join(KODST,'key.tsv')) if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE) if r['unit']}
ab=lambda o:sum(1 for u in g if KEY.get(''.join(o[int(c)] for c in u),'') in ('A','B'))
real=ab(tau); rr=random.Random(53); ctl=[]
for _ in range(2000):
    p=list('0123456789'); rr.shuffle(p); ctl.append(ab(''.join(p)))
import statistics
print("groups",len(g),"order",tau,"margin",round(m,1),"above best shuffle",round(score-null,1),'AB hits',real,'random max',max(ctl),'mean',round(statistics.mean(ctl),1),'>=real',sum(x>=real for x in ctl))
