import sys,os; sys.path.insert(0,'tools')
import keys,random,math,json
# run from the folder that holds fr_vocab.txt, ns.pkl (4-letter counts used by tools/keys.py) and tools/
V=set(w for w in open('fr_vocab.txt').read().split())
A='abcdefghijklmnopqrstuvwxyz'
def run(g,seeds=12,iters=20000,fix={}):
    W=g.split(); letters=sorted(set(''.join(W)))
    def sc(m):
        d=[''.join(m[c] for c in w) for w in W]
        return keys.qs(''.join(d))*len(''.join(d))/40 + sum(len(x)**1.5 for x in d if x in V and len(x)>=2)
    best=None
    for s in range(seeds):
        r=random.Random(s); k=list(A); r.shuffle(k); m=dict(zip(A,k)); m.update(fix)
        c=sc(m)
        for n in range(iters):
            a,b=r.sample(A,2)
            if a in fix or b in fix: continue
            m[a],m[b]=m[b],m[a]; d=sc(m); T=2*(1-n/iters)+.01
            if d>=c or r.random()<math.exp((d-c)/T): c=d
            else: m[a],m[b]=m[b],m[a]
        if not best or c>best[0]: best=(c,dict(m))
    m=best[1]; return best[0],{c:m[c] for c in letters},' '.join(''.join(m[c] for c in w) for w in W)
if __name__=='__main__':
    g=sys.argv[1]; s,k,t=run(g); print(round(s,1)); print(k); print(t)
