# min c(D) over orientations D of a girth>=5 graph with no reachable pair at distance >=3
# (then W(D)=m+2c(D)). Usage: python3 shortcp.py < g6lines ; prints g6 m minc_short
import sys, networkx as nx, itertools
from ortools.sat.python import cp_model
for line in sys.stdin:
    s=line.split()[0]; G=nx.from_graph6_bytes(s.encode()); m=G.number_of_edges()
    M=cp_model.CpModel(); x={}
    for u,v in G.edges(): x[(u,v)]=M.NewBoolVar(''); x[(v,u)]=x[(u,v)].Not()
    # c = sum_v sum_{a,b in N(v), a!=b} [a->v][v->b] ; use product vars
    terms=[]
    P={}
    for v in G:
        for a in G[v]:
            for b in G[v]:
                if a==b: continue
                t=M.NewBoolVar(''); M.AddBoolAnd([x[(a,v)],x[(v,b)]]).OnlyEnforceIf(t)
                M.AddBoolOr([x[(a,v)].Not(),x[(v,b)].Not()]).OnlyEnforceIf(t.Not())
                P[(a,v,b)]=t; terms.append(t)
    for v in G:
      for w in G[v]:
        for u in G[v]:
          if u==w: continue
          for y in G[w]:
            if y in (v,u): continue
            # path u->v->w->y ; need shortcut u->z->y
            common=[z for z in G[u] if z in G[y]]
            lits=[x[(u,v)].Not(),x[(v,w)].Not(),x[(w,y)].Not()]+[P[(u,z,y)] for z in common]
            M.AddBoolOr(lits)
    M.Minimize(sum(terms))
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=float(sys.argv[1]) if len(sys.argv)>1 else 60; S.parameters.num_workers=2
    r=S.Solve(M)
    st=S.StatusName(r)
    print(s,m, int(S.ObjectiveValue()) if st in('OPTIMAL','FEASIBLE') else None, int(S.BestObjectiveBound()), st, flush=True)
