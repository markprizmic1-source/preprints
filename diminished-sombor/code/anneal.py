import math, random, networkx as nx
from theory import g
def LB(r): return 2*g(r,r+1) if r%2==0 else g(r,r+1)+g(r+1,r+2)
def cost(G):
    return sum(math.sqrt(G.degree(u)**2+G.degree(v)**2)/(G.degree(u)+G.degree(v)) for u,v in G.edges())-G.number_of_edges()/math.sqrt(2)
random.seed(1); viol=0; trials=0; tight=0
for trial in range(400):
    n=random.randint(10,24); r=random.randint(3,min(n-2,9)); s=random.randint(1,n-1)
    if (r*n+s)%2: s+= -1 if s>1 else 1
    if s<=0 or s>=n: continue
    m=(r*n+s)//2
    G=nx.gnm_random_graph(n,m,seed=random.randint(0,10**9))
    if not nx.is_connected(G): continue
    trials+=1; cur=cost(G); T=0.01
    for it in range(4000):
        u,v=random.choice(list(G.edges())); a,b=random.sample(range(n),2)
        if G.has_edge(a,b): continue
        G.remove_edge(u,v); G.add_edge(a,b)
        if not nx.is_connected(G): G.remove_edge(a,b); G.add_edge(u,v); continue
        c=cost(G)
        if c<=cur or random.random()<math.exp((cur-c)/T): cur=c
        else: G.remove_edge(a,b); G.add_edge(u,v)
        T*=0.999
    if cur < LB(r)-1e-12: viol+=1; print('VIOLATION',n,m,r,s,cur,LB(r))
    if abs(cur-LB(r))<1e-9: tight+=1
print('trials',trials,'violations',viol,'reached LB',tight)
