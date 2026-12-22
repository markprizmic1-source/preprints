#!/usr/bin/env python3
"""Decode the R5580 sign transcription with the key table (key_v2.tsv). Usage: python3 decode.py ct_v2.txt key_v2.tsv"""
import sys
ct, keyf = sys.argv[1], sys.argv[2]
key = {}
for ln in open(keyf, encoding='utf-8'):
    if ln.startswith('label'):
        continue
    p = ln.rstrip('\n').split('\t')
    key[p[0]] = p[1]
for ln in open(ct, encoding='utf-8'):
    if not ln.startswith('L'):
        continue
    lab, *toks = ln.split()
    out = []
    for t in toks:
        v = key.get(t, '[' + t + ']')
        if v == '?':
            v = '[' + t + ']'
        elif v == '-':
            v = ''
        elif v == 'et':
            v = ' et '
        elif v == 'u/v':
            v = 'u'
        out.append(v)
    print(lab, ''.join(out))
