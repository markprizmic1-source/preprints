"""Family-matched controls named before running (v7 revision, in response to review): PubChem stereo SMILES by name for
pyrrolizidine macrocycles, Illicium seco-prezizaanes, limonoids, physalins and a bromophycolide. Writes
data/screen/v7/controls2_in.tsv (qid = name|CID, smiles)."""
import json, urllib.request, urllib.parse, sys
names = ["senecionine", "retrorsine", "monocrotaline", "seneciphylline", "jacobine", "integerrimine", "usaramine",
         "jiadifenolide", "majucin", "merrilactone A", "limonin", "nomilin", "physalin B", "physalin D", "bromophycolide A"]
rows = []
for n in names:
    try:
        u = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/" + urllib.parse.quote(n) + "/property/IsomericSMILES,SMILES/JSON"
        p = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'np-stereo-screen/0.1'}), timeout=30))['PropertyTable']['Properties'][0]
        rows.append((n.replace(' ', '_') + '|' + str(p['CID']), p.get('IsomericSMILES') or p.get('SMILES')))
    except Exception as e:
        print('fail', n, e, file=sys.stderr)
with open('../data/screen/v7/controls2_in.tsv', 'w') as f:
    f.write('qid\tsmiles\n'); [f.write(f'{q}\t{s}\n') for q, s in rows]
print(len(rows))
