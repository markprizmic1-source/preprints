"""Transcribe Figure 1 of Liu et al. (ACS Omega 2026, 11, 42826) for phaeocauline H into a molfile with its 2D layout
and stereobonds, let RDKit derive CIP labels, and test all four hash/wedge markings of the two bridgehead-C1 bonds.
Coordinates are pixel positions read off the published figure (approximate; only the layout matters).
Run from a folder containing job_bicLE.json."""
import json, itertools
from rdkit import Chem
from rdkit.Chem import AllChem, rdCIPLabeler

P = {'C1': (215, 278), 'O1': (255, 282), 'C2': (148, 238), 'C3': (127, 278), 'C4': (150, 318), 'C5': (196, 318),
     'C6': (240, 335), 'C7': (275, 300), 'C8': (285, 238), 'O8': (312, 225), 'C9': (240, 213), 'C10': (195, 238),
     'C11': (322, 318), 'C12': (330, 360), 'C13': (357, 276), 'C14': (158, 375), 'O4': (100, 340), 'C15': (185, 185)}
names = list(P)
idx = {n: i for i, n in enumerate(names)}
# (begin, end, order, stereo): stereo 1 = wedge, 6 = hash, 0 = plain; as drawn in the paper
BONDS = [('C10', 'C1', 1, 6), ('C5', 'C1', 1, 6), ('C1', 'O1', 2, 0), ('C10', 'C2', 1, 0), ('C2', 'C3', 1, 0),
         ('C3', 'C4', 1, 0), ('C4', 'C5', 1, 0), ('C5', 'C6', 1, 0), ('C6', 'C7', 1, 0), ('C7', 'C8', 1, 0),
         ('C8', 'O8', 2, 0), ('C8', 'C9', 1, 0), ('C9', 'C10', 1, 0), ('C10', 'C15', 1, 0), ('C7', 'C11', 2, 0),
         ('C11', 'C12', 1, 0), ('C11', 'C13', 1, 0), ('C4', 'O4', 1, 0), ('C4', 'C14', 1, 1)]


def molblock(s10, s5):
    L = ['', '  fig1', '', f'{len(names):3d}{len(BONDS):3d}  0  0  0  0  0  0  0  0999 V2000']
    for n in names:
        x, y = P[n]
        L.append(f'{x / 40:10.4f}{-y / 40:10.4f}{0:10.4f} {n[0]:<3} 0  0  0  0  0  0  0  0  0  0  0  0')
    for a, b, o, s in BONDS:
        if (a, b) == ('C10', 'C1'):
            s = s10
        if (a, b) == ('C5', 'C1'):
            s = s5
        L.append(f'{idx[a] + 1:3d}{idx[b] + 1:3d}{o:3d}{s:3d}')
    return '\n'.join(L + ['M  END'])


def canon(smi):
    m = Chem.MolFromSmiles(smi)
    for a in m.GetAtoms():
        a.SetAtomMapNum(0)
    return Chem.MolToSmiles(m)


def mirror(smi):
    return canon(smi).replace('@@', '!').replace('@', '@@').replace('!', '@')


def mmff_min(smi, n=30):
    mh = Chem.AddHs(Chem.MolFromSmiles(smi))
    AllChem.EmbedMultipleConfs(mh, n, randomSeed=7)
    return min(e for _, e in AllChem.MMFFOptimizeMoleculeConfs(mh, maxIters=5000))


J = json.load(open('job_bicLE.json'))
ref = {}
for k, v in J['isomers'].items():
    s = v if isinstance(v, str) else v['smiles']
    ref['A' if '_A_' in k else 'B'] = canon(s)
known = {ref['A']: 'A', ref['B']: 'B', canon(mirror(ref['A'])): 'ent-A', canon(mirror(ref['B'])): 'ent-B'}
lab = {6: 'hash', 1: 'wedge'}
for s10, s5 in itertools.product([6, 1], [6, 1]):
    m = Chem.MolFromMolBlock(molblock(s10, s5))
    rdCIPLabeler.AssignCIPLabels(m)
    cip = {names[a.GetIdx()]: a.GetProp('_CIPCode') for a in m.GetAtoms() if a.HasProp('_CIPCode')}
    smi = Chem.MolToSmiles(m)
    tag = ' (as published)' if (s10, s5) == (6, 6) else ''
    print(f'C10-C1 {lab[s10]:5s} C5-C1 {lab[s5]:5s}{tag}: C4 {cip["C4"]} C5 {cip["C5"]} C10 {cip["C10"]}; '
          f'{known.get(smi, "strained bridgehead isomer")}; MMFF94 min {mmff_min(smi):.1f} kcal/mol')
for k in ('A', 'B'):
    print(f'reference {k}: MMFF94 min {mmff_min(ref[k]):.1f} kcal/mol')
