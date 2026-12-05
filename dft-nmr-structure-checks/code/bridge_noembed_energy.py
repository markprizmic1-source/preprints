"""Energies for records whose recorded configuration cannot be embedded by ETKDG.
Embeds without chirality enforcement from random coordinates (20 conformers), minimizes with MMFF94, and keeps
only minima whose 3D-perceived configuration equals the recorded one. dE is relative to the best single-bridgehead
inversion from bridge_refine.py. Usage: python3 bridge_noembed_energy.py REFINED_EMBFAIL.tsv OUT.tsv nproc"""
import sys, multiprocessing as mp
import pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem
RDLogger.DisableLog('rdApp.*')


def run(row):
    qid, smi, einv = row
    try:
        m = Chem.MolFromSmiles(smi)
        ref = Chem.CanonSmiles(smi)
        mh = Chem.AddHs(m)
        p = AllChem.ETKDGv3(); p.randomSeed = 99; p.useRandomCoords = True; p.enforceChirality = False
        p.maxIterations = 300; p.timeout = 20
        cids = list(AllChem.EmbedMultipleConfs(mh, 20, p))
        props = AllChem.MMFFGetMoleculeProperties(mh)
        best = None; nkept = 0
        for cid in cids:
            ff = AllChem.MMFFGetMoleculeForceField(mh, props, confId=cid)
            ff.Minimize(maxIts=10000)
            e = ff.CalcEnergy()
            m2 = Chem.Mol(mh, confId=cid)
            m3 = Chem.Mol(mh); m3.RemoveAllConformers(); m3.AddConformer(mh.GetConformer(cid), assignId=True)
            Chem.AssignStereochemistryFrom3D(m3)
            if Chem.CanonSmiles(Chem.MolToSmiles(Chem.RemoveHs(m3))) == ref:
                nkept += 1
                best = e if best is None else min(best, e)
        if best is None:
            return (qid, smi, 'configuration_not_retained', len(cids), 0, '', '')
        return (qid, smi, 'ok', len(cids), nkept, round(best, 2), round(best - einv, 2))
    except Exception as ex:
        return (qid, smi, 'error:' + type(ex).__name__, '', '', '', '')


if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], sep='\t')
    d = d[d.status == 'recorded_not_embeddable']
    rows = list(zip(d.qid, d.smiles, pd.to_numeric(d.E_best_inverted)))
    with mp.Pool(int(sys.argv[3])) as pool:
        res = pool.map(run, rows)
    out = pd.DataFrame(res, columns=['qid', 'smiles', 'status', 'n_embedded', 'n_config_kept', 'E_recorded', 'dE'])
    out.to_csv(sys.argv[2], sep='\t', index=False)
    print(out.status.value_counts().to_dict())
    ok = out[out.status == 'ok']
    print('ok', len(ok), 'dE>15', (pd.to_numeric(ok.dE) > 15).sum(), 'min dE', pd.to_numeric(ok.dE).min())
