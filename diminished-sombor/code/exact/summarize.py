import re,math,glob
exec(open('annotate.py').read().split('rows=[]')[0])
recs={}
for fn in ['out_small.txt','out_even.txt','out_odd.txt','out_open1.txt','out_open2.txt','out_dense.txt','out_dense2.txt']:
    try: lines=open(fn).read().split('\n')
    except FileNotFoundError: continue
    for i,L in enumerate(lines):
        mm=re.match(r'n=(\d+) m=(\d+) r=(\d+) s=(\d+) min_eps=([\d.]+)',L)
        if not mm: continue
        n,m,r,s=map(int,mm.groups()[:4]); e=float(mm.group(5))
        st=lines[i+1].strip() if i+1<len(lines) else ''
        recs[(n,m)]=(r,s,e,st)
out=open('exact_minima_n12_18.txt','w')
out.write('# Exact DSO_min(m,n)-m/sqrt2 for 12<=n<=18 (threshold-filtered degree sequences + SAT); eps/b with b=g(r,r+1)\n# n m r s eps eps/b M2 status minimizer(one representative)\n')
cnt={'covered':0,'dense':0,'open':0,'openM2':0,'mismatch':0}
for (n,m),(r,s,e,st) in sorted(recs.items()):
    b=g(r,r+1); M=M2(n,r,s); p=predict(n,r,s)
    if 2*r>=n-1:
        status='dense '+('=M2' if abs(e-M*b)<1e-9 else 'DIFF'); cnt['dense']+=1
        if abs(e-M*b)>=1e-9: cnt['mismatch']+=1
    elif p:
        ok=abs(p[1]-e)<1e-9; status=('OK ' if ok else 'MISMATCH ')+p[0]; cnt['covered']+=1
        if not ok: cnt['mismatch']+=1
    else:
        status='open'+(' =M2' if M>0 and abs(M*b-e)<1e-9 else ''); cnt['open']+=1
        if 'M2' in status: cnt['openM2']+=1
    out.write(f"{n} {m} {r} {s} {e:.9f} {e/b:.4f} {M} {status.replace(' ','_')} {st}\n")
print(cnt, len(recs))
