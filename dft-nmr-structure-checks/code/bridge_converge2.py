"""Convergence pass v2 (v7 revision). bridge_refine.emin passed a 15 s timeout to a single EmbedMultipleConfs call, which
limits the whole call, so 40 requested conformers could return far fewer. Here conformers are embedded in batches of
two (15 s limit per batch, new seed per batch) until NCONF are embedded, three consecutive batches fail or a time budget
(TBUDGET, default 90 s per stereoisomer) is spent; the number
actually embedded is logged for every stereoisomer. Energies are MMFF94 minima (maxIts 5000, convergence recorded).
Usage: python3 bridge_converge2.py OUT.tsv nproc IN.tsv   (IN.tsv: columns qid, smiles)"""
import sys, os, time, multiprocessing as mp
import pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem
from bridge_screen import bridgeheads
from bridge_refine import ring_system, SPEC

RDLogger.DisableLog('rdApp.*')
NCONF, SEED = int(os.environ.get('NCONF', 46)), 777
TBUDGET = float(os.environ.get('TBUDGET', 90))   # s of embedding+minimization per stereoisomer


def emin2(m, nconf=NCONF, seed=SEED):
    mh = Chem.AddHs(m)
    props = None; E = []; n = 0; fails = 0; k = 0; unconv = 0
    t0 = time.time()
    while n < nconf and fails < 3 and time.time() - t0 < TBUDGET:
        p = AllChem.ETKDGv3(); p.randomSeed = seed + 1000 * k; p.maxIterations = 150; p.timeout = 15
        if fails >= 1: p.useRandomCoords = True
        k += 1
        mm = Chem.Mol(mh)
        cids = AllChem.EmbedMultipleConfs(mm, min(2, nconf - n), p)
        if len(cids) == 0:
            fails += 1; continue
        fails = 0
        if props is None:
            props = AllChem.MMFFGetMoleculeProperties(mm)
            if props is None: return None, 0, 0
        for cid in cids:
            try:
                ff = AllChem.MMFFGetMoleculeForceField(mm, props, confId=int(cid))
                r = ff.Minimize(maxIts=5000); unconv += int(r != 0)
                E.append(ff.CalcEnergy()); n += 1
            except Exception:
                pass
    return (min(E) if E else None), n, unconv


def run(row):
    qid, smi = row
    try:
        m = Chem.MolFromSmiles(smi)
        bh = bridgeheads(m); rs = ring_system(m, bh)
        centres = Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False)
        if [a for a, lab in centres if a in rs and lab == '?' and m.GetAtomWithIdx(a).GetSymbol() != 'N']:
            return (qid, smi, 'partial_stereo', '', '', '', '', '', '', '')
        e0, n0, u0 = emin2(m)
        best, besta, nb = None, None, 0; ninv = []
        for a in bh:
            at0 = m.GetAtomWithIdx(a)
            if at0.GetChiralTag() not in SPEC or at0.GetSymbol() == 'N':
                continue
            v = Chem.RWMol(m); at = v.GetAtomWithIdx(a)
            at.SetChiralTag(SPEC[1] if at.GetChiralTag() == SPEC[0] else SPEC[0])
            ev, nv, _ = emin2(v.GetMol()); ninv.append(nv)
            if ev is not None and (best is None or ev < best):
                best, besta, nb = ev, a, nv
        f = lambda x: '' if x is None else round(x, 2)
        if e0 is None:
            st = 'recorded_not_embeddable' if best is not None else 'neither_embeddable'
            return (qid, smi, st, '', f(best), besta, '', n0, nb, min(ninv) if ninv else '')
        if best is None:
            return (qid, smi, 'no_embeddable_inversion', f(e0), '', '', '', n0, '', '')
        return (qid, smi, 'ok', f(e0), f(best), besta, round(e0 - best, 2), n0, nb, min(ninv))
    except Exception as ex:
        return (qid, smi, 'error:' + type(ex).__name__, '', '', '', '', '', '', '')


if __name__ == '__main__':
    out, nproc, inp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    d = pd.read_csv(inp, sep='\t'); rows = list(zip(d.qid, d.smiles))
    print('records', len(rows), flush=True)
    res = []
    with mp.Pool(nproc, maxtasksperchild=20) as pool:
        for i, x in enumerate(pool.imap_unordered(run, rows)):
            res.append(x)
            if i % 25 == 0:
                print(i, flush=True)
                pd.DataFrame(res, columns=['qid', 'smiles', 'status', 'E_recorded', 'E_best_inverted', 'inverted_atom', 'dE',
                                           'n_conf_recorded', 'n_conf_best_inv', 'n_conf_min_inv']).to_csv(out + '.partial', sep='\t', index=False)
    pd.DataFrame(res, columns=['qid', 'smiles', 'status', 'E_recorded', 'E_best_inverted', 'inverted_atom', 'dE',
                               'n_conf_recorded', 'n_conf_best_inv', 'n_conf_min_inv']).to_csv(out, sep='\t', index=False)
    print('done', flush=True)
