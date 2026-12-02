import json, glob, os, sys, warnings; warnings.filterwarnings('ignore')
from pipe import predicted, dp4
name, job = sys.argv[1], sys.argv[2]
J = json.load(open(job)); res = {}
for lab in J['isomers']:
    f = f'runs/{name}/{lab}.json'
    if not os.path.exists(f): continue
    r = json.load(open(f)); confs = []
    for ci, c in enumerate(r['confs']):
        h = f'runs/{name}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'
        if os.path.exists(h): c = dict(c); c['sigma'] = json.load(open(h))['sigma']; confs.append(c)
    if len(confs) < len(r['confs']): print(f'{lab}: {len(confs)}/{len(r["confs"])} conformers done'); 
    if not confs: continue
    r = dict(r); r['confs'] = confs
    res[lab] = predicted(r, J['exp13C'], J.get('exp1H', {}), J.get('groups13C', []), J.get('groups1H', []))
    p = res[lab]
    print(f"{lab:22s} C MAE {p['C']['mae']:.2f} max {p['C']['maxerr']:.1f} | H MAE {p['H']['mae']:.3f} max {p['H']['maxerr']:.2f} | big C errs:",
          [(k, round(e, 1)) for k, e in zip(p['C']['keys'], p['C']['err']) if abs(e) > 3])
if len(res) > 1:
    for k, v in dp4(res).items(): print(k, v)
