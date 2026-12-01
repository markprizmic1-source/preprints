#!/usr/bin/env python3
"""Solve the CNF from enc.py, decode the graph, verify independently with networkx.
Usage: solve.py n cnf [solver]"""
import sys, time, pickle
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver

n = int(sys.argv[1]); cnf = CNF(from_file=sys.argv[2])
name = sys.argv[3] if len(sys.argv) > 3 else 'cadical195'
# rebuild variable map by re-running the edge numbering logic of enc.py
L1 = [1, 2, 3]; L2 = list(range(4, 10)); L3 = list(range(10, 22)); L4 = list(range(22, n))
parent = {}
for i, a in enumerate(L1): parent[a] = 0
for i, b in enumerate(L2): parent[b] = L1[i // 2]
for i, c in enumerate(L3): parent[c] = L2[i // 2]
branch = {}
for v in L1 + L2 + L3:
    x = v
    while parent[x] != 0: x = parent[x]
    branch[v] = x
nxt = 1; var = {}
for u in range(n):
    for v in range(u + 1, n):
        if parent.get(v) == u or parent.get(u) == v: continue
        if u in L3 + L4 and v in L3 + L4 and not (u in L3 and v in L3 and branch[u] == branch[v]):
            var[(u, v)] = nxt; nxt += 1
t0 = time.time()
with Solver(name=name, bootstrap_with=cnf.clauses) as s:
    ok = s.solve()
    dt = time.time() - t0
    print('n', n, 'SAT' if ok else 'UNSAT', 'time %.1fs' % dt, flush=True)
    if ok:
        m = set(l for l in s.get_model() if l > 0)
        G = nx.Graph()
        G.add_nodes_from(range(n))
        for v, p in parent.items(): G.add_edge(v, p)
        for (u, v), x in var.items():
            if x in m: G.add_edge(u, v)
        degs = set(d for _, d in G.degree())
        W = nx.wiener_index(G)
        print(' degrees', degs, 'girth', nx.girth(G), 'diam', nx.diameter(G), 'W', W)
        print(' g6', nx.to_graph6_bytes(G, header=False).decode().strip())
