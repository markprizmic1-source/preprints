import itertools, sys, pickle
def sigmas(C,n):
    t=n//2; idx={x:i for i,x in enumerate(C)}; out=[]
    for S in itertools.combinations(range(n),t):
        mS=sum(3<<(2*i) for i in S); by={}
        for x in C: by.setdefault(x&mS,[]).append(x)
        p=[0]*len(C)
        for x in C:
            y=[u for u in by[x&mS] if u!=x][0]; p[idx[x]]=idx[y]
        out.append(tuple(p))
    return out
def closure(gens,cap=10**6):
    idp=tuple(range(len(gens[0]))); G={idp}; frontier=[idp]
    while frontier:
        nf=[]
        for g in frontier:
            for h in gens:
                k=tuple(g[i] for i in h)
                if k not in G:
                    G.add(k); nf.append(k)
                    if len(G)>cap: return None
        frontier=nf
    return G
def analyze(C,n):
    sg=sigmas(C,n)
    ab=all(tuple(a[i] for i in b)==tuple(b[i] for i in a) for a in sg for b in sg)
    G=closure(sg)
    return ab, (len(G) if G else '>cap')
if __name__=='__main__':
    n=int(sys.argv[1]); sols=pickle.load(open(f'rectoa{n}.pkl','rb'))
    for C in sols: print(len(C), analyze(C,n))
