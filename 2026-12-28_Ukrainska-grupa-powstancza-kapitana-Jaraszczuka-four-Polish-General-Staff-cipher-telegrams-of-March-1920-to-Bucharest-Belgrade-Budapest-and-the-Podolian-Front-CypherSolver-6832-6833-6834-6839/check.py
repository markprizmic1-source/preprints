"""Repeat every count of the paper on CypherSolver catalogue 6832 (two texts), 6833, 6834 and 6839
(Kod St I, CAW-WBH I.301.8.652 part 2, March 1920).

    git clone https://github.com/dbourdeau/cyphersolver ; (tested at commit e129e0b)
    KODST=cyphersolver/targets/kodst1920 python3 check.py > check_output.txt

Uses only the kodst1920 target (fit.py, replay.py, key.tsv, frame_counts.tsv), NumPy and the files of this folder.
For each text: (1) the digit order (tau) is re-derived by fit.search from the code's vocabulary alone, with the margin
and the distance above the best of 10 seeded in-group shuffles (seed 1920); (2) the text is decoded with key.tsv;
units are counted as key A/B, or as one of the tiers of values.py (P, C, S, F), or unread; (3) 2000 random digit
orders (seed 652) are decoded and their key-A/B hits compared with the real order. About 3 minutes in all.
"""
import os, sys, random
KODST = os.environ.get('KODST', 'cyphersolver/targets/kodst1920')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KODST); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import fit, replay
from values import ACC

TEXTS = [('6832 A (Bucharest)', 't6832a.txt', '5249681703', 23), ('6832 B (Ternopil)', 't6832b.txt', '9603718524', 72),
         ('6833', 't6833.txt', '3641807259', 51), ('6834', 't6834.txt', '9375124608', 49), ('6839', 't6839.txt', '8437569120', 22)]
os.chdir(KODST); K = {}; G = {}
for r in replay._tsv('key.tsv'): K[r['unit']] = r['value'] or None; G[r['unit']] = r.get('grade', '')
os.chdir(HERE)
lp, cnt = fit.frame_logp()

def load(f):
    t = [x for l in open(f, encoding='utf-8') if not l.startswith('#') for x in l.split()]
    return t[0], t[1:]

def units(gs, tau): return [''.join(tau[int(c)] if c.isdigit() else '?' for c in g) for g in gs]
def ab(us): return sum(1 for u in us if K.get(u) and G.get(u) in ('A', 'B'))

tot = [0, 0, 0]
for name, f, tau_used, n_exp in TEXTS:
    ind, gs = load(f)
    assert len(gs) == n_exp, (f, len(gs))
    legible = [g for g in gs if g.isdigit()]
    tau, sc, m = fit.search(legible, lp)
    rng = random.Random(1920)
    null = max(float(fit.totals([''.join(rng.sample(g, 4)) for g in legible], lp).max()) for _ in range(10))
    rule = 'pass' if (m >= 12 and sc - null >= 15) else 'below rule'
    if f == 't6834.txt':   # one digit under a punch hole: only 9886 gives a unit with a value (8004)
        alts = [d for d in '0123456789' if K.get(units([d + '886'], tau)[0])]
        print(f'  6834 hole group ?886: digits giving a valued unit: {alts}')
        gs = ['9886' if g == '?886' else g for g in gs]
    us = units(gs, tau)
    tiers = {'key': 0, 'P': 0, 'C': 0, 'S': 0, 'F': 0}; open_ = []; text = []
    for u in us:
        if K.get(u) and G.get(u) in ('A', 'B'): tiers['key'] += 1; text.append(K[u])
        elif u in ACC: tiers[ACC[u][1]] += 1; text.append('{' + ACC[u][0] + '}')
        else: open_.append(u); text.append('[' + u + ']')
    read = sum(tiers.values())
    real = ab(us); r2 = random.Random(652); hits = []
    for _ in range(2000):
        p = list('0123456789'); r2.shuffle(p); hits.append(ab(units(gs, ''.join(p))))
    print(f'{name}: indicator {ind}, {len(gs)} units; tau {tau} ({"= reading" if tau == tau_used else "DIFFERS"}); '
          f'margin {m:.1f}, above best null {sc - null:.1f} ({rule})')
    print(f'  key A/B {tiers["key"]}  +P {tiers["P"]}  +C {tiers["C"]}  +S {tiers["S"]}  +F {tiers["F"]}  = read {read}/{len(gs)} '
          f'({100 * read / len(gs):.1f}%); key A/B only {100 * tiers["key"] / len(gs):.1f}%; unread {" ".join(open_)}')
    print(f'  random orders: key A/B hits max {max(hits)}, mean {sum(hits) / len(hits):.1f}; at or above the real {real}: '
          f'{sum(h >= real for h in hits)}/2000')
    print('  ' + ' '.join(text))
    tot[0] += read; tot[1] += len(gs); tot[2] += tiers['key']
print(f'ALL: read {tot[0]}/{tot[1]} ({100 * tot[0] / tot[1]:.1f}%); key A/B only {tot[2]}/{tot[1]} ({100 * tot[2] / tot[1]:.1f}%)')
