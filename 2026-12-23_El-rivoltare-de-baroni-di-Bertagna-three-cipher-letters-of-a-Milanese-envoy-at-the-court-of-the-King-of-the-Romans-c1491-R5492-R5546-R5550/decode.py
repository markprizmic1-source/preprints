#!/usr/bin/env python3
"""Print the letters the key gives for every line of transcription.tsv (nulls dropped, word signs in capitals)."""
import json, csv, collections
K = json.load(open('key.json'))
tr = collections.OrderedDict()
for r in csv.DictReader(open('transcription.tsv'), delimiter='\t'):
    tr.setdefault((r['record'], r['line']), []).append(r['sign'])
for (rec, line), signs in tr.items():
    vals = [K['over'].get(rec, {}).get(s, K['base'].get(s, '?')) for s in signs]
    print(rec, line, ''.join(v.upper() if len(v) > 1 else v for v in vals))
