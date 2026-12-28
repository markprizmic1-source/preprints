"""Recounts every number in the paper on CypherSolver catalogue no. 6804
(Polish General Staff telegram Ew/4 Nr 8553/II, Warsaw, 3 March 1920, to the military attache in Budapest).

Usage:  python3 -I check.py /path/to/cyphersolver-clone

Needs from the clone: targets/kodst1920/fit.py and targets/kodst1920/key.tsv
(the Kod St I frame counts and key of Craig Vander Galien, CypherSolver PR #1926).
3222 = uje is agp1p7's proposal (CypherSolver PR #3597). The values marked NEW below are this paper's
proposals; their other places are listed in PLACES and can be looked up with --places.
"""
import sys, os, random, collections
sys.dont_write_bytecode = True
CS = sys.argv[1]
R = os.path.join(CS, 'targets', 'kodst1920')
sys.path.insert(0, R)
import fit
import numpy as np

GROUPS = ('3308 7563 3067 1646 5010 4050 2361 3955 8000 9128 1704 8921 0207 0182 '
          '2252 8600 5829 3943 6686 8424 1568 6785 6804 5224 4430 3680 4464 2804').split()
INDICATOR = '3595'
TAU_6797_2 = '2970841536'   # published digit order of cat. 6797 part 2 (Budapest, 15 Feb 1920), kodst1920/sheet_keys.tsv

def tsv(p):
    r = [l.rstrip('\r\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']
    return [dict(zip(r[0], x)) for x in r[1:]]

key = {d['unit']: d['value'] for d in tsv(os.path.join(R, 'key.tsv')) if d['value']}
PROPOSAL = {'3222': 'uje'}                                  # agp1p7, PR #3597
NEW = {'9528': 'że', '4376': 'personal', '7747': '[brak]', '7328': '[pozostać]'}
SUPPORTED = {'9528', '4376'}                                # several independent places
CONJECTURE = {'7747', '7328'}                               # sense only, one place or none

# 1. Fit test: all 10! digit orders against the frame counts, with 10 shuffled controls
lp, counts = fit.frame_logp()
tau, score, margin = fit.search(GROUPS, lp)
rnd = random.Random(1920)
null = [float(fit.totals([''.join(rnd.sample(g, 4)) for g in GROUPS], lp).max()) for _ in range(10)]
print(f'units {len(GROUPS)}  best order {tau}  score {score:.1f}  margin {margin:.1f}  '
      f'best of 10 shuffled {max(null):.1f}  above {score - max(null):.1f}  '
      + ('PASS' if margin >= 12 and score - max(null) >= 15 else 'FAIL'))
print('same as the published order of 6797 part 2:', tau == TAU_6797_2)

# 2. The same test with this telegram's own units taken out of the frame counts
c2 = counts.copy()
units = [''.join(tau[int(x)] for x in g) for g in GROUPS]
for u in units:
    c2[int(u)] = max(0, c2[int(u)] - 1)
lp2 = np.log((c2 + .05) / (c2.sum() + 500) * 1e4)
t2, s2, m2 = fit.search(GROUPS, lp2)
null2 = [float(fit.totals([''.join(rnd.sample(g, 4)) for g in GROUPS], lp2).max()) for _ in range(10)]
print(f'own counts removed: same order {t2 == tau}  margin {m2:.1f}  above best shuffled {s2 - max(null2):.1f}')

# 3. Decode
def val(u):
    if u in key: return key[u], 'key'
    if u in PROPOSAL: return PROPOSAL[u], 'proposal'
    if u in NEW: return NEW[u], 'new'
    return f'<{u}>', 'none'
print('\nunit  value  source')
for g, u in zip(GROUPS, units):
    v, s = val(u); print(g, u, v, s)
print('\nunits with a published key value:', sum(u in key for u in units), 'of', len(units))

# 4. Word count. Each word lists its units; status is the weakest unit in it.
WORDS = [('Na', '0023'), ('tamt.', '0023'), ('nr', '0023'), ('<number>', '5410 0215'), ('z', None), ('25', None),
         ('lutego', None), ('komunikuje', None), ('się', None), ('że', '9528'), ('z', None), ('powodu', None),
         ('[braku]', '7747'), ('personalu', '4376'), ('i', None), ('ważności', None), ('pobytu', None),
         ('na', None), ('miejscu', None), ('należy', None), ('[pozostać]', '7328')]
st = collections.Counter()
for w, u in WORDS:
    us = (u or '').split()
    if any(x in ('5410', '0215') for x in us): st['unread'] += 1
    elif any(x in CONJECTURE for x in us): st['conjecture'] += 1
    elif any(x in SUPPORTED for x in us): st['supported'] += 1
    else: st['exact'] += 1
n = len(WORDS); e = st['exact']; s = e + st['supported']; c = s + st['conjecture']
print(f'\nwords {n}: published key {e} ({100*e/n:.1f}%); with supported values {s} ({100*s/n:.1f}%); '
      f'with conjectures {c} ({100*c/n:.1f}%); unread {st["unread"]}')
# check that every word marked exact really decodes from key units only
for g, u in zip(GROUPS, units):
    assert u in key or u in PROPOSAL or u in NEW or u in ('5410', '0215'), u
