"""Repeat every count of the paper on audit nos. 9263, 9265, 9267, 9268 and 9269
(Kod St I, CAW-WBH I.301.8.652 part 2, January and February 1920).

    git clone https://github.com/dbourdeau/cyphersolver ; (tested at the commit named in check_output.txt)
    KODST=cyphersolver/targets/kodst1920 python3 check.py > check_output.txt

Uses only the kodst1920 target (fit.py, key.tsv, frame_counts.tsv), NumPy and the files of this folder.
For each part of each sheet: (1) the digit order is re-derived by fit.search from the code's vocabulary alone, with the
margin and the distance above the best of 10 seeded in-group shuffles; (2) 5000 random digit orders are decoded and
their key-A/B hits compared with the real order. For each sheet: (3) units are counted as key A/B, or by the classes of
values.tsv (K, E, P, S, A, B count as read; G and units without a value do not). About 4 minutes in all.
"""
import os, sys, random, csv, collections
KODST = os.path.abspath(os.environ.get('KODST', 'cyphersolver/targets/kodst1920'))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KODST); sys.dont_write_bytecode = True
import numpy as np, fit
def tsv(p): return csv.DictReader([l for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')], delimiter='\t', quoting=csv.QUOTE_NONE)
KEY = {r['unit']: r['value'] for r in tsv(os.path.join(KODST, 'key.tsv')) if r['value'] and r['grade'] in ('A', 'B')}
VAL = {r['unit']: (r['value'], r['class']) for r in tsv(os.path.join(HERE, 'values.tsv'))}
AB = np.zeros(10000, bool)
for u in KEY: AB[int(u)] = True
lp, _ = fit.frame_logp()
# file: [(first body index, last, digit order)], indices counted from 1 after the indicator; the key-change group is left out
SHEETS = {'t9263.txt': [(1, 74, '3108295467'), (76, 130, '8671329540')], 't9265_circular.txt': [(1, 95, '4829375061')],
          't9265_riga.txt': [(1, 117, '3289457160'), (119, 249, '5637804192')], 't9267_circular.txt': [(1, 152, '5187439260')],
          't9267_riga.txt': [(1, 152, '8792543106')], 't9268.txt': [(1, 68, '5467130829')], 't9269.txt': [(1, 49, '9184035726')]}
MAIN = ['t9263.txt', 't9265_riga.txt', 't9267_circular.txt', 't9268.txt', 't9269.txt']   # each text once, fullest copy
total = collections.Counter(); T = {}
for f, segs in SHEETS.items():
    g = [x for l in open(os.path.join(HERE, f), encoding='utf-8') if not l.startswith('#') for x in l.split()]
    assert len(g) == segs[-1][1] + 1, (f, len(g))
    us = []
    print('==', f, 'indicator', g[0])
    for a, b, tau in segs:
        gs = g[a:b + 1]; got, sc, m = fit.search(gs, lp); r = random.Random(1920)
        null = max(float(fit.totals([''.join(r.sample(x, 4)) for x in gs], lp).max()) for _ in range(10))
        G = np.array([[int(c) for c in x] for x in gs]); hits = lambda t: int(AB[(np.asarray(t)[G] * [1000, 100, 10, 1]).sum(1)].sum())
        rng = np.random.default_rng(652); h = [hits(rng.permutation(10)) for _ in range(5000)]; real = hits([int(c) for c in tau])
        print(f"  groups {a}-{b} ({len(gs)}): order {got} {'= order used' if got == tau else 'DIFFERS from ' + tau}; margin {m:.1f}; above best shuffle {sc - null:.1f}; "
              f"key A/B hits {real}, random orders max {max(h)}, reaching the real count {sum(x >= real for x in h)}/5000")
        us += [''.join(tau[int(c)] for c in x) for x in gs]
    c = collections.Counter('key' if u in KEY else VAL[u][1] if u in VAL else 'none' for u in us); T[f] = us
    n = len(us); read = n - c['G'] - c['none']; assert sum(c.values()) == n
    print(f"  units {n}: key A/B {c['key']} ({100*c['key']/n:.1f}%), K {c['K']}, E+P {c['E'] + c['P']}, slips S {c['S']}, new A {c['A']}, new B {c['B']}, conjecture {c['G']}, no value {c['none']}; "
          f"read {read} ({100*read/n:.1f}%); without new B {read - c['B']} ({100*(read - c['B'])/n:.1f}%)")
    if f in MAIN: total.update(c); total['n'] += n
    print('  ' + ' '.join(KEY[u] if u in KEY else ('[' + VAL[u][0] + ']' if VAL[u][1] == 'G' else VAL[u][0]) if u in VAL else '<' + u + '>' for u in us))
c = total; read = c['n'] - c['G'] - c['none']
print(f"ALL FIVE (fullest copy of each): units {c['n']}; key A/B {c['key']} ({100*c['key']/c['n']:.1f}%); K {c['K']}; E+P {c['E'] + c['P']}; slips S {c['S']}; new A {c['A']}; new B {c['B']}; read {read} ({100*read/c['n']:.1f}%); without new B {read - c['B']} ({100*(read - c['B'])/c['n']:.1f}%)")
a, b = T['t9265_circular.txt'], T['t9265_riga.txt'][:95]
print('9265 circular against the first 95 units of the Riga copy: same unit', sum(x == y for x, y in zip(a, b)), 'different', [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y])
a, b = T['t9267_circular.txt'], T['t9267_riga.txt']
print('9267 circular against Riga: same unit', sum(x == y for x, y in zip(a, b)), 'different', [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y])
