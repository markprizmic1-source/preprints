#!/usr/bin/env python3
"""Decode a transcription with the key table: python3 decode.py key.tsv R5510_transcription.txt
Prints each line with one value per sign and no language model, then the counts."""
import sys, re, collections
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        p = l.rstrip('\n').split('\t'); key[p[0]] = p[1]
tot = collections.Counter(); used = collections.Counter(); groups = 0
for l in open(sys.argv[2], encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    lab, body = l.rstrip('\n').split('\t')
    out = []
    for part in re.split(r'(\[[^\]]*\]|\{[^}]*\})', body):
        if part.startswith('['): out.append(part); tot['clear passages'] += 1; continue
        if part.startswith('{'): out.append('{…}'); tot['struck passages'] += 1; continue
        for grp in part.split('/'):
            w = ''; n = 0
            for t in grp.split():
                if t == '.': w += '.'; continue
                if t == 'HY': w += '-'; tot['line-end hyphens'] += 1; continue
                d = t.endswith('?'); b = t.rstrip('?')
                tot['signs'] += 1; n += 1; used[b] += 1
                if d: tot['doubtful signs'] += 1
                v = key.get(b)
                if v is None or v == '': w += '?'; tot['signs without a value'] += 1
                elif v.startswith('['): w += v; tot['word signs'] += 1
                else: w += v + ('?' if d else ''); tot['letter signs'] += 1
            if n: groups += 1; out.append(w)
    print(lab, ' '.join(out))
print(); print('groups', groups)
for k, v in tot.items(): print(k, v)
print('sign types', len(used))
