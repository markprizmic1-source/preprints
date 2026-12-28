"""Repeat every count of the paper on five Polish General Staff telegrams of 15-19 August 1920 (Kod St I, CAW-WBH I.301.8.640 part 6).

    git clone https://github.com/dbourdeau/cyphersolver   (tested at commit 86d997c)
    KODST=cyphersolver/targets/kodst1920 python3 check.py > check_output.txt

Uses the kodst1920 target (fit.py, frame_counts.tsv, key.tsv), NumPy and the files of this folder. For each text: (1) the digit order is
re-derived from the code's vocabulary alone, with the margin and the distance above the best of 10 in-group shuffles (seed 1920);
(2) units are counted as key A/B, key C (value fits here), or a tier of values.py, or open; (3) 2000 random digit orders (seed 640)
are decoded and their key-A/B hits compared with the real order. About 4 minutes."""
import os, sys, random, csv
KODST = os.path.abspath(os.environ.get('KODST', 'cyphersolver/targets/kodst1920'))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KODST); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import fit
from values import V
rows = csv.DictReader([l for l in open(os.path.join(KODST, 'key.tsv'), encoding='utf-8') if not l.startswith('#')], delimiter='\t', quoting=csv.QUOTE_NONE)
K = {r['unit']: (r['value'], r['grade']) for r in rows if r['unit']}
AB = {u for u, (v, g) in K.items() if v and g in ('A', 'B')}
KC = {'2267'}  # grade C sign (word ending) shown as a middle dot in the key
lp, _ = fit.frame_logp()
tot = {}
txt = ''.join(l for l in open(os.path.join(HERE, 'transcriptions.txt'), encoding='utf-8') if not l.startswith('#'))
for blk in txt.split('@')[1:]:
    name, used, ind, *gs = blk.split()
    tau, sc, m = fit.search(gs, lp); r = random.Random(1920)
    null = max(float(fit.totals([''.join(r.sample(g, 4)) for g in gs], lp).max()) for _ in range(10))
    dec = lambda t: [''.join(t[int(c)] for c in g) for g in gs]
    us = dec(tau); c = dict.fromkeys(['key', 'KC', 'W', 'X', 'P', 'S', 'J', 'open'], 0); out = []; op = []
    for u in us:
        if u in V: t = V[u][1]; s = '{' + V[u][0] + '}' if t != 'J' else '[' + V[u][0] + '?]'
        elif u in AB: t = 'key'; s = K[u][0]
        elif K.get(u, ('',))[0] or u in KC: t = 'KC'; s = K[u][0] or '.'
        else: t = 'open'; s = '<' + u + '>'; op.append(u)
        if u in AB and u in V: t = 'key'   # corrected key entries (5716, 9586) stay in the key column
        c[t] += 1; out.append(s)
    n = len(us); read = n - c['J'] - c['open']
    r2 = random.Random(640); hits = []
    for _ in range(2000):
        p = list('0123456789'); r2.shuffle(p); hits.append(sum(u in AB for u in dec(p)))
    print(f"{name}: indicator {ind}, {n} units, order {tau} ({'= reading' if tau == used else 'DIFFERS'}); margin {m:.1f}, above best null {sc-null:.1f} ({'pass' if m >= 12 and sc-null >= 15 else 'below rule'})")
    print(f"  {c}  read {read} = {100*read/n:.1f}%; key A/B {100*c['key']/n:.1f}%; with conjectures {read+c['J']} = {100*(read+c['J'])/n:.1f}%; open: {' '.join(op)}")
    print(f"  random orders: key A/B hits max {max(hits)}, mean {sum(hits)/len(hits):.1f}; at or above the real {c['key']}: {sum(h >= c['key'] for h in hits)}/2000")
    print('  ' + ' '.join(out), flush=True)
    for k, v in list(c.items()) + [('n', n), ('read', read)]: tot[k] = tot.get(k, 0) + v
print('ALL', tot, f"read {100*tot['read']/tot['n']:.1f}%; key A/B {100*tot['key']/tot['n']:.1f}%; with conjectures {100*(tot['read']+tot['J'])/tot['n']:.1f}%")
