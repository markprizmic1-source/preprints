"""Convergence pass: recompute E(recorded) and E(every single-bridgehead inversion) with 40 more MMFF94 conformers
(new seed) for every record refined before, and take the minimum over old and new sampling for each stereoisomer.
Records previously excluded only because a nitrogen bridgehead was perceived as unspecified are included, with
nitrogen centres ignored (they invert freely or are fixed by the ring system).
Usage: python3 bridge_converge.py OUT.tsv nproc REFINED.tsv [REFINED2.tsv ...]"""
import sys, multiprocessing as mp
import pandas as pd
from rdkit import Chem, RDLogger
from bridge_screen import bridgeheads
from bridge_refine import ring_system, emin, SPEC

RDLogger.DisableLog('rdApp.*')
NCONF, SEED = 40, 4242


def run(row):
    qid, smi, status, e_rec_old, e_inv_old = row
    try:
        m = Chem.MolFromSmiles(smi)
        bh = bridgeheads(m)
        rs = ring_system(m, bh)
        centres = Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False)
        unspec = [a for a, lab in centres if a in rs and lab == '?' and m.GetAtomWithIdx(a).GetSymbol() != 'N']
        if unspec:
            return (qid, smi, 'partial_stereo', '', '', '', '')
        e0 = emin(m, NCONF, SEED)
        cand = [x for x in (e0, e_rec_old) if x is not None]
        e0 = min(cand) if cand else None
        best, besta = None, None
        for a in bh:
            at0 = m.GetAtomWithIdx(a)
            if at0.GetChiralTag() not in SPEC or at0.GetSymbol() == 'N':
                continue
            v = Chem.RWMol(m)
            at = v.GetAtomWithIdx(a)
            at.SetChiralTag(SPEC[1] if at.GetChiralTag() == SPEC[0] else SPEC[0])
            ev = emin(v.GetMol(), NCONF, SEED)
            if ev is not None and (best is None or ev < best):
                best, besta = ev, a
        if e_inv_old is not None:
            best = e_inv_old if best is None else min(best, e_inv_old)
        if e0 is None:
            return (qid, smi, 'recorded_not_embeddable', '', '' if best is None else round(best, 2), besta, '')
        if best is None:
            return (qid, smi, 'no_embeddable_inversion', round(e0, 2), '', '', '')
        return (qid, smi, 'ok', round(e0, 2), round(best, 2), besta, round(e0 - best, 2))
    except Exception as ex:
        return (qid, smi, 'error:' + type(ex).__name__, '', '', '', '')


if __name__ == '__main__':
    out, nproc = sys.argv[1], int(sys.argv[2])
    rows = []
    for f in sys.argv[3:]:
        d = pd.read_csv(f, sep='\t')
        d = d[d.status.isin(['ok', 'partial_stereo'])]
        for _, r in d.iterrows():
            eo = pd.to_numeric(r.get('E_recorded'), errors='coerce')
            ei = pd.to_numeric(r.get('E_best_inverted'), errors='coerce')
            rows.append((r.qid, r.smiles, r.status, None if pd.isna(eo) else float(eo), None if pd.isna(ei) else float(ei)))
    print('records', len(rows), flush=True)
    res = []
    with mp.Pool(nproc) as pool:
        for i, x in enumerate(pool.imap_unordered(run, rows)):
            res.append(x)
            if i % 20 == 0:
                print(i, flush=True)
    pd.DataFrame(res, columns=['qid', 'smiles', 'status', 'E_recorded', 'E_best_inverted', 'inverted_atom', 'dE']).to_csv(out, sep='\t', index=False)
    print('done', flush=True)
