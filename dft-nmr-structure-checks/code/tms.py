import json, numpy as np, warnings; warnings.filterwarnings('ignore')
from rdkit import Chem
from rdkit.Chem import AllChem
from pyscf import gto, dft
from pyscf.prop import nmr
from pyscf.data.elements import ELEMENTS
from pipe import gfn2_opt
m=Chem.AddHs(Chem.MolFromSmiles('C[Si](C)(C)C')); AllChem.EmbedMolecule(m,randomSeed=1); AllChem.MMFFOptimizeMolecule(m)
Z=[a.GetAtomicNum() for a in m.GetAtoms()]; X,_=gfn2_opt(Z,m.GetConformer().GetPositions())
out={}
for xc in ('pbe','b3lyp'):
    mol=gto.M(atom=[(ELEMENTS[z],tuple(p)) for z,p in zip(Z,X)],basis='6-31g*',verbose=0)
    mf=dft.RKS(mol).density_fit(); mf.xc=xc; mf.kernel(); s=nmr.RKS(mf).kernel()
    iso=[float(np.trace(x)/3) for x in s]
    out[xc]={'C':float(np.mean([v for z,v in zip(Z,iso) if z==6])),'H':float(np.mean([v for z,v in zip(Z,iso) if z==1]))}
    print(xc,out[xc],flush=True)
json.dump(out,open('tms_ref.json','w'),indent=1)
