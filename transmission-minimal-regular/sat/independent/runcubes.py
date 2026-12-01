"""Run a CNF from enc_far.py over cube cases (L3-L3 edge sets) as assumptions.
usage: runcubes.py cnf worker nworkers [cube_indices_comma]"""
import sys, json, time, networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver
cnf_path, w, nw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
cnf = CNF(from_file=cnf_path); mp = json.load(open(cnf_path + '.map.json'))
var = {tuple(v): int(k) for k, v in mp['var'].items()}
L3 = range(10, 22)
l3pairs = [(u, v) for (u, v) in var if u in L3 and v in L3]
cubes = [l.strip() for l in open('cubes.txt')]
idxs = only if only is not None else [i for i in range(len(cubes)) if i % nw == w]
with Solver(name='cadical195', bootstrap_with=cnf.clauses) as s:
    for i in idxs:
        E = set(tuple(sorted(map(int, e.split('-')))) for e in cubes[i].split()) if cubes[i] else set()
        bad = [e for e in E if e not in var]
        if bad: print('cube', i, 'contains a forbidden pair', bad, flush=True); continue
        assum = [var[p] if p in E else -var[p] for p in l3pairs]
        t0 = time.time(); ok = s.solve(assumptions=assum)
        print('cube %3d [%s] %s %.1fs' % (i, cubes[i], 'SAT' if ok else 'UNSAT', time.time() - t0), flush=True)
        if ok:
            M = set(l for l in s.get_model() if l > 0)
            G = nx.Graph(); G.add_edges_from(tuple(e) for e in mp['true'])
            G.add_edges_from(tuple(mp['var'][k]) for k in mp['var'] if int(k) in M)
            D = dict(nx.all_pairs_shortest_path_length(G))
            far = [(u, v, D[u][v]) for u in G for v in G if u < v and D[u][v] >= 5]
            print('   n', G.number_of_nodes(), 'deg', set(dict(G.degree()).values()), 'girth', nx.girth(G),
                  'diam', nx.diameter(G), 'W', nx.wiener_index(G), 'far', far, flush=True)
            print('   g6', nx.to_graph6_bytes(G, header=False).decode().strip(), flush=True)
