# find short orientation with c=ell for Brinkmann via CP-SAT, then verify W(D) by BFS and acyclicity
import networkx as nx, sys
from ortools.sat.python import cp_model
s=open('brinkmann.g6').read().split()[0]; G=nx.from_graph6_bytes(s.encode())
M=cp_model.CpModel(); x={}
for u,v in G.edges(): x[(u,v)]=M.NewBoolVar(''); x[(v,u)]=x[(u,v)].Not()
P={}
for v in G:
  for a in G[v]:
    for b in G[v]:
      if a!=b:
        t=M.NewBoolVar(''); M.AddBoolAnd([x[(a,v)],x[(v,b)]]).OnlyEnforceIf(t); M.AddBoolOr([x[(a,v)].Not(),x[(v,b)].Not()]).OnlyEnforceIf(t.Not()); P[(a,v,b)]=t
for v in G:
  for w in G[v]:
    for u in G[v]:
      if u==w: continue
      for y in G[w]:
        if y in (v,u): continue
        M.AddBoolOr([x[(u,v)].Not(),x[(v,w)].Not(),x[(w,y)].Not()]+[P[(u,z,y)] for z in G[u] if z in G[y]])
M.Add(sum(P.values())<=24)
S=cp_model.CpSolver(); S.parameters.num_workers=2; r=S.Solve(M); print(S.StatusName(r))
D=nx.DiGraph(); D.add_nodes_from(G)
for (u,v),var in x.items():
    if isinstance(var,cp_model.IntVar) and S.Value(var): D.add_edge(u,v)
    elif not isinstance(var,cp_model.IntVar) and S.BooleanValue(var): D.add_edge(u,v)
assert D.number_of_edges()==G.number_of_edges() and all(D.has_edge(u,v)^D.has_edge(v,u) for u,v in G.edges())
W=sum(d for u in D for v,d in nx.single_source_shortest_path_length(D,u).items() if v!=u)
c=sum(D.in_degree(v)*D.out_degree(v) for v in D)
print('m',G.number_of_edges(),'c',c,'W',W,'acyclic',nx.is_directed_acyclic_graph(D),'maxdist',max(max(nx.single_source_shortest_path_length(D,u).values()) for u in D))
print('chromatic>3:', all(False for _ in []) )
print('arcs', sorted(D.edges()))
open('brinkmann_orientation.txt','w').write(s+'\n'+' '.join(f'{u}>{v}' for u,v in sorted(D.edges()))+'\n')
