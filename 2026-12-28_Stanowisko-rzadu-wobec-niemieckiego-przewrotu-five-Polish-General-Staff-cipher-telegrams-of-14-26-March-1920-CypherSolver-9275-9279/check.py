"""Recounts every number in the paper. Usage: KODST=/path/to/cyphersolver/targets/kodst1920 python3 check.py
Fits each stretch over all 10! digit orders with the target's own fit.py, decodes with key.tsv + values.tsv, prints counts and units."""
import os,sys,csv,random,collections
H=os.path.dirname(os.path.abspath(__file__)); T=os.environ['KODST']; sys.path.insert(0,T); sys.dont_write_bytecode=True
import numpy as np, fit
def tsv(p): return list(csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE))
K={r['unit']:r for r in tsv(T+'/key.tsv') if r['unit']}; V={r['unit']:r for r in tsv(H+'/values.tsv')}
# first message group of each stretch (1 = first group after the indicator) and its digit order
SEG={'9275':[(1,'9547610382')],'9276R':[(1,'0389254716'),(73,'0316754928')],'9276C':[(1,'2069735148'),(72,'5928417063'),(132,'6714852903')],
'9277':[(1,'4167308295')],'9278':[(1,'6097834521'),(135,'0235687419')],'9279':[(1,'7540381269'),(48,'5471632890')]}
# groups that are not message text: key word + repeated-digit marker
KW={'9276R':range(70,74),'9276C':list(range(70,73))+list(range(128,133)),'9278':range(132,136),'9279':range(46,49)}
# key.tsv grade C values rejected here because the unit's sense is open in these texts
REJ=set()
D={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='@': k=l.split()[0][1:];D[k]=[]
    elif l[0]!='#': D[k]+=l.split()
lp,_=fit.frame_logp(); AB=np.zeros(10000,bool)
for u,r in K.items():
    if r['value'] and r['grade'] in('A','B'): AB[int(u)]=1
tot=collections.Counter()
for k,g in D.items():
    b=g[1:];U=[];st=[s for s,_ in SEG[k]]+[len(b)+1]
    for i,(s,t) in enumerate(SEG[k]):
        seg=b[s-1:st[i+1]-1]; use=[x for x in seg if len(set(x))>1]
        tau,sc,m=fit.search(use,lp); r=random.Random(1920); nn=max(float(fit.totals([''.join(r.sample(x,4)) for x in use],lp).max()) for _ in range(10))
        r=random.Random(652); real=sum(AB[int(''.join(t[int(c)] for c in x))] for x in use); h=[]
        for _ in range(2000):
            q=[str(j) for j in range(10)];r.shuffle(q);h.append(sum(AB[int(''.join(q[int(c)] for c in x))] for x in use))
        print(f"{k} stretch {i+1}: groups {len(use)} order {tau} {'as used' if tau==t else 'NOT AS USED '+t} margin {m:.1f} above null {sc-nn:.1f} {'PASS' if m>=12 and sc-nn>=15 else 'FAIL'}; key A/B hits {real}, 2000 random orders max {max(h)}, reaching it {sum(x>=real for x in h)}",flush=True)
        U+=[''.join(t[int(c)] for c in x) for x in seg]
    c=collections.Counter();un=[];tx=[]
    for j,x in enumerate(U,1):
        r=K.get(x) or {}
        if j in KW.get(k,[]): c['kw']+=1; tx.append('{'+(r.get('value') or x)+'}'); continue
        v=V.get(x)
        if v and v['tier'] in('P','S','X','E'): q=v['tier'];tx.append(v['value'])
        elif v: q='open';tx.append('['+v['value']+'?]')
        elif r.get('value') and r['grade'] in('A','B'): q='key';tx.append(r['value'])
        elif r.get('value'): q='C';tx.append(r['value'])
        else: q='open';tx.append('<'+x+'>')
        c[q]+=1
        if q=='open': un.append(x)
    n=sum(c.values())-c['kw'];rd=n-c['open'];tot.update(c)
    print(f"{k}: units {n}; key A/B {c['key']} ({100*c['key']/n:.1f}%); + key C {c['C']}, earlier papers {c['E']}, agp1p7 {c['X']}, P {c['P']}, S {c['S']}; read {rd} ({100*rd/n:.1f}%); without S {100*(rd-c['S'])/n:.1f}%; unread {c['open']}: {' '.join(un)}\n  {' '.join(tx)}\n")
c=tot;n=sum(c.values())-c['kw'];print(f"All, both versions of 9276 counted: {n} units, key {c['key']} ({100*c['key']/n:.1f}%), read {n-c['open']} ({100*(n-c['open'])/n:.1f}%)")
