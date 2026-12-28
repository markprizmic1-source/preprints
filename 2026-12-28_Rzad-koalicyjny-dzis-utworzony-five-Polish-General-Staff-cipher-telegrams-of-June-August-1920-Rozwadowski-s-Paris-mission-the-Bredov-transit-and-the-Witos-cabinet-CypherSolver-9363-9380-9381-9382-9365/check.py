"""Recount for: five Polish General Staff cipher telegrams of June-August 1920 (Kod St I), CAW-WBH I.301.8.640/5, pp. 53-88
(old CypherSolver catalogue 9363, 9380, 9382, 9381, 9365).
usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]     (transcriptions.txt and values.tsv beside this file)
Without 'fit': decodes every text with the digit orders below, prints it and recounts every share in the paper.
With 'fit': also re-derives the digit order of each stretch (between key changes) with CypherSolver's targets/kodst1920/fit.py
(all 10! orders), runs the ten shuffled-group controls (seed 1920) and 2,000 random orders per stretch (seed 640)."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
# digit orders (cipher figure 0-9 -> code figure), one per stretch; a stretch ends at the repeated-figure group SIG
SEG={'9363':['7548023961'],'9380':['6054273918','0689413752'],'9382':['1705983246','1608742395','0365912748'],
     '9381':['5928417063','4829375061'],'9365':['7802391564']}
SIG={'9380':['6666'],'9382':['8888','2222'],'9381':['8888']}
KW={'9380':[65,66,67],'9381':[46,47,48],'9382':[57,58,59,129,130,131]}   # positions (1-based, after the indicator) of the spelled key words
HOLE={'201?':'2010'}   # 9365 group 326? -> 201x: of 2010-2019 only 2010 (i) fits
P={}
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l.startswith('@'):
        k,*g=l[1:].split(); P[k]=g
def stretches(d):
    out=[[]]; sig=list(SIG.get(d,[]))
    for i,x in enumerate(P[d][1:]):
        if sig and x==sig[0]: sig.pop(0); out.append([]); continue
        out[-1].append((i+1,x))
    return out
def units(d):
    us=[]
    for s,st in enumerate(stretches(d)):
        t=SEG[d][s]
        for pos,g in st: us.append((pos,g,''.join('?' if c=='?' else t[int(c)] for c in g)))
    return us
TIERS=['key A/B','+companion & key C','+new A/B','+new S']
def level(u):
    """0 key A/B; 1 companion reading (O) or key grade C that fits (K); 2 new here A/B; 3 new here S; 9 unread (C = conjecture, unread)"""
    v=V.get(u); r=K.get(HOLE.get(u,u),{})
    if v and v['tier'] in 'AB': return 2,'{'+v['value']+'}'
    if v and v['tier']=='S': return 3,'{'+v['value']+'}'
    if r.get('value') and r['grade'] in 'AB': return 0,r['value']
    if v and v['tier'] in 'OK': return 1,('(' if v['tier']=='K' else '')+v['value']+(')' if v['tier']=='K' else '')
    if v and v['tier']=='C': return 9,'['+v['value']+'?]'
    return 9,'[..]'
print('Kod St I key:',R+'/targets/kodst1920/key.tsv','  units with a value:',sum(1 for r in K.values() if r['value']))
print('\nno.    units   '+'   '.join(f'{t:>18}' for t in TIERS)+'   unread')
tot=[0]*4; N=0
for d in ['9363','9380','9382','9381','9365']:
    us=[x for x in units(d) if x[0] not in KW.get(d,[])]; n=len(us); c=[0]*4; text=[]; unread=[]
    for pos,g,u in us:
        L,w=level(u); text.append(w)
        for i in range(4):
            if L<=i: c[i]+=1
        if L==9: unread.append(u)
    N+=n; tot=[tot[i]+c[i] for i in range(4)]
    print(f"{d}  {n:5}   "+'   '.join(f'{c[i]:8} ({c[i]/n:6.1%})  ' for i in range(4))+'  '+' '.join(unread))
    print('       '+' '.join(text)+'\n')
print(f"all five: {N} units; "+'; '.join(f'{TIERS[i]} {tot[i]} ({tot[i]/N:.1%})' for i in range(4)))
newv=[r for r in V.values() if r['tier'] in 'ABS']
print('new values in values.tsv:',len(newv),' A',sum(r['tier']=='A' for r in newv),' B',sum(r['tier']=='B' for r in newv),' S',sum(r['tier']=='S' for r in newv),
      '| companion/agp1p7 (O):',sum(r['tier']=='O' for r in V.values()),'| key C accepted (K):',sum(r['tier']=='K' for r in V.values()),'| conjectures (C, not counted):',sum(r['tier']=='C' for r in V.values()))
if len(sys.argv)>2 and sys.argv[2]=='fit':
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,cnt=fit.frame_logp()
    AB={u for u,r in K.items() if r['value'] and r['grade'] in 'AB'}
    print('\nstretch   groups  order       score  margin  best-null  above   AB-hits  random-order AB-hits (max of 2000)')
    for d in ['9363','9380','9382','9381','9365']:
        for s,st in enumerate(stretches(d)):
            gs=[g for pos,g in st if g.isdigit() and pos not in KW.get(d,[])]
            tau,sc,m=fit.search(gs,lp); rr=random.Random(1920)
            nul=max(float(fit.totals([''.join(rr.sample(g,4)) for g in gs],lp).max()) for _ in range(10))
            hits=lambda t: sum(''.join(t[int(c)] for c in g) in AB for g in gs)
            r2=random.Random(640); rnd=[]
            for _ in range(2000):
                t=list('0123456789'); r2.shuffle(t); rnd.append(hits(t))
            want=SEG[d][s]; ok='PASS' if len(gs)>=8 and m>=12 and sc-nul>=15 else 'below rule'
            print(f"{d}.{s+1}  {len(gs):6}  {tau}  {sc:6.1f}  {m:6.1f}  {nul:8.1f}  {sc-nul:6.1f}  {hits(want):5}    {max(rnd):4}   {ok}{'' if tau==want else '  (fit gives another order; used: '+want+')'}",flush=True)
