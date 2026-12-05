"""Hard embedding retry for records whose recorded configuration could not be embedded.
One conformer, ETKDGv3 with random coordinates, 2000 iterations, 60 s limit, three seeds.
Usage: python3 bridge_hardembed.py REFINED_EMBFAIL.tsv OUT.tsv nsample"""
import sys, multiprocessing as mp
import pandas as pd
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem
RDLogger.DisableLog('rdApp.*')

def tryembed(row):
    qid, smi = row
    mh = Chem.AddHs(Chem.MolFromSmiles(smi))
    for seed in (1, 2, 3):
        p = AllChem.ETKDGv3(); p.randomSeed = seed; p.useRandomCoords = True
        p.maxIterations = 2000; p.timeout = 60
        if AllChem.EmbedMolecule(mh, p) == 0:
            return qid, True
    return qid, False

if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], sep='\t')
    d = d[d.status == 'recorded_not_embeddable'].sample(n=int(sys.argv[3]), random_state=0)
    with mp.Pool(2) as pool:
        res = pool.map(tryembed, list(zip(d.qid, d.smiles)))
    pd.DataFrame(res, columns=['qid', 'embedded']).to_csv(sys.argv[2], sep='\t', index=False)
    print(sum(e for _, e in res), 'of', len(res), 'embedded on hard retry')
