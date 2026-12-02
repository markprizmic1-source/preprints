import json, subprocess, numpy as np, warnings; warnings.filterwarnings('ignore')
from rdkit import Chem, RDLogger; RDLogger.DisableLog('rdApp.*')
from rdkit.Chem import AllChem
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers, StereoEnumerationOptions
from pipe import gfn2_opt
out = subprocess.run(['python3', 'enum_skel.py'], capture_output=True, text=True).stdout.split('\n')
smis = [l.strip() for l in out if l.startswith('    ')]
# unique skeletons (ignore C2/C3 label swap)
seen = {}; 
for s in smis:
    m = Chem.MolFromSmiles(s); p = Chem.Mol(m); [a.SetAtomMapNum(0) for a in p.GetAtoms()]
    seen.setdefault(Chem.MolToSmiles(p), s)
def dih(X, a, b, c, d):
    b0 = X[a]-X[b]; b1 = X[c]-X[b]; b2 = X[d]-X[c]; b1 = b1/np.linalg.norm(b1); v = b0-b0@b1*b1; w = b2-b2@b1*b1
    return abs(np.degrees(np.arctan2(np.cross(b1, v)@w, v@w)))
res = []
for k, (plain, s) in enumerate(seen.items()):
    mols = list(EnumerateStereoisomers(Chem.MolFromSmiles(s), options=StereoEnumerationOptions(unique=True)))
    done = set()
    for m in mols:
        mm = Chem.Mol(m); [a.SetAtomMapNum(0) for a in mm.GetAtoms()]; c = Chem.MolToSmiles(mm)
        en = Chem.MolToSmiles(Chem.MolFromSmiles(c.replace('@@', '!').replace('@', '@@').replace('!', '@')))
        if en in done: continue
        done.add(c)
        h = Chem.AddHs(m); ps = AllChem.ETKDGv3(); ps.randomSeed = 3
        ids = list(AllChem.EmbedMultipleConfs(h, 20, ps))
        if not ids: continue
        r = AllChem.MMFFOptimizeMoleculeConfs(h, maxIters=3000); E = np.array([e for _, e in r]); order = np.argsort(E)[:4]
        idx = {a.GetAtomMapNum(): a.GetIdx() for a in h.GetAtoms() if a.GetAtomMapNum()}
        o8 = [n.GetIdx() for n in h.GetAtomWithIdx(idx[8]).GetNeighbors() if n.GetSymbol() == 'O'][0]
        Z = [a.GetAtomicNum() for a in h.GetAtoms()]; best = None
        for i in order:
            X, e = gfn2_opt(Z, h.GetConformer(int(ids[i])).GetPositions())
            d = dih(X, o8, idx[8], idx[7], idx[11]); d = min(d, 180 - d)
            if best is None or e < best[0]: best = (e, d)
        Chem.AssignCIPLabels(m)
        lab = '_'.join(f"{a.GetAtomMapNum()}{a.GetProp('_CIPCode')}" for a in sorted(m.GetAtoms(), key=lambda a: a.GetAtomMapNum()) if a.HasProp('_CIPCode'))
        res.append({'skel': k, 'smiles': Chem.MolToSmiles(m), 'label': lab, 'e': best[0], 'twist': best[1]})
        print(k, lab, 'twist %.0f' % best[1], flush=True)
json.dump(res, open('screen_geo.json', 'w'), indent=1)
