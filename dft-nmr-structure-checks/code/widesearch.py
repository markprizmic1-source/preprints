import json, numpy as np, warnings, sys; warnings.filterwarnings('ignore')
from rdkit import Chem
from rdkit.Chem import AllChem
from pipe import gfn2_opt
smi=sys.argv[1]
m=Chem.AddHs(Chem.MolFromSmiles(smi))
idx={a.GetAtomMapNum():a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()}
o8=[n.GetIdx() for n in m.GetAtomWithIdx(idx[8]).GetNeighbors() if n.GetSymbol()=='O'][0]
ps=AllChem.ETKDGv3(); ps.randomSeed=11; ps.pruneRmsThresh=0.1
ids=list(AllChem.EmbedMultipleConfs(m,300,ps)); AllChem.MMFFOptimizeMoleculeConfs(m,maxIters=5000)
def dih(X,a,b,c,d):
    b0=X[a]-X[b];b1=X[c]-X[b];b2=X[d]-X[c];b1=b1/np.linalg.norm(b1)
    v=b0-b0@b1*b1;w=b2-b2@b1*b1
    return np.degrees(np.arctan2(np.cross(b1,v)@w,v@w))
# cluster MMFF structures by ring-defining dihedrals to avoid redundant GFN2 opts
seen={};Z=[a.GetAtomicNum() for a in m.GetAtoms()]
for i in ids:
    X=m.GetConformer(i).GetPositions()
    key=tuple(int(round(dih(X,*q)/30)) for q in [(idx[5],idx[6],idx[7],idx[8]),(idx[7],idx[8],idx[9],idx[10]),(idx[2],idx[3],idx[4],idx[5]),(idx[3],idx[2],idx[10],idx[1])])
    if key not in seen: seen[key]=X
print('distinct ring shapes from MMFF:',len(seen))
res=[]
for k,X in seen.items():
    X2,e=gfn2_opt(Z,X); res.append((e,dih(X2,o8,idx[8],idx[7],idx[11])))
res.sort(); E0=res[0][0]; out=[]
for e,d in res:
    if any(abs(e-u[0])*627.5<0.05 for u in out): continue
    out.append((e,d))
for e,d in out:
    if (e-E0)*627.5<8: print('dE %.2f kcal/mol  O=C8-C7=C11 %.0f' % ((e-E0)*627.5,d))
