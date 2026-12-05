"""Screen natural-product records for geometrically implausible bridgehead configurations.

For each molecule with stereo-defined bridgehead atoms in a bridged ring system, compare the MMFF94 energy of the
recorded stereoisomer with that of each single-bridgehead-inverted variant. A recorded configuration that lies far
above an inverted variant (or cannot be embedded in 3D while the variant can) is flagged as a likely in/out
(strained) bridgehead assignment, the error type found for phaeocauline H.

Usage: python3 bridge_screen.py INPUT.tsv OUTPUT.tsv [nproc] [nconf]
INPUT: id<TAB>isomeric SMILES.  OUTPUT: one row per screened molecule."""
import sys, multiprocessing as mp
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem

RDLogger.DisableLog('rdApp.*')
NCONF = 1
MAXHEAVY = 40


def prefilter(item):
    try:
        m = Chem.MolFromSmiles(item[1])
        if m is None or m.GetNumHeavyAtoms() > MAXHEAVY:
            return False
        return any(m.GetAtomWithIdx(a).GetChiralTag() in (Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW) for a in bridgeheads(m))
    except Exception:
        return False


def bridgeheads(m):
    """Bridgehead atoms: endpoints of the shared path of two SSSR rings that share >= 3 atoms."""
    rings = [set(r) for r in m.GetRingInfo().AtomRings()]
    out = set()
    for i in range(len(rings)):
        for j in range(i + 1, len(rings)):
            sh = rings[i] & rings[j]
            if len(sh) < 3:
                continue
            uni = rings[i] | rings[j]
            for a in sh:
                nb = [n.GetIdx() for n in m.GetAtomWithIdx(a).GetNeighbors() if n.GetIdx() in uni]
                if any(n not in sh for n in nb) and sum(1 for n in nb if n in uni) >= 3:
                    out.add(a)
    return sorted(out)


def emin(m, nconf, seed=11):
    mh = Chem.AddHs(m)
    p = AllChem.ETKDGv3()
    p.randomSeed = seed
    p.maxIterations = 60
    try:
        p.timeout = 4
    except Exception:
        pass
    cids = AllChem.EmbedMultipleConfs(mh, nconf, p)
    if len(cids) == 0:
        return None
    if not AllChem.MMFFHasAllMoleculeParams(mh):
        return 'noparam'
    res = AllChem.MMFFOptimizeMoleculeConfs(mh, maxIters=2000)
    E = [e for conv, e in res if conv in (0, 1)]
    return min(E) if E else None


def screen(item):
    qid, smi = item
    try:
        m = Chem.MolFromSmiles(smi)
        if m is None or m.GetNumHeavyAtoms() > MAXHEAVY:
            return None
        bh = bridgeheads(m)
        if not bh:
            return None
        spec = [a for a in bh if m.GetAtomWithIdx(a).GetChiralTag() in
                (Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW)]
        if not spec:
            return None
        e0 = emin(m, NCONF)
        if e0 == 'noparam':
            return (qid, smi, len(spec), 'noparam', '', '')
        best, besta = None, None
        for a in spec:
            v = Chem.RWMol(m)
            at = v.GetAtomWithIdx(a)
            at.SetChiralTag(Chem.ChiralType.CHI_TETRAHEDRAL_CCW if at.GetChiralTag() == Chem.ChiralType.CHI_TETRAHEDRAL_CW
                            else Chem.ChiralType.CHI_TETRAHEDRAL_CW)
            ev = emin(v.GetMol(), NCONF)
            if isinstance(ev, float) and (best is None or ev < best):
                best, besta = ev, a
        e0s = '' if e0 is None else f'{e0:.2f}'
        bs = '' if best is None else f'{best:.2f}'
        d = '' if (e0 is None or best is None) else f'{e0 - best:.2f}'
        status = 'embed_fail' if e0 is None and best is not None else 'ok'
        return (qid, smi, len(spec), status, d, f'{besta}' if besta is not None else '')
    except Exception as ex:
        return (qid, smi, -1, 'error:' + type(ex).__name__, '', '')


if __name__ == '__main__':
    inp, outp = sys.argv[1], sys.argv[2]
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    NCONF = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    items = [l.rstrip('\n').split('\t') for l in open(inp) if '\t' in l]
    with mp.Pool(nproc) as pool:
        keep = pool.map(prefilter, items, chunksize=500)
    items = [it for it, k in zip(items, keep) if k]
    print('to screen:', len(items), flush=True)
    with mp.Pool(nproc, initializer=globals().update, initargs=({'NCONF': NCONF},)) as pool, open(outp, 'w') as f:
        f.write('qid\tsmiles\tn_stereo_bridgeheads\tstatus\tdE_recorded_minus_best_inverted\tinverted_atom\n')
        n = 0
        for r in pool.imap_unordered(screen, items, chunksize=50):
            n += 1
            if r:
                f.write('\t'.join(str(x) for x in r) + '\n')
            if n % 500 == 0:
                print(n, flush=True)
                f.flush()
