"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]   (transcriptions.txt and values.tsv beside it; fit takes a few minutes)"""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE)
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
TAU={'9372':['5243179680','2019546378'],'9373':['9214807536'],'9374':['2856930147'],'9375':['8279503146','6714852903'],'9362':['7540381269','2416370859']}
T={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='#': continue
    if l[0]=='@': k=l[1:5];T[k]=[[]];continue
    for g in l.split():
        if g=='//': T[k].append([])
        else: T[k][-1].append(g)
AB={u for u,x in K.items() if x['value'] and x['grade'] in 'AB'}
tot=[0]*6
print('no. units keyA/B keyC new(P/X) new(S) unread | read% | without S | key A/B alone')
for k in TAU:
    n=dict(ab=0,c=0,p=0,s=0,u=0); out=[]; prev=True
    for j,(t,p) in enumerate(zip(TAU[k],T[k])):
        if j: out.append('{'+p[0]+'}')
        for x in p[1:]:
            u=''.join(t[int(d)] for d in x); r=K.get(u,{}); val=r.get('value') or ''
            if u in V: c,w=('s' if V[u]['tier']=='S' else 'p'),'{'+V[u]['value']+'}'  # values.tsv first: two key values are corrected there
            elif u in AB: c,w='ab',val
            elif val: c,w='c',val+'?'
            else: c,w='u','<'+u+'>'
            if w.strip('{')[0]=='^' and not prev: c='u'      # a length sign on an unread entry is not read
            n[c]+=1; prev=c!='u'; out.append(w)
    N=sum(n.values()); row=[N,n['ab'],n['c'],n['p'],n['s'],n['u']]; tot=[a+b for a,b in zip(tot,row)]
    print(k,*row,'| %.1f | %.1f | %.1f'%(100*(N-n['u'])/N,100*(N-n['u']-n['s'])/N,100*n['ab']/N)); print('  ',' '.join(out))
print('all',*tot,'| %.1f | %.1f | %.1f'%(100*(tot[0]-tot[5])/tot[0],100*(tot[0]-tot[5]-tot[4])/tot[0],100*tot[1]/tot[0]))
if len(sys.argv)>2:
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
    for k in TAU:
        for j,(t,p) in enumerate(zip(TAU[k],T[k])):
            g=p[1:]; tau,sc,m=fit.search(g,lp); r=random.Random(1920)
            z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
            print(k,'part',j+1,'groups',len(g),'order',tau,'same' if tau==t else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
print('control: 2000 random digit orders, hits on key grade A/B units; last column: the other part\'s order')
r=random.Random(1920)
for k in TAU:
    for j,(t,p) in enumerate(zip(TAU[k],T[k])):
        g=p[1:]; f=lambda q:sum(''.join(q[int(d)] for d in x) in AB for x in g); h=[]
        for _ in range(2000): q=list('0123456789'); r.shuffle(q); h.append(f(q))
        print(k,'part',j+1,'groups',len(g),'real',f(t),'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=f(t) for x in h),'other order:',f(TAU[k][1-j]) if len(TAU[k])>1 else '-')
