"""(Review response) As skel_score.py, for the two skeletons with best enone twists of 39-40 deg that the 25 deg filter set aside (2 and 6).
Original docstring: Score the alternative carbon skeletons of phaeocauline H that survive the enone-twist filter (<=25 deg) by PBE/6-31G* 13C shifts: lowest-energy stereoisomer per skeleton (or the least twisted one where none is
below 25 deg), GFN2-xTB conformers (lowest GFN2-xTB conformer only), linear scaling, C-2/C-3 and C-12/C-13 matched by
rank. Run from data/. Output: skel_score_twisted.txt"""
import json, sys, collections, numpy as np
sys.path.insert(0, '../code')
from pipe import run_isomer, boltz_sigma
d = json.load(open('screen_geo.json'))
by = collections.defaultdict(list)
for r in d: by[r['skel']].append(r)
exp = json.load(open('../code/job_phaeoH.json'))['exp13C']
exp = {int(k): v for k, v in exp.items()}
groups = [[2, 3], [12, 13]]
def score(rec):
    sig, _ = boltz_sigma(rec)
    calc = {}
    for i, (z, mp) in enumerate(zip(rec['Z'], rec['maps'])):
        if z == 6 and mp: calc[mp] = -sig[i]
    ex = dict(exp)
    for g in groups:
        cs = sorted(g, key=lambda a: -calc[a]); vs = sorted([exp[a] for a in g], reverse=True)
        for a, v in zip(cs, vs): ex[a] = v
    ks = sorted(ex); x = np.array([calc[k] for k in ks]); y = np.array([ex[k] for k in ks])
    a, b = np.polyfit(x, y, 1); e = a * x + b - y
    return np.mean(abs(e)), ks[int(np.argmax(abs(e)))], np.max(abs(e))
out = []
for k in (2, 6):
    r = min(by[k], key=lambda r: r['twist'])
    rec = run_isomer('phaeoH_skel', f"skel{k}_{r['label']}", r['smiles'], keep=1)
    mae, worst, mx = score(rec)
    line = f"skeleton {k:2d} {r['label']:10s} twist {r['twist']:4.0f}  PBE 13C MAE {mae:.2f}  max {mx:.1f} (C-{worst})"
    print(line, flush=True); out.append(line)
open('../code/skel_score_twisted.txt', 'w').write('\n'.join(out) + '\n')
