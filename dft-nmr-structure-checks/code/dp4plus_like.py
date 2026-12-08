"""DP4+-style check: combine scaled-shift errors with unscaled (TMS-referenced) errors.
Error distributions (mean, sd) per nucleus are fitted on the X-ray structures of the validation set
(level-specific; nu from Goodman 2010). Leave-one-out over the validation compounds is reported."""
import json, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np
from scipy.stats import t as tdist
from pipe import predicted, boltz_sigma

LEVEL = sys.argv[1] if len(sys.argv) > 1 else 'b3lyp'   # 'b3lyp' or 'pbe' or 'pcm'
TMS = json.load(open('tms_ref.json'))['b3lyp' if LEVEL in ('b3lyp', 'pcm') else 'pbe']
NU = {'C': 11.38, 'H': 14.18}

def loadh(name, lab):
    r = json.load(open(f'runs/{name}/{lab}.json'))
    if LEVEL == 'pbe': return r
    sub = {'b3lyp': '_hyb', 'pcm': '_pcm'}[LEVEL]
    cs = []
    for ci, c in enumerate(r['confs']):
        h = f'runs/{name}{sub}/{lab}_c{ci}_b3lyp_6-31g*.json'
        if os.path.exists(h): c = dict(c); c['sigma'] = json.load(open(h))['sigma']; cs.append(c)
    r = dict(r); r['confs'] = cs; return r

# monkey-patch predicted to keep the matched shieldings
import pipe
_orig_polyfit = np.polyfit
def predicted2(rec, e13, e1h, g13, g1h):
    store = []
    def pf(x, y, deg):
        store.append(np.array(x)); return _orig_polyfit(x, y, deg)
    np.polyfit = pf
    try: p = predicted(rec, e13, e1h, g13, g1h)
    finally: np.polyfit = _orig_polyfit
    p['C']['_sig'] = store[0].tolist(); p['H']['_sig'] = store[1].tolist()
    for nuc in ('C', 'H'):
        p[nuc]['uerr'] = (TMS[nuc] - store[0 if nuc == 'C' else 1] - np.array(p[nuc]['exp'])).tolist()
    return p

SETS = {
 'sanguisorbaol L': ('sanguisorbaolL_validation', 'job_sangL.json', ['XRAY_1R4R6S7S9S', 'epi4', 'epi7', 'epi9'], None, 'XRAY_1R4R6S7S9S'),
 'sanguisorbaol A': ('sanguisorbaolA_validation', 'job_sangA.json', ['XRAY', 'epi4', 'epi9', 'epi4_9'], None, 'XRAY'),
}
if os.path.exists('job_val3.json'):
    J3 = json.load(open('job_val3.json')); SETS['validation 3'] = (J3['name'], 'job_val3.json', list(J3['isomers']), None, J3.get('xray_label', 'XRAY'))
PH = ('phaeoH_bicLE', 'job_bicLE.json', ['bicLE_A_4R_5R_10R', 'bicLE_B_4S_5R_10R'], [[12, 13], [2, 3]], None)

def run_set(name, job, labs, g13):
    J = json.load(open(job)); g13 = g13 or J.get('groups13C', []); res = {}
    for l in labs:
        if not os.path.exists(f'runs/{name}/{l}.json'): continue
        r = loadh(name, l)
        if not r['confs']: continue
        res[l] = predicted2(r, J['exp13C'], J.get('exp1H', {}), g13, J.get('groups1H', []))
    return res

R = {tag: run_set(*v[:4]) for tag, v in SETS.items()}
R['phaeocauline H'] = run_set(*PH[:4])

def fit(tags):
    st = {}
    for nuc in ('C', 'H'):
        es = np.concatenate([R[t][SETS[t][4]][nuc]['err'] for t in tags if SETS[t][4] in R[t]])
        eu = np.concatenate([R[t][SETS[t][4]][nuc]['uerr'] for t in tags if SETS[t][4] in R[t]])
        st[nuc] = {'s_sd': float(np.sqrt(np.mean(es ** 2))), 'u_mu': float(np.mean(eu)), 'u_sd': float(np.std(eu, ddof=1))}
    return st

def score(res, st, parts=('s', 'u')):
    labs = list(res); L = {}
    for nuc in ('C', 'H'):
        for part in parts:
            if part == 's':
                v = [np.sum(np.log(2 * (1 - tdist.cdf(np.abs(res[l][nuc]['err']) / st[nuc]['s_sd'], NU[nuc])))) for l in labs]
            else:
                v = [np.sum(np.log(2 * (1 - tdist.cdf(np.abs(np.array(res[l][nuc]['uerr']) - st[nuc]['u_mu']) / st[nuc]['u_sd'], NU[nuc])))) for l in labs]
            L[(nuc, part)] = np.array(v)
    def norm(x): p = np.exp(x - x.max()); return p / p.sum()
    out = {}
    for key, comps in (('all', list(L)), ('C', [k for k in L if k[0] == 'C']), ('H', [k for k in L if k[0] == 'H']),
                       ('unscaled', [k for k in L if k[1] == 'u']), ('scaled', [k for k in L if k[1] == 's']),
                       ('unscaled C', [('C', 'u')] if ('C', 'u') in L else []), ('unscaled H', [('H', 'u')] if ('H', 'u') in L else [])):
        if comps: out[key] = dict(zip(labs, (100 * norm(sum(L[k] for k in comps))).round(1).tolist()))
    return out

vt = [t for t in SETS if t in R and SETS[t][4] in R[t]]
st = fit(vt)
print(f'[{LEVEL}] fitted on {vt}:', {n: {k: round(v, 3) for k, v in d.items()} for n, d in st.items()})
for tag in vt:
    print(f'  unscaled MAE for X-ray of {tag}: C %.2f H %.3f' % tuple(float(np.mean(np.abs(np.array(R[tag][SETS[tag][4]][n]['uerr']) - st[n]['u_mu']))) for n in 'CH'))
print('\n== DP4+-like (scaled+unscaled), all validation used for parameters')
for tag in vt + ['phaeocauline H']:
    print(' ', tag, score(R[tag], st))
print('\n== leave-one-out (parameters from the other validation compounds)')
for tag in vt:
    others = [t for t in vt if t != tag]
    print(' ', tag, 'fit on', others, '->', score(R[tag], fit(others))['all'])
json.dump({'level': LEVEL, 'params': st, 'phaeo': score(R['phaeocauline H'], st)}, open(f'dp4plus_{LEVEL}.json', 'w'), indent=1)
