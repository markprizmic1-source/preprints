#!/usr/bin/env python3
"""Decode the R5558 transcription with key_v2.tsv. Usage: python3 decode.py ct_v2.txt key_v2.tsv"""
import sys
key = {}
for ln in open(sys.argv[2], encoding='utf-8'):
    if ln.startswith('label'):
        continue
    p = ln.rstrip('\n').split('\t')
    key[p[0]] = p[1]
for ln in open(sys.argv[1], encoding='utf-8'):
    if not ln.startswith('L'):
        continue
    lab, rest = ln.split(' ', 1)
    words = []
    for w in rest.strip().split(' / '):
        out = ''
        for t in w.split():
            v = key.get(t, '?')
            v = {'u/v': 'u', 's/e': 's', 'e?': 'e', 'o?': 'o', '-': ''}.get(v, v)
            out += '[' + t + ']' if v == '?' else v
        words.append(out)
    print(lab, ' '.join(words))
