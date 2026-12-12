#!/usr/bin/env python3
"""List the groups that still have no value (public key + overlay + figure rule) in the ten margined letters, with counts,
and all f-/b-/d-/e-/o-/u- letter codes of 2 to 3 letters with their counts. Usage: python3 -I unknowns.py"""
import json, re, os, collections
here = os.path.dirname(os.path.abspath(__file__)); base = os.path.dirname(here)
key = json.load(open(os.path.join(base, 'prior-art-cyphersolver', 'key.json'), encoding='utf-8'))
for line in open(os.path.join(base, 'key_added_here.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    p = line.rstrip('\n').split('\t'); key[p[0]] = p[1]
for k in ['86', '98']: key.pop(k, None)
def norm(t):
    t = t.rstrip('?')
    if t in ('r', 'v'): t = '3+'
    if re.fullmatch(r'\d\d', t) and 85 <= int(t) <= 99:
        n = int(t); t = str(40 + n % 10) if n >= 90 else str(n - 40)
    return t
unk = collections.Counter(); where = collections.defaultdict(set); alltok = collections.Counter()
for n in [985, 986, 987, 988, 989, 990, 991, 993, 994, 995]:
    for line in open(os.path.join(base, 'prior-art-cyphersolver', 'tx', 'R%d.txt' % n), encoding='utf-8'):
        if not line.startswith('C:'): continue
        for t in line[2:].split():
            if t == '/' or t.startswith('#'): continue
            t0 = norm(t); alltok[t0] += 1
            if t0 not in key and not (t0.endswith('.') and t0[:-1] in key):
                unk[t0] += 1; where[t0].add(n)
print('groups without value:', sum(unk.values()), 'kinds:', len(unk))
for t, c in unk.most_common():
    print(t, c, sorted(where[t]))
print()
print('letter codes seen:', sorted((t, c, key.get(t, '-')) for t, c in alltok.items() if re.fullmatch(r'[a-z]{3}', t)))

