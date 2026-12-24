#!/usr/bin/env python3
"""Recount the numbers of the paper from transcription.tsv, key.json and reading.txt."""
import json, csv, collections, sys
K = json.load(open('key.json'))
tr = collections.OrderedDict()
for r in csv.DictReader(open('transcription.tsv'), delimiter='\t'):
    tr.setdefault((r['record'], r['line']), []).append(r['sign'])
def val(rec, s):
    return K['over'].get(rec, {}).get(s, K['base'].get(s, '?'))
reading = {}
for l in open('reading.txt'):
    if l.startswith('#') or not l.strip(): continue
    rec, line, text = l.rstrip('\n').split(' ', 2)
    reading[(rec, line)] = text
tot = collections.Counter(); nul = collections.Counter(); unread = collections.Counter(); noval = collections.Counter(); slip = collections.Counter()
ok = True
for (rec, line), signs in tr.items():
    vals = [val(rec, s) for s in signs]
    dec = ''.join(v.upper() if len(v) > 1 else v for v in vals)
    text = reading[(rec, line)]
    flat = text.replace(' ', '').replace('{', '').replace('}', '').replace('[', '').replace(']', '').replace('v', 'u')  # the cipher has one sign for u and v
    if flat != dec:
        ok = False; print('MISMATCH', rec, line, '\n  ', dec, '\n  ', flat)
        continue
    # walk the reading, mark each value-bearing sign as inside or outside braces
    stream = []
    inb = False
    for c in text:
        if c == '{': inb = 1
        elif c == '[': inb = 2
        elif c in '}]': inb = 0
        elif c != ' ': stream.append(inb)
    i = 0
    for s, v in zip(signs, vals):
        tot[rec] += 1
        if v == '': nul[rec] += 1; continue
        if stream[i] == 1: unread[rec] += 1
        if stream[i] == 2: slip[rec] += 1
        if v == '?': noval[rec] += 1
        i += len(v)
print('decode equals reading on every line:', ok)
T = N = U = S = 0
for rec in ['R5550', 'R5546', 'R5492']:
    lett = tot[rec] - nul[rec]; rd = lett - unread[rec]
    print(f"{rec}: signs {tot[rec]}, nulls {nul[rec]}, value-bearing {lett}, in read words {rd} ({100*rd/lett:.1f}%), of these slips {slip[rec]} (strict {100*(rd-slip[rec])/lett:.1f}%), unread {unread[rec]}, without value {noval[rec]}")
    T += tot[rec]; N += nul[rec]; U += unread[rec]; S += slip[rec]
L = T - N
print(f"all: signs {T}, nulls {N}, value-bearing {L}, in read words {L-U} ({100*(L-U)/L:.1f}%), of these slips {S} (strict {100*(L-U-S)/L:.1f}%), unread {U}")
types = set(s for v in tr.values() for s in v)
print('sign forms:', len(types), '| lines:', len(tr))
cor = list(csv.DictReader(open('corrections.tsv'), delimiter='\t'))
print('corrected labels:', len(cor), '| from the image:', sum(c['basis']=='image' for c in cor), '| from the sense only:', sum(c['basis']=='sense' for c in cor))
sys.exit(0 if ok else 1)
