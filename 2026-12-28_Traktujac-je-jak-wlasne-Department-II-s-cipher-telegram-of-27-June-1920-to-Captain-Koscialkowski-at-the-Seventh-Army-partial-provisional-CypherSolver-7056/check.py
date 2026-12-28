"""Recounts every number in the paper on CypherSolver catalogue no. {CAT}.
Usage:  python3 -I check.py /path/to/cyphersolver-clone
Needs targets/kodst1920/fit.py and key.tsv (Kod St I key and frame counts of Craig Vander Galien, CypherSolver PR #1926).
Values marked NEW are this paper's proposals (status in WORDS); their other places are given in the paper."""
import sys, os, random, collections
sys.dont_write_bytecode = True
R = os.path.join(sys.argv[1], 'targets', 'kodst1920'); sys.path.insert(0, R)
import fit
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from telegram import CAT, GROUPS, NEW, WORDS, PUNCHED, TAU_EXPECTED

def tsv(p):
    r = [l.rstrip('\r\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']
    return [dict(zip(r[0], x)) for x in r[1:]]
key = {d['unit']: d['value'] for d in tsv(os.path.join(R, 'key.tsv')) if d['value']}
lp, counts = fit.frame_logp()
fg = [g for i, g in enumerate(GROUPS) if i not in PUNCHED]          # groups used for the fit
tau, score, margin = fit.search(fg, lp)
rnd = random.Random(1920)
null = [float(fit.totals([''.join(rnd.sample(g, 4)) for g in fg], lp).max()) for _ in range(10)]
print(f'{CAT}: units in fit {len(fg)}  best order {tau}  score {score:.1f}  margin {margin:.1f}  best of 10 shuffled '
      f'{max(null):.1f}  above {score-max(null):.1f}  ' + ('PASS' if margin >= 12 and score-max(null) >= 15 else 'FAIL'))
print('order as in the paper:', tau == TAU_EXPECTED)
units = [''.join(tau[int(x)] for x in g) for g in GROUPS]
c2 = counts.copy()
for u in units: c2[int(u)] = max(0, c2[int(u)] - 1)
lp2 = np.log((c2 + .05) / (c2.sum() + 500) * 1e4)
t2, s2, m2 = fit.search(fg, lp2)
null2 = [float(fit.totals([''.join(rnd.sample(g, 4)) for g in fg], lp2).max()) for _ in range(10)]
print(f'own units removed from the frame: same order {t2 == tau}  margin {m2:.1f}  above best shuffled {s2-max(null2):.1f}')
print('\ngroup unit value source')
for g, u in zip(GROUPS, units):
    if u in key: v, s = key[u], 'key'
    elif u in NEW: v, s = NEW[u], 'new'
    else: v, s = f'<{u}>', '-'
    print(g, u, v, s)
print('units with a published key value:', sum(u in key for u in units), 'of', len(units))
st = collections.Counter(s for w, s in WORDS); n = len(WORDS)
e = st['exact']; s = e + st['supported']; c = s + st['conjecture']
print(f'\nwords {n}: published key {e} ({100*e/n:.1f}%); with supported values {s} ({100*s/n:.1f}%); '
      f'with conjectures {c} ({100*c/n:.1f}%); unread {st["unread"]}')

# Extra control (used for 7056, which misses the fixed "+15 over the best of 10" rule):
# the best-fit score of the real text against the best-fit scores of N texts with the digits shuffled inside each group.
try:
    from telegram import CONTROLS
except ImportError:
    CONTROLS = 0
if CONTROLS:
    r3 = random.Random(7056); best = []
    for _ in range(CONTROLS):
        sh = [''.join(r3.sample(g, 4)) for g in fg]
        best.append(float(fit.search(sh, lp)[1]))
    print(f'\nbest-fit score: real {score:.2f}; {CONTROLS} shuffled texts, each searched over all 10! orders: '
          f'max {max(best):.2f}, mean {sum(best)/len(best):.2f}; at or above real: {sum(b >= score for b in best)}')
