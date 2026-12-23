#!/usr/bin/env python3
"""Recount the numbers given in version 2 of the paper on DECODE records 5510 and 5417.

usage:  python3 check.py        (run in this folder)
"""
import subprocess, re, collections

key = {}
for l in open('key.tsv', encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        p = l.rstrip('\n').split('\t'); key[p[0]] = p[1]

for rec in ('R5510', 'R5417'):
    out = subprocess.run(['python3', 'decode.py', 'key.tsv', rec + '_transcription.txt'],
                         capture_output=True, text=True, check=True).stdout
    assert out == open(rec + '_decode.txt', encoding='utf-8').read(), rec + ': output differs from the file'
    counts = dict(l.rsplit(' ', 1) for l in out.split('\n\n', 1)[1].strip().splitlines())
    print(rec, counts)
    words = collections.Counter()
    for l in open(rec + '_transcription.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        body = re.sub(r'\[[^\]]*\]|\{[^}]*\}', ' ', l.split('\t', 1)[1])
        for t in body.split():
            v = key.get(t.rstrip('?'))
            if v and v.startswith('['):
                words[v] += 1
    print(rec, 'word signs by value:', dict(words))
