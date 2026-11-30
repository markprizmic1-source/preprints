"""Mechanical check of every step of the proof of the weighted independent-OCT lemma.

Lemma. G triangle-free, max degree <= 3, w(v) = deg(v) - 1. Then G has an
independent odd cycle transversal of minimum weight tau_w(G).

Proof structure being checked (S = a min-weight OCT that is inclusion-minimal
and contains an edge uv):
 F1  internal edges of S form a matching of degree-3 vertices with exactly two
     outside neighbours each; degree-2 vertices of S have no S-neighbour.
 F2  for every proper 2-colouring of G-S every s in S sees both colours.
 Q   with a 2-colouring minimising |C1|, Q = G[S u C1] has max degree <= 2.
 PATH/EVEN: the lighter class R of P gives S' with w(S')<=w(S), e(S')<e(S).
 ODD p>=2: impossible (would give a lighter OCT).
 ODD p=1: either Lemma-2.2 swap (vertex x of degree 3 in H_u) gives e(S')<e(S)
     with w equal, or H_u is an odd cycle; then flipping K_u = H_u - u gives
     colouring c'' with |C1| unchanged; if c' maximises |P| then P'' is
     (P - y) + t with t ~ s_end and S'' = S - {u, s_end} + {y} is a lighter OCT
     -> impossible, so with c' maximising |P| this branch never occurs.
For every graph and every such S we verify that the claimed facts hold and
that some move of the proof yields an OCT S' with (w(S'),e(S')) < (w(S),e(S))
lexicographically with w(S') = w(S) (since S is minimum weight).
"""
import sys, itertools
import networkx as nx

def bip(G, keep):
    return nx.is_bipartite(G.subgraph(keep))

def wt(S, w): return sum(w[v] for v in S)
def ie(G, S): return sum(1 for a, b in G.edges() if a in S and b in S)

def min_octs(G, w):
    V = set(G); best = None; sols = []
    for r in range(len(V) + 1):
        if best is not None and r > best: break
        for S in itertools.combinations(sorted(V), r):
            ws = wt(S, w)
            if best is not None and ws > best: continue
            if bip(G, V - set(S)):
                if best is None or ws < best: best, sols = ws, []
                sols.append(frozenset(S))
    mins = [S for S in sols if all(not bip(G, V - (S - {v})) for v in S)]
    return best, mins

def all_colourings(G, S):
    H = G.subgraph(set(G) - S)
    comps = [H.subgraph(C) for C in nx.connected_components(H)]
    base = [nx.bipartite.color(C) for C in comps]
    for flips in itertools.product([0, 1], repeat=len(comps)):
        c = {}
        for f, col in zip(flips, base):
            for v, x in col.items(): c[v] = x ^ f
        yield c

def fail(msg, g6, S):
    print("PROOF-CHECK FAILURE:", msg, g6, sorted(S), flush=True)
    sys.exit(1)

def check(G, g6):
    w = {v: G.degree(v) - 1 for v in G}
    V = set(G)
    tau, mins = min_octs(G, w)
    n_checked = 0
    for S in mins:
        if ie(G, S) == 0: continue
        n_checked += 1
        # F1
        for s in S:
            out = [x for x in G[s] if x not in S]
            ins = [x for x in G[s] if x in S]
            if len(out) < 2: fail("F1 outside<2", g6, S)
            if ins and (G.degree(s) != 3 or len(ins) != 1): fail("F1 matching", g6, S)
        cols = list(all_colourings(G, S))
        for c in cols:  # F2
            for s in S:
                seen = {c[x] for x in G[s] if x not in S}
                if seen != {0, 1}: fail("F2", g6, S)
        # |C1|-minimal colourings (C1 = colour 1)
        mn = min(sum(c.values()) for c in cols)
        good = [c for c in cols if sum(c.values()) == mn]
        uv = next((a, b) for a, b in G.edges() if a in S and b in S)
        u, v = uv
        def comp_P(c):
            C1 = {x for x, y in c.items() if y == 1}
            Q = G.subgraph(S | C1)
            if max(dict(Q.degree()).values()) > 2: fail("Q maxdeg>2", g6, S)
            return Q.subgraph(nx.node_connected_component(Q, u)).copy(), C1
        # choose c' maximising |P|
        best_c = max(good, key=lambda c: len(comp_P(c)[0]))
        P, C1 = comp_P(best_c)
        def swap_ok(P):
            colP = nx.bipartite.color(P)
            for rem in (0, 1):
                R = {x for x, y in colP.items() if y == rem}
                S2 = (S - set(P)) | R
                if bip(G, V - S2) and wt(S2, w) <= wt(S, w) and ie(G, S2) < ie(G, S):
                    return True
            return False
        if nx.is_bipartite(P):
            if not swap_ok(P): fail("path/even swap failed", g6, S)
            continue
        # odd cycle
        p = sum(1 for a, b in P.edges() if a in S and b in S)
        if p >= 2: fail("odd cycle with p>=2 (should be impossible)", g6, S)
        # H_u
        Hall = G.subgraph((V - S) | {u})
        Hu = Hall.subgraph(nx.node_connected_component(Hall, u)).copy()
        if max(dict(Hu.degree()).values()) == 3:
            ok = False
            for x in Hu:
                if Hu.degree(x) == 3 and nx.is_bipartite(Hu.subgraph(set(Hu) - {x})):
                    S2 = (S - {u}) | {x}
                    if bip(G, V - S2) and wt(S2, w) == wt(S, w) and ie(G, S2) < ie(G, S):
                        ok = True; break
            if not ok: fail("Lemma 2.2 swap failed", g6, S)
            continue
        # H_u odd cycle; flip K_u
        if not (all(d == 2 for _, d in Hu.degree()) and len(Hu) % 2 == 1): fail("H_u not odd cycle", g6, S)
        Ku = set(Hu) - {u}
        c2 = dict(best_c)
        for x in Ku: c2[x] ^= 1
        if sum(c2.values()) != mn: fail("flip changed |C1|", g6, S)
        P2, _ = comp_P(c2)
        if nx.is_bipartite(P2):
            if not swap_ok(P2): fail("swap after flip failed", g6, S)
            continue
        fail("P'' odd cycle reached (should contradict maximality/minimum weight)", g6, S)
    return n_checked

tot = 0; graphs = 0
for line in sys.stdin:
    g6 = line.strip()
    if not g6: continue
    G = nx.from_graph6_bytes(g6.encode())
    if nx.is_bipartite(G): continue
    graphs += 1
    tot += check(G, g6)
print(f"nonbipartite graphs={graphs} non-independent min-weight minimal OCTs checked={tot} ALL STEPS OK")
