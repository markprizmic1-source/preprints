"""Recounts every number in the paper. Run: KODST=path/to/cyphersolver/targets/kodst1920 python3 check.py"""
import os,sys,csv,random
KD=os.environ.get('KODST','cyphersolver/targets/kodst1920'); H=os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode=True; sys.path.insert(0,KD); import fit
rd=lambda p:list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in rd(KD+'/key.tsv') if r['unit']}; V={r['unit']:r for r in rd(H+'/values.tsv')}
T={}
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    if l[0]=='@': k=' '.join(l[1:].split()[:2]); T[k]=[]
    else: T[k]+=l.replace('|','').split()
p6=T['9377 p6'][1:]
TX={'9358 Spa':T['9358 p3'][1:],'9358 Paris':T['9358 p4'][1:],'9377':T['9377 p5'][1:],'9359':T['9359 p10'][1:],'9378':T['9378 p13'][1:],'9379':T['9379 p13'][1:],'9360':T['9360 p15'][1:]}
SEG={'9377 p6 1-49':p6[:49],'9377 p6 53-127':p6[52:127],'9377 p6 add-on':p6[131:]}
lp,c=fit.frame_logp()
def tier(u):
    r=K.get(u) or {}; v=V.get(u)
    if v and v['tier'] in 'NS': return v['tier']
    if v and v['tier']=='X': return 'X'
    if r.get('value') and r['grade'] in 'AB': return 'P'
    if v: return 'C'
    if r.get('value'): return 'K'
    return 'U'
def val(u):
    v=V.get(u); r=K.get(u) or {}
    return (v['value'] if v else r.get('value') or f'<{u}>')+('?' if tier(u)=='C' else '')
hit=lambda tau,gs:sum(tier2(''.join(tau[int(x)] for x in g)) for g in gs)
AB={u for u,r in K.items() if r.get('value') and r['grade'] in 'AB'}
tier2=lambda u:u in AB
O={}
print('FITS (own search over 10! digit orders; rule: margin >= 12, >= 15 above null) and 2000 random orders')
for k,gs in list(TX.items())+list(SEG.items()):
    tau,sc,m=fit.search(gs,lp); O[k]=tau; r=random.Random(1920)
    mx=max(float(fit.totals([''.join(r.sample(g,4)) for g in gs],lp).max()) for _ in range(10))
    real=hit(tau,gs); rr=[]
    for _ in range(2000):
        d=list('0123456789'); r.shuffle(d); rr.append(hit(''.join(d),gs))
    print(f"{k:16s} n={len(gs):3d} order={tau} margin={m:.1f} above_null={sc-mx:.1f} keyAB={real} random_max={max(rr)} (>=real {sum(x>=real for x in rr)}/2000){'' if m>=12 and sc-mx>=15 else '  FAILS THE RULE'}",flush=True)
D={k:[''.join(O[k][int(x)] for x in g) for g in gs] for k,gs in {**TX,**SEG}.items()}
fl=lambda tau,gs:[val(''.join(tau[int(x)] for x in g)) for g in gs]
print('filler 1 (groups 50-51, first order), then indicator 2222:',fl(O['9377 p6 1-49'],p6[49:51]))
print('filler 2 (groups 128-130, second order), then indicator 6666:',fl(O['9377 p6 53-127'],p6[127:130]))
W={}
for r in rd(H+'/words.tsv'): W.setdefault(r['text'],[]).append(r)
tot=dict.fromkeys('PKXNSCU',0); TW=RW=0
print('COUNTS  P key A/B, K key C that fits, X others/earlier papers, N new with outside support, S new from these texts only, C conjecture, U open')
for k,us in list(D.items()):
    if k.startswith('9377 p6 1') or k.startswith('9377 p6 5'): continue
    n=len(us); q=dict.fromkeys('PKXNSCU',0)
    for u in us: q[tier(u)]+=1
    read=n-q['C']-q['U']; line=f"{k:16s} units {n}: {q} read {read} ({100*read/n:.1f}%), key A/B alone {100*q['P']/n:.1f}%, without S {100*(read-q['S'])/n:.1f}%"
    if k in W:
        w=rw=0
        for r in W[k]:
            a,b=(r['pos'].split('-')*2)[:2]; m=len(r['word'].split('_')); w+=m
            if not {tier(us[i-1]) for i in range(int(a),int(b)+1)}&{'C','U'}: rw+=m
        line+=f"; words {rw}/{w} ({100*rw/w:.1f}%)"
        for x in q: tot[x]+=q[x]
        TW+=w; RW+=rw
    print(line)
n=sum(tot.values()); rd_=n-tot['C']-tot['U']
print(f"ALL seven texts: units {n} read {rd_} ({100*rd_/n:.1f}%), key A/B alone {tot['P']} ({100*tot['P']/n:.1f}%), new {tot['N']+tot['S']} ({100*(tot['N']+tot['S'])/n:.1f}%), without S {100*(rd_-tot['S'])/n:.1f}%; words {RW}/{TW} ({100*RW/TW:.1f}%); {tot}")
print('READINGS, unit by unit')
for k,us in D.items(): print(f'[{k}]',' | '.join(val(u) for u in us))
