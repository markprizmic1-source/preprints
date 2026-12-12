#!/usr/bin/env python3
"""Decode a token file of the Balbases to Fuenmayor letters with the public rebuilt key plus key_added_here.tsv.
Usage: python3 -I fm_decode.py <token file> [--words]
Prints, per cipher line, token=value pairs and the joined syllable stream. Groups without a value print as [token]."""
import json, sys, re, os
here = os.path.dirname(os.path.abspath(__file__))
base = os.path.dirname(here)
key = json.load(open(os.path.join(base, 'prior-art-cyphersolver', 'key.json'), encoding='utf-8'))
for line in open(os.path.join(base, 'key_added_here.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    p = line.rstrip('\n').split('\t')
    key[p[0]] = p[1]
# the public key carries a few values that are misread figures; drop the ones the figure rule replaces
for k in ['86', '98']:
    key.pop(k, None)

def norm(t):
    t = t.rstrip('?')
    if re.fullmatch(r'\d\d', t) and 85 <= int(t) <= 99:
        n = int(t)
        t = str(40 + n % 10) if n >= 90 else str(n - 40)
    return t

def val(t):
    if t.startswith('#'):
        return t[1:]
    t0 = norm(t)
    if t0 not in key and t0.endswith('.') and t0[:-1] in key:
        return key[t0[:-1]] + '.'
    if t0 in key:
        v = key[t0]
        return v if v != '' else '_'
    return '[' + t0 + ']'

def main():
    f = sys.argv[1]
    out = []
    for line in open(f, encoding='utf-8'):
        if not line.startswith('C:'):
            continue
        toks = line[2:].split()
        vals = [val(t) for t in toks if t != '/']
        print(' '.join(f'{t}={v}' for t, v in zip([t for t in toks if t != '/'], vals)))
        out.append(' '.join(v for v in vals if v != '_'))
    print()
    print(' | '.join(out))

main()

