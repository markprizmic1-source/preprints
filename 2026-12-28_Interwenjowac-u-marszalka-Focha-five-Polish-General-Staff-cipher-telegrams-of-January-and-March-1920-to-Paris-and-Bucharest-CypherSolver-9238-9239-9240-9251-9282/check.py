"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]   (transcriptions.txt and values.tsv beside it; fit takes about 3 minutes)"""
import csv,sys,os,random
H=os.path.dirname(os.path.abspath(__file__)); R=sys.argv[1]
def tsv(p): return csv.DictReader([l for l in open(p,encoding='utf-8') if not l.startswith('#')],delimiter='\t',quoting=csv.QUOTE_NONE)
K={r['unit']:r for r in tsv(R+'/targets/kodst1920/key.tsv') if r['unit']}
V={r['unit']:r for r in tsv(H+'/values.tsv')}
TAU={'9238':[(0,'2069735148')],'9239':[(0,'7513092846')],'9251':[(0,'8302769154')],'9240':[(0,'1650938724')],'9282':[(0,'8632715904'),(64,'0869345712')]}
SKIP={('9282',65),('9282',66)}      # key-switch marker and second indicator
SLIP={('9238',64)}                  # 5815 'kont' written for 5813 'mógł' (cipher 6976 for 6975): not counted as read
T={};k=None
for l in open(H+'/transcriptions.txt',encoding='utf-8'):
    if l[0]=='#': continue
    if l[0]=='@': k=l[1:5];T[k]=[]
    else: T[k]+=l.split()
tot=[0]*6
print('no. units keyA/B keyC new(P/X) new(S) unread read%')
for k in TAU:
    n=dict(ab=0,c=0,p=0,s=0,u=0); out=[]; prev=True
    for i,x in enumerate(T[k][1:],1):
        t=[t for a,t in TAU[k] if i-1>=a][-1]; u=''.join(t[int(d)] for d in x)
        if (k,i) in SKIP: out.append('{'+x+'}'); continue
        r=K.get(u,{}); val=r.get('value') or ''
        if (k,i) in SLIP: c,w='u','[mógł!]'
        elif u in V and V[u]['tier']=='C': c,w='u','['+V[u]['value']+'?]'   # conjecture, not counted (version 2)
        elif u in V: c,w=('s' if V[u]['tier']=='S' else 'p'),'{'+V[u]['value']+'}'
        elif val and r['grade'] in 'AB': c,w='ab',val
        elif val: c,w='c',val+'?'
        else: c,w='u','<'+u+'>'
        if w[0]=='^' and not prev: c='u'          # a length sign on an unread entry is not read
        n[c]+=1; prev=c!='u'; out.append(w)
    N=sum(n.values()); row=[N,n['ab'],n['c'],n['p'],n['s'],n['u']]; tot=[a+b for a,b in zip(tot,row)]
    print(k,*row,'%.1f%% (key A/B alone %.1f%%)'%(100*(N-n['u'])/N,100*n['ab']/N)); print('  ',' '.join(out))
print('all',*tot,'%.1f%% (key A/B alone %.1f%%)'%(100*(tot[0]-tot[5])/tot[0],100*tot[1]/tot[0]))
if len(sys.argv)>2:
    sys.path.insert(0,R+'/targets/kodst1920'); sys.dont_write_bytecode=True
    import fit; lp,_=fit.frame_logp()
    for k in TAU:
        s=[a for a,_ in TAU[k]]+[len(T[k])-1]
        for j,(a,t) in enumerate(TAU[k]):
            g=T[k][1:][a+(2 if a else 0):s[j+1]]; tau,sc,m=fit.search(g,lp); r=random.Random(1920)
            z=max(float(fit.totals([''.join(r.sample(x,4)) for x in g],lp).max()) for _ in range(10))
            print(k,'part',j+1,'groups',len(g),'tau',tau,'same' if tau==t else 'DIFFERENT','margin %.1f above null %.1f'%(m,sc-z),'PASS' if len(g)>=8 and m>=12 and sc-z>=15 else 'FAIL',flush=True)
print('control: 2000 random digit orders, hits on key grade A/B units')
AB={u for u,x in K.items() if x['value'] and x['grade'] in 'AB'}; r=random.Random(1920)
for k in TAU:
    s=[a for a,_ in TAU[k]]+[len(T[k])-1]
    for j,(a,t) in enumerate(TAU[k]):
        g=T[k][1:][a+(2 if a else 0):s[j+1]]; f=lambda p:sum(''.join(p[int(d)] for d in x) in AB for x in g); h=[]
        for _ in range(2000): p=list('0123456789'); r.shuffle(p); h.append(f(p))
        print(k,'part',j+1,'groups',len(g),'real',f(t),'random max',max(h),'mean %.1f'%(sum(h)/2000),'>= real:',sum(x>=f(t) for x in h))
