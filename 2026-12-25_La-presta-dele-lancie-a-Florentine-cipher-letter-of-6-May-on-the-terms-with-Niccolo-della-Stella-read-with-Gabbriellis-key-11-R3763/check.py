#!/usr/bin/env python3
"""Recount every number quoted for DECODE 3763. Run: python3 check.py"""
import os, collections
here = os.path.dirname(os.path.abspath(__file__))
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(here, 'words.tsv'), encoding='utf8')
        if l.strip() and not l.startswith('#')][1:]
n = len(rows); ok = [r for r in rows if r[2] == 'ok']; op = [r for r in rows if r[2] == 'open']
signs = sum(len(r[1]) for r in rows); s_ok = sum(len(r[1]) for r in ok)
q = sum(r[1].count('?') for r in rows)
okq = [r for r in ok if '?' in r[1]]
print('cipher lines:', len({r[0] for r in rows}))
print(f'cipher words: {n}; read: {len(ok)} = {100*len(ok)/n:.1f}%; open: {len(op)}')
print(f'signs: {signs}; in read words: {s_ok} = {100*s_ok/signs:.1f}%; signs not settled: {q}')
print(f'read words with one sign not settled: {len(okq)}', [r[0] + ':' + r[1] for r in okq])
jc = {'necred?a', 'st?te'}
strict = len(ok) - sum(1 for r in ok if r[1] in jc)
print(f'without the two judgement calls {sorted(jc)}: {strict} = {100*strict/n:.1f}%')
print('words seen only below 2x:', sum(1 for r in rows if float(r[3]) < 2))
print('open words:', [r[0] + ':' + r[1] for r in op])
key = [l for l in open(os.path.join(here, 'key.tsv'), encoding='utf8') if l.strip() and not l.startswith('#')][1:]
print('key rows:', len(key))
