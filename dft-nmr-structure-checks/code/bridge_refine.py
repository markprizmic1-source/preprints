"""Second pass for molecules flagged by bridge_screen.py (dE > threshold or recorded structure not embeddable).

Keeps only records in which every stereocentre of the bridged ring system is specified, then recomputes the MMFF94
energy of the recorded stereoisomer and of every single-bridgehead inversion with 6 conformers (15 s embedding limit). Usage: python3 bridge_refine.py SCREEN.tsv OUT.tsv [nproc] [threshold]"""
import sys, multiprocessing as mp
import pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem
from bridge_screen import bridgeheads

RDLogger.DisableLog('rdApp.*')
SPEC = (Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW)


def ring_system(m, seed_atoms):
    rings = [set(r) for r in m.GetRingInfo().AtomRings()]
    sys_atoms = set(seed_atoms)
    changed = True
    while changed:
        changed = False
        for r in rings:
            if len(r & sys_atoms) >= 2 and not r <= sys_atoms:
                sys_atoms |= r
                changed = True
    return sys_atoms


def emin(m, nconf=6, seed=7):
    mh = Chem.AddHs(m)
    p = AllChem.ETKDGv3()
    p.randomSeed = seed
    p.maxIterations = 150
    p.timeout = 15
    cids = AllChem.EmbedMultipleConfs(mh, nconf, p)
    if len(cids) == 0:
        p.useRandomCoords = True
        cids = AllChem.EmbedMultipleConfs(mh, nconf, p)
    if len(cids) == 0:
        return None
    props = AllChem.MMFFGetMoleculeProperties(mh)
    if props is None:
        return None
    E = []
    for cid in list(cids):
        try:
            ff = AllChem.MMFFGetMoleculeForceField(mh, props, confId=int(cid))
            ff.Minimize(maxIts=5000)
            E.append(ff.CalcEnergy())
        except Exception:
            pass
    return min(E) if E else None


def refine(row):
    try:
        return _refine(row)
    except Exception as ex:
        return (row[0], row[1], 'error:' + type(ex).__name__, '', '', '')


def _refine(row):
    qid, smi = row
    m = Chem.MolFromSmiles(smi)
    bh = bridgeheads(m)
    rs = ring_system(m, bh)
    centres = Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False)
    unspecified = [a for a, lab in centres if a in rs and lab == '?']
    if unspecified:
        return (qid, smi, 'partial_stereo', '', '', '')
    e0 = emin(m)
    best, besta = None, None
    for a in bh:
        if m.GetAtomWithIdx(a).GetChiralTag() not in SPEC:
            continue
        v = Chem.RWMol(m)
        at = v.GetAtomWithIdx(a)
        at.SetChiralTag(SPEC[1] if at.GetChiralTag() == SPEC[0] else SPEC[0])
        ev = emin(v.GetMol())
        if ev is not None and (best is None or ev < best):
            best, besta = ev, a
    if e0 is None:
        return (qid, smi, 'recorded_not_embeddable' if best is not None else 'neither_embeddable', '',
                '' if best is None else f'{best:.2f}', besta if besta is not None else '')
    if best is None:
        return (qid, smi, 'ok_no_inversion', f'{e0:.2f}', '', '')
    return (qid, smi, 'ok', f'{e0:.2f}', f'{best:.2f}', besta)


if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], sep='\t')
    thr = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
    dE = pd.to_numeric(d['dE_recorded_minus_best_inverted'], errors='coerce')
    sel = d[(dE > thr) | (d['status'] == 'embed_fail')]
    rows = list(zip(sel['qid'], sel['smiles']))
    print('refining', len(rows), flush=True)
    with mp.Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 2) as pool:
        out = []
        for i, r in enumerate(pool.imap_unordered(refine, rows, chunksize=1)):
            out.append(r)
            if i % 25 == 0:
                print(i, flush=True)
    pd.DataFrame(out, columns=['qid', 'smiles', 'status', 'E_recorded', 'E_best_inverted', 'inverted_atom']).to_csv(
        sys.argv[2], sep='\t', index=False)
