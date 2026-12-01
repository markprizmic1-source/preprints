import sys, networkx as nx
n=int(sys.argv[1]); fn=sys.argv[2]
vals=set()
for l in open(fn):
    if l.startswith('v'):
        for t in l.split()[1:]:
            t=int(t)
            if t>0: vals.add(t)
idx={}; k=0; G=nx.Graph(); G.add_nodes_from(range(n))
for u in range(n):
    for v in range(u+1,n):
        k+=1
        if k in vals: G.add_edge(u,v)
deg=set(dict(G.degree()).values())
def e33(v):
    d=nx.single_source_shortest_path_length(G,v); return sum(1 for a,b in G.edges() if d[a]==3 and d[b]==3)
print('n',n,'degrees',deg,'girth',nx.girth(G),'diam',nx.diameter(G),'W',nx.wiener_index(G),'max e33',max(e33(v) for v in G),'root e33',e33(0))
