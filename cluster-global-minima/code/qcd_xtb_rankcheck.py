import json, numpy as np, sys
from scipy.stats import spearmanr
from tblite.interface import Calculator
d = json.load(open('Mg_qcd.json'))
J2EV = 6.241509074e18; M2B = 1e10/0.529177210903
by = {}
for e in d:
    n = int(e['mainfile'].split('/')[1]); by.setdefault(n, []).append(e)
print('sizes', sorted(by)[:5], '...', len(by), 'counts', {n: len(v) for n, v in sorted(by.items()) if n in (10,20,30,40,55)})
for n in map(int, sys.argv[1:]):
    pe, xe = [], []
    for e in by[n]:
        pos = np.array(e['pos_m']) * M2B; pos -= pos.mean(0)
        try:
            c = Calculator("GFN2-xTB", np.full(n, 12), pos); c.set("verbosity", 0); c.set("temperature", 0.003)
            xe.append(c.singlepoint().get('energy') * 27.211386); pe.append(e['E_J'] * J2EV)
        except Exception:
            pass
    pe, xe = np.array(pe), np.array(xe)
    o = np.argsort(pe)
    print(f'N={n} m={len(pe)} spearman={spearmanr(pe, xe)[0]:.2f}  PBE-lowest rank under xtb: {int(np.argsort(np.argsort(xe))[o[0]])}  '
          f'dPBE(top5)={np.round(pe[o[:5]]-pe[o[0]],3)}  dxtb={np.round(xe[o[:5]]-xe[o].min(),3)}')
