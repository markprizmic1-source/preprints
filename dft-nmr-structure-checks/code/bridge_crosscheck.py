"""Cross-check confirmed bridgehead flags against PubChem and the LOTUS literature reference.

For each flagged record: (1) does PubChem hold the same stereoisomer (full InChIKey)? (2) which stereoisomers of the
same connectivity does PubChem hold, and is any of them free of the flag (recorded energy within 10 kcal/mol of its
best single-bridgehead inversion)? (3) the reference that LOTUS cites (Wikidata P703 'stated in', with DOI).
Usage: python3 bridge_crosscheck.py REFINED.tsv OUT.tsv [min_dE]"""
import sys, json, time, urllib.request, urllib.parse
import pandas as pd
from rdkit import Chem, RDLogger
from bridge_refine import emin

RDLogger.DisableLog('rdApp.*')
UA = {'User-Agent': 'np-stereo-screen/0.1'}


def get_json(url, tries=3):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(2 + 3 * i)
        except Exception:
            time.sleep(2 + 3 * i)
    return None


def nspec(smi):
    m = Chem.MolFromSmiles(smi)
    return sum(1 for _, lab in Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False) if lab != '?')


def pubchem(smi):
    key = Chem.MolToInchiKey(Chem.MolFromSmiles(smi))
    B = 'https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/'
    same = get_json(B + f'inchikey/{key}/cids/JSON')
    same = [] if not same else same.get('IdentifierList', {}).get('CID', [])
    conn = get_json(B + 'fastidentity/smiles/' + urllib.parse.quote(smi, safe='') + '/cids/JSON?identity_type=same_connectivity')
    cids = [] if not conn else conn.get('IdentifierList', {}).get('CID', [])
    if not cids and same:
        # fall back to a connectivity search from the matching CID (the SMILES query fails for some records)
        conn = get_json(B + f'fastidentity/cid/{same[0]}/cids/JSON?identity_type=same_connectivity')
        cids = [] if not conn else conn.get('IdentifierList', {}).get('CID', [])
    cids = cids[:40]
    props = []
    if cids:
        p = get_json(B + 'cid/' + ','.join(map(str, cids)) + '/property/SMILES,InChIKey/JSON')
        props = [] if not p else p.get('PropertyTable', {}).get('Properties', [])
    time.sleep(0.3)
    return key, [{'CID': c} for c in same], props


def ref(qid):
    e = get_json(f'https://www.wikidata.org/wiki/Special:EntityData/{qid}.json')
    if not e:
        return '', ''
    e = e['entities'][qid]
    name = e.get('labels', {}).get('en', {}).get('value', '')
    items = {s['datavalue']['value']['id'] for st in e['claims'].get('P703', []) for r in st.get('references', [])
             for s in r['snaks'].get('P248', []) if 'datavalue' in s}
    dois = []
    for it in sorted(items)[:3]:
        r = get_json(f'https://www.wikidata.org/wiki/Special:EntityData/{it}.json')
        if r:
            d = r['entities'][it]['claims'].get('P356', [])
            if d:
                dois.append(d[0]['mainsnak']['datavalue']['value'])
    return name, ';'.join(dois)


if __name__ == '__main__':
    d = pd.read_csv(sys.argv[1], sep='\t')
    thr = float(sys.argv[3]) if len(sys.argv) > 3 else 15.0
    d['dE'] = pd.to_numeric(d['E_recorded'], errors='coerce') - pd.to_numeric(d['E_best_inverted'], errors='coerce')
    flag = d[(d['dE'] > thr) | (d['status'] == 'recorded_not_embeddable')]
    out = []
    for _, r in flag.iterrows():
        key, same, conn = pubchem(r.smiles)
        # MMFF94 energies of stereoisomers share one zero, so each stored isomer is compared directly with the
        # flagged record's best single-bridgehead inversion (E_best_inverted); feasible = within 10 kcal/mol.
        ntag = nspec(r.smiles)
        alt = []
        for p in conn[:25]:
            s = p.get('SMILES') or p.get('IsomericSMILES')
            if not s or nspec(s) < ntag or Chem.MolToInchiKey(Chem.MolFromSmiles(s)) == key:
                continue
            e = emin(Chem.MolFromSmiles(s), nconf=10)
            if e is not None:
                alt.append((p['CID'], e - float(r.E_best_inverted)))
        feasible = [c for c, x in alt if x <= 10]
        name, dois = ref(r.qid)
        out.append(dict(qid=r.qid, name=name, smiles=r.smiles, status=r.status, dE=r.dE, inchikey=key,
                        pubchem_same_stereo=';'.join(str(p['CID']) for p in same),
                        pubchem_n_connectivity=len(conn), pubchem_feasible_isomers=';'.join(map(str, feasible)),
                        lotus_ref_doi=dois))
        print(r.qid, name, round(r.dE, 1) if r.dE == r.dE else r.status, len(same), len(feasible), dois, flush=True)
    pd.DataFrame(out).to_csv(sys.argv[2], sep='\t', index=False)
