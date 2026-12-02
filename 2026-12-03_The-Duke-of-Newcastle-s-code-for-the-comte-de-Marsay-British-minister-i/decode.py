#!/usr/bin/env python3
"""Gloss a transcribed Marsay/Newcastle cipher (1734) group by group with the key.

Usage: python3 decode.py marsay1734_key.csv cipher_1734-07-12.txt
Each output line: code  -> key entry(ies). Nulls and cancel codes are marked.
Key entries give the first segment and its listed continuations, e.g.
"ob(jet,s)" means the code may stand for ob / objet / objets; the reader
joins segments into words (de+ta+il+le+es = detaillees).
"""
import csv, sys, collections
key = collections.defaultdict(list)
with open(sys.argv[1], newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        key[int(r['code'])].append(r['plaintext'] + (' [?]' if r['note'] else ''))
for path in sys.argv[2:]:
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'):
            print(line.rstrip()); continue
        for t in line.split():
            print(f"{t:>4}  -> {' | '.join(key.get(int(t), ['??']))}")
        print()
