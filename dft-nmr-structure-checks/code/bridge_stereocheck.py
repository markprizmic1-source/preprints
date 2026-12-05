"""Check that MMFF94 minima keep the intended configuration: for each flagged record, embed 20 conformers of the
recorded stereoisomer and of its flagged inversion, minimize, and compare the 3D-perceived stereo of the lowest
minimum with the input. Usage: python3 bridge_stereocheck.py FLAGS.tsv OUT.tsv nproc"""
import sys, multiprocessing as mp
import pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem
RDLogger.DisableLog('rdApp.*')
SPEC = (Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW)

def lowest_kept(m):
    ref = Chem.CanonSmiles(Chem.MolToSmiles(m))
    mh = Chem.AddHs(m)
    p = AllChem.ETKDGv3(); p.randomSeed = 77; p.timeout = 15; p.maxIterations = 150
    cids = list(AllChem.EmbedMultipleConfs(mh, 20, p))
    if not cids:
        p.useRandomCoords = True
        cids = list(AllChem.EmbedMultipleConfs(mh, 20, p))
    if not cids:
        return None, None
    props = AllChem.MMFFGetMoleculeProperties(mh)
    best = None
    for cid in cids:
        try:
            ff = AllChem.MMFFGetMoleculeForceField(mh, props, confId=cid); ff.Minimize(maxIts=10000)
            e = ff.CalcEnergy()
        except Exception:
            continue
        if best is None or e < best[0]:
            best = (e, cid)
    if best is None:
        return None, None
    m3 = Chem.Mol(mh); m3.RemoveAllConformers(); m3.AddConformer(mh.GetConformer(best[1]), assignId=True)
    Chem.AssignStereochemistryFrom3D(m3)
    # compare tetrahedral carbon centres only (amine nitrogens invert freely)
    def cc(x):
        return sorted((a, l) for a, l in Chem.FindMolChiralCenters(Chem.RemoveHs(x), includeUnassigned=False, useLegacyImplementation=False)
                      if x.GetAtomWithIdx(a).GetSymbol() == 'C')
    return best[0], cc(m3) == cc(Chem.AddHs(m))

def run(row):
    qid, smi, ia = row
    m = Chem.MolFromSmiles(smi)
    v = Chem.RWMol(m); at = v.GetAtomWithIdx(int(ia))
    at.SetChiralTag(SPEC[1] if at.GetChiralTag() == SPEC[0] else SPEC[0])
    try:
        e0, k0 = lowest_kept(m); e1, k1 = lowest_kept(v.GetMol())
    except Exception as ex:
        return (qid, None, None, None, 'error')
    return (qid, k0, k1, None if e0 is None or e1 is None else round(e0 - e1, 2), 'ok')

if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], sep='\t')
    d = d[pd.to_numeric(d.inverted_atom, errors='coerce').notna()]
    with mp.Pool(int(sys.argv[3])) as pool:
        res = pool.map(run, list(zip(d.qid, d.smiles, d.inverted_atom)))
    out = pd.DataFrame(res, columns=['qid', 'recorded_kept', 'inverted_kept', 'dE_check', 'status'])
    out.to_csv(sys.argv[2], sep='\t', index=False)
    print(out[['recorded_kept', 'inverted_kept']].value_counts(dropna=False).to_dict())
