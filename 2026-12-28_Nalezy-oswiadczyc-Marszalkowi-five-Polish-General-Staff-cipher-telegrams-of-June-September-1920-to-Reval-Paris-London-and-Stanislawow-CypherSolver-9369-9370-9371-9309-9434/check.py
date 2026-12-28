"""Repeat every count of the paper on five Polish General Staff telegrams of June-September 1920 (Kod St I, CAW-WBH I.301.8.640).

    git clone https://github.com/dbourdeau/cyphersolver   (tested at commit 86d997c)
    KODST=cyphersolver/targets/kodst1920 python3 check.py > check_output.txt

Uses fit.py, frame_counts.tsv and key.tsv of the target, NumPy, transcriptions.txt and values.tsv. For each text:
(1) the digit order is re-derived from the code's vocabulary alone, with its margin and its distance above the best of 10 in-group
shuffles (seed 1920); (2) units and words are counted by class (a word by its weakest unit); (3) 2000 random digit orders (seed 640)
are decoded and their key-A/B hits compared with the real order. About 4 minutes."""
import os, sys, random, csv
KODST = os.path.abspath(os.environ.get('KODST', 'cyphersolver/targets/kodst1920'))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KODST); sys.dont_write_bytecode = True
import fit
rd = lambda p: [l.rstrip('\n') for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')]
K = {r['unit']: (r['value'], r['grade']) for r in csv.DictReader(rd(os.path.join(KODST, 'key.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)}
AB = {u for u, (v, g) in K.items() if v and g in ('A', 'B')}
V = {l.split('\t')[0]: l.split('\t')[1:3] for l in rd(os.path.join(HERE, 'values.tsv'))[1:]}
assert not AB & set(V)
T = {}
for l in rd(os.path.join(HERE, 'transcriptions.txt')):
    if l[0] == '[': cur = l[1:].split()[0]; T[cur] = [l.split('order ')[1][:10], [], []]
    elif l.startswith('words '): T[cur][2] = [tuple(int(x) for x in (w.split('-') * 2)[:2]) for w in l[6:].split()]
    else: T[cur][1] += l.split()
lp, _ = fit.frame_logp()
CL = ['key', 'K', 'new', 'S', 'C', 'U']           # weakest last
G = {'A': 'new', 'B': 'new', 'S': 'S', 'K': 'K', 'C': 'C', 'U': 'U'}
pc = lambda a, n: f'{a}/{n} = {100*a/n:.1f}%'
tot = dict.fromkeys(CL, 0); W = dict.fromkeys(CL, 0)
for name, (used, gs, words) in T.items():
    ind, gs = gs[0], gs[1:]
    tau, sc, m = fit.search(gs, lp); r = random.Random(1920)
    null = max(float(fit.totals([''.join(r.sample(g, 4)) for g in gs], lp).max()) for _ in range(10))
    dec = lambda t: [''.join(t[int(c)] for c in g) for g in gs]
    us = dec(tau); cl = []; out = []
    for u in us:
        t = 'key' if u in AB else G[V[u][1]]
        cl.append(t); x = K[u][0] if t == 'key' else V[u][0]
        out.append(x if t == 'key' else {'C': f'[{x}]', 'U': f'<{u}>'}.get(t, '{' + x + '}'))
    c = {k: cl.count(k) for k in CL}; n = len(us)
    w = [max(CL.index(k) for k in cl[a-1:b]) for a, b in words]; wn = len(w)
    r2 = random.Random(640); hits = []
    for _ in range(2000):
        p = list('0123456789'); r2.shuffle(p); hits.append(sum(u in AB for u in dec(p)))
    ok = len(gs) >= 8 and m >= 12 and sc - null >= 15
    print(f"{name}: indicator {ind}, {n} units, order {tau} ({'= reading' if tau == used else 'DIFFERS'}); margin {m:.1f}, above best shuffle {sc-null:.1f} ({'pass' if ok else 'FAIL'})")
    print(f"  units {c}: key {pc(c['key'], n)}; + others' {pc(c['key']+c['K'], n)}; read {pc(n-c['C']-c['U'], n)}; without one-place values {pc(n-c['C']-c['U']-c['S'], n)}; with conjectures {pc(n-c['U'], n)}")
    print(f"  words: key {pc(sum(x == 0 for x in w), wn)}; read {pc(sum(x <= 3 for x in w), wn)}; without one-place values {pc(sum(x <= 2 for x in w), wn)}")
    print(f"  random orders: key A/B hits max {max(hits)}, mean {sum(hits)/len(hits):.1f}; at or above the real {c['key']}: {sum(h >= c['key'] for h in hits)}/2000")
    print('  ' + ' '.join(out), flush=True)
    for k in CL: tot[k] += c[k]
    for x in w: W[CL[x]] += 1
n = sum(tot.values()); wn = sum(W.values())
print(f"ALL units {tot}: key {pc(tot['key'], n)}; + others' {pc(tot['key']+tot['K'], n)}; read {pc(n-tot['C']-tot['U'], n)}; without one-place values {pc(n-tot['C']-tot['U']-tot['S'], n)}; with conjectures {pc(n-tot['U'], n)}")
print(f"ALL words: key {pc(W['key'], wn)}; read {pc(wn-W['C']-W['U'], wn)}; without one-place values {pc(wn-W['C']-W['U']-W['S'], wn)}")
