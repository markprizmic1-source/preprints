import itertools
from rdkit import Chem
from rdkit.Chem import AllChem
# fixed: C5H-C6H2-C7(=C11(C12)C13)-C8(=O)-C9H2-C10(C15); C2H2-C3H2 ; C4(OH)(C14) ; C1(=O)
free={1:2,2:1,3:1,4:2,5:2,10:2}
nodes=list(free)
pairs=[(a,b) for a,b in itertools.combinations(nodes,2)]
res=set()
for combo in itertools.combinations(pairs,5):
    deg={n:0 for n in nodes}
    for a,b in combo: deg[a]+=1; deg[b]+=1
    if deg!=free: continue
    if (2,3) in combo: continue  # would duplicate C2-C3 bond
    rw=Chem.RWMol()
    idx={}
    def add(sym,mp,h=None):
        a=Chem.Atom(sym); a.SetAtomMapNum(mp); i=rw.AddAtom(a); return i
    for m in range(1,16): idx[m]=add('C',m)
    o1=add('O',0);o8=add('O',0);o4=add('O',0)
    B=Chem.BondType
    idx['O1']=o1; idx['O8']=o8; idx['O4']=o4
    for a,b,t in [(1,'O1',2),(8,'O8',2),(4,'O4',1),(5,6,1),(6,7,1),(7,11,2),(11,12,1),(11,13,1),(7,8,1),(8,9,1),(9,10,1),(10,15,1),(2,3,1),(4,14,1)]:
        rw.AddBond(idx[a], idx[b], B.DOUBLE if t==2 else B.SINGLE)
    for a,b in combo: rw.AddBond(idx[a],idx[b],B.SINGLE)
    m=rw.GetMol()
    try: Chem.SanitizeMol(m)
    except Exception: continue
    if len(Chem.GetMolFrags(m))>1: continue
    ri=m.GetRingInfo(); sizes=sorted(len(r) for r in ri.AtomRings())
    if min(sizes)<4: continue
    s=Chem.MolToSmiles(m)
    plain=Chem.MolFromSmiles(s); [a.SetAtomMapNum(0) for a in plain.GetAtoms()]
    res.add((Chem.MolToSmiles(plain),s,str(sizes),str(sorted(combo))))
for p,s,sz,c in sorted(res): print(sz,c,'\n   ',s)
print(len(res))
