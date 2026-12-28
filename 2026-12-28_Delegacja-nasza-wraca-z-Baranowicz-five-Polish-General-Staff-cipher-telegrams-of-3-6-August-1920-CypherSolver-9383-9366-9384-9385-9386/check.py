"""Recount for: five Polish General Staff cipher telegrams of 3-6 August 1920 (Kod St I), CAW-WBH I.301.8.640/5, pp. 89-106.
usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]     (transcriptions.txt and values.tsv beside this file)
Without 'fit': decodes every page with the digit orders below, prints the text and recounts every share in the paper.
With 'fit': also re-derives each digit order with CypherSolver's targets/kodst1920/fit.py (all 10! orders, ~20 s a stretch)
and the shuffled-group controls, and runs 2,000 random orders per stretch as a control on the key hits."""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={}
for r in tsv(H+'/values.tsv'): V.setdefault(r['unit'],r)
# digit orders (cipher digit 0-9 -> frame digit), before and after the key-change block [K ...]
TAU={'89':('0689413752','1650938724'),'90':('1590367842','8054172936'),'94':('7802391564',None),'95':('1359674280','8039271654'),
     '97':('3492817056','0178495326'),'102':('3641807259',None),'103':('3641807259',None),'105':('3641807259',None),'106':('3641807259',None)}
FIX={('89','7560'):'bar (p. 90 has 5004)',('90','0748'):'na (p. 89 has 6406)'}   # typing slips read from the other copy
HOLE={'?746':'9746','?970':'0970','?936':'9936'}   # punch holes on p. 94: the only first digit of ten that gives a fitting value
TEL=[('9383','89','90'),('9366','94',None),('9384','95','97'),('9385','102',None),('9386','106',None)]
P={}
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l.startswith('@'):
        k,rest=l[1:].split(' ',1); a,_,b=rest.partition('[K '); blk,_,c=b.partition(']')
        P[k]=(a.split(),blk.split(),c.split())
def units(k):
    a,blk,c=P[k]; t1,t2=TAU[k]; out=[]
    for i,(grp,t) in enumerate([(g,t1) for g in a[1:]]+[(g,t2) for g in c]):
        g2=HOLE.get(grp,grp); out.append((grp,''.join(t[int(d)] for d in g2)))
    return out
def level(k,grp,u):
    """0 key A/B, 1 companion readings (O), 2 this paper (A/B/S), 3 key grade C that fits or punch-hole group, 9 unread"""
    if (k,grp) in FIX: return 0,FIX[(k,grp)].split()[0]
    if grp in HOLE: return 3,'('+(V.get(u,{}).get('value') or K[u]['value'])+')'
    r=K.get(u,{}); v=V.get(u)
    if v and v['tier'] in 'ABS': return 2,'{'+v['value']+'}'
    if r.get('value') and r['grade'] in 'AB': return 0,r['value']
    if v and v['tier']=='O': return 1,'{'+v['value']+'}'
    if v and v['tier']=='C': return 3,'('+v['value']+')'
    return 9,'[..]'
print('Kod St I key:',R+'/targets/kodst1920/key.tsv',' units with a value:',sum(1 for r in K.values() if r['value']))
tot=[0]*5; N=0
print('\nno.   page units   key A/B  +companion  +this paper  +key C/holes   unread')
for no,k,k2 in TEL+[(n+'b',k2,None) for n,_,k2 in TEL if k2]:
    us=units(k); n=len(us); c=[0]*4; text=[]; unread=[]
    for grp,u in us:
        L,w=level(k,grp,u); text.append(w)
        for i in range(4):
            if L<=i: c[i]+=1
        if L==9: unread.append(u)
    if not no.endswith('b'):
        N+=n; tot=[tot[i]+c[i] for i in range(4)]+[0]
    print(f"{no:6}{k:>4} {n:5}   "+'  '.join(f'{c[i]:3} {c[i]/n:6.1%}' for i in range(4))+'   '+' '.join(unread))
    print('       '+' '.join(text))
print(f"\nall five (office copies): {N} units; key A/B {tot[0]} ({tot[0]/N:.1%}); +companion {tot[1]} ({tot[1]/N:.1%}); +this paper {tot[2]} ({tot[2]/N:.1%}); +key C/holes {tot[3]} ({tot[3]/N:.1%})")
newv=[r for r in tsv(H+'/values.tsv') if r['tier'] in 'ABS']
print('new values in values.tsv:',len(newv),' A',sum(r['tier']=='A' for r in newv),' B',sum(r['tier']=='B' for r in newv),' S',sum(r['tier']=='S' for r in newv))
if len(sys.argv)>2 and sys.argv[2]=='fit':
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,cnt=fit.frame_logp()
    AB={u for u,r in K.items() if r['value'] and r['grade'] in 'AB'}
    print('\nstretch       groups  order       score  margin  best-null  above   AB-hits  random-order AB-hits (max of 2000)')
    for k in ['89','90','94','95','97','102','106']:
        a,blk,c=P[k]
        for name,gs,want in ((k+'.1',a[1:],TAU[k][0]),(k+'.2',c,TAU[k][1])):
            gs=[g for g in gs if g.isdigit()]
            if not gs: continue
            tau,sc,m=fit.search(gs,lp); rr=random.Random(1920)
            nul=max(float(fit.totals([''.join(rr.sample(g,4)) for g in gs],lp).max()) for _ in range(10))
            hits=lambda t: sum(''.join(t[int(d)] for d in g) in AB for g in gs)
            r2=random.Random(640); rnd=[]
            for _ in range(2000):
                t=list('0123456789'); r2.shuffle(t); rnd.append(hits(t))
            ok='PASS' if len(gs)>=8 and m>=12 and sc-nul>=15 else 'below rule'
            print(f"{name:12}{len(gs):6}  {tau}  {sc:6.1f}  {m:6.1f}  {nul:8.1f}  {sc-nul:6.1f}  {hits(tau):5}    {max(rnd):4}   {ok}{'' if tau==want else '  (differs from the order used: '+want+')'}",flush=True)
