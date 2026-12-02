"""Regenerate all result tables from data/runs. Run from this folder: python3 make_tables.py"""
import json, os, sys, csv, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.dirname(__file__)); from pipe import predicted, dp4
R = os.path.join(os.path.dirname(__file__), '..', 'data', 'runs'); C = os.path.dirname(__file__)
def load(name, lab, level, conf0=False):
    r = json.load(open(f'{R}/{name}/{lab}.json'))
    if level == 'b3lyp':
        cs = []
        for ci, c in enumerate(r['confs']):
            h = f'{R}/{name}_hyb/{lab}_c{ci}_b3lyp_6-31g*.json'
            if os.path.exists(h): c = dict(c); c['sigma'] = json.load(open(h))['sigma']; cs.append(c)
        if not cs: return None
        if conf0: cs = cs[:1]
        r = dict(r); r['confs'] = cs
    elif conf0: r = dict(r); r['confs'] = r['confs'][:1]
    return r
rows = []
def block(tag, name, job, labels, level, conf0=False):
    J = json.load(open(f'{C}/{job}')); res = {}
    for lab in labels:
        r = load(name, lab, level, conf0)
        if r is None: continue
        res[lab] = predicted(r, J['exp13C'], J.get('exp1H', {}), J.get('groups13C', []), J.get('groups1H', []))
    d = dp4(res)
    for lab, p in res.items():
        rows.append([tag, level + (' (lowest conformer)' if conf0 else ''), lab, len(load(name, lab, level, conf0)['confs']),
                     round(p['C']['mae'], 2), round(p['C']['maxerr'], 1), round(p['H']['mae'], 3), round(p['H']['maxerr'], 2),
                     round(100 * d['DP4_C'][lab], 1), round(100 * d['DP4_H'][lab], 1), round(100 * d['DP4_all'][lab], 1)])
sangA = ['XRAY', 'epi4', 'epi9', 'epi4_9']
block('validation: sanguisorbaol A', 'sanguisorbaolA_validation', 'job_sangA.json', sangA, 'pbe')
block('validation: sanguisorbaol A', 'sanguisorbaolA_validation', 'job_sangA.json', sangA, 'b3lyp')
pb = ['XRAY', 'epi4', 'epi6', 'epi7']
block('validation: paralemnanoid B', 'paralemnanoidB_validation', 'job_val3.json', pb, 'pbe')
block('validation: paralemnanoid B (2 lowest conformers)', 'paralemnanoidB_validation', 'job_val3.json', pb, 'b3lyp')
sang = ['XRAY_1R4R6S7S9S', 'epi4', 'epi7', 'epi9']
block('validation: sanguisorbaol L', 'sanguisorbaolL_validation', 'job_sangL.json', sang, 'pbe')
block('validation: sanguisorbaol L', 'sanguisorbaolL_validation', 'job_sangL.json', sang, 'b3lyp')
ph = ['bic431_4R_5S_10R', 'bic431_4S_5S_10R', 'eud_4S_5R_10S', 'eud_4R_5R_10S', 'eud_4S_5S_10S', 'eud_4R_5S_10S']
block('phaeocauline H: strained bicyclic + eudesmanes', 'phaeocaulineH', 'job_phaeoH.json', ph, 'pbe')
block('phaeocauline H: strained bicyclic + eudesmanes', 'phaeocaulineH', 'job_phaeoH.json', ph, 'b3lyp')
le = ['bicLE_A_4R_5R_10R', 'bicLE_B_4S_5R_10R']
block('phaeocauline H: low-energy bicyclic', 'phaeoH_bicLE', 'job_bicLE.json', le, 'pbe')
block('phaeocauline H: low-energy bicyclic', 'phaeoH_bicLE', 'job_bicLE.json', le, 'b3lyp')
block('phaeocauline H: low-energy bicyclic', 'phaeoH_bicLE', 'job_bicLE.json', le, 'b3lyp', conf0=True)
hdr = ['set', 'level', 'isomer', 'n_conf', 'C_MAE', 'C_max', 'H_MAE', 'H_max', 'DP4_C_%', 'DP4_H_%', 'DP4_all_%']
out = os.path.join(os.path.dirname(__file__), '..', 'data', 'results_table.csv')
with open(out, 'w', newline='') as f: w = csv.writer(f); w.writerow(hdr); w.writerows(rows)
for r in [hdr] + rows: print(*r, sep='\t')
