import random, networkx as nx
random.seed(5)
for trial in range(300):
    n=random.randint(8,30); q=random.randint(1,(n-1)//2)
    k=random.randint(max(1,(q*n-n+1)//2),(q*n-1)//2)
    H=nx.gnm_random_graph(n,k,seed=random.randint(0,10**9))
    h=dict(H.degree()); S=sum(h.values()); s=q*n-S
    if not (1<=s<=n-1): continue
    Q=sum((h[u]-h[v])**2 for u in range(n) for v in range(u+1,n) if not H.has_edge(u,v))
    # branch1 identity
    z={v:h[v]-q for v in h}
    B1=s*(n+1-q-s); B2=(n-s)*(s-q)
    P=[v for v in h if z[v]>0]; A=[v for v in h if z[v]<0]
    rhs1=(n-q+1)*sum(z[v] for v in P)+sum((n-q-z[v])*z[v]**2 for v in P)+sum((-z[v])*(-z[v]-1)*(n-q-z[v]+1) for v in A)+2*sum(z[u]*z[v] for u,v in H.edges())
    y={v:h[v]-q+1 for v in h}
    Pp=[v for v in h if y[v]>0]; N=[v for v in h if y[v]<0]
    rhs2=(n-q)*sum(-y[v] for v in N)+sum(y[v]*(y[v]-1)*(n-q-y[v]) for v in Pp)+sum((n-h[v])*y[v]**2 for v in N)+2*sum(y[u]*y[v] for u,v in H.edges())
    assert Q-B1==rhs1, (Q,B1,rhs1); assert Q-B2==rhs2,(Q,B2,rhs2)
print('identities ok')
