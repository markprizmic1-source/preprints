#!/usr/bin/env python3
"""Recount the numbers of the paper from transcription.txt, key.json and reading.txt."""
import json, re, collections, sys
K = json.load(open('key.json'))
tr = collections.OrderedDict()
for l in open('transcription.txt'):
    if l.startswith('#') or not l.strip(): continue
    ln, body = l.rstrip('\n').split(' ', 1)
    tr[ln] = [t for p in re.split(r'\{[^}]*\}', body) for t in p.split()]
clear = sum(len(re.findall(r'\{[^}]*\}', l)) for l in open('transcription.txt') if not l.startswith('#'))
reading = {}
for l in open('reading.txt'):
    if l.startswith('#') or not l.strip(): continue
    ln, text = l.rstrip('\n').split(' ', 1)
    reading[ln] = re.sub(r'\{[^}]*\}', ' ', text)
tot = nul = unread = slip = noval = 0; ok = True
for ln, signs in tr.items():
    vals = [K.get(s, '?') for s in signs]
    dec = ''.join(v.upper() if v in ('PER', 'PAPA') else v for v in vals)
    text = reading[ln]
    flat = re.sub(r'[ <>\[\]]', '', text).replace('v', 'u')   # one sign for u and v
    if flat != dec:
        ok = False; print('MISMATCH', ln, '\n  ', dec, '\n  ', flat); continue
    stream = []; st = 0
    for c in text:
        if c == '<': st = 1
        elif c == '[': st = 2
        elif c in '>]': st = 0
        elif c != ' ': stream.append(st)
    i = 0
    for s, v in zip(signs, vals):
        tot += 1
        if v == '': nul += 1; continue
        if stream[i] == 1: unread += 1
        if stream[i] == 2: slip += 1
        if v == '?': noval += 1
        i += len(v)
print('decode equals reading on every line:', ok)
L = tot - nul
print(f"signs {tot}, nulls {nul}, value-bearing {L}, in read words {L-unread} ({100*(L-unread)/L:.1f}%), of these slips {slip} (strict {100*(L-unread-slip)/L:.1f}%), unread {unread}, without value {noval}")
forms = set(s for v in tr.values() for s in v)
print('sign forms:', len(forms), '| with a value:', sum(1 for f in forms if K.get(f, '?') not in ('?',)), '| lines:', len(tr), '| clear passages:', clear)
sys.exit(0 if ok else 1)
