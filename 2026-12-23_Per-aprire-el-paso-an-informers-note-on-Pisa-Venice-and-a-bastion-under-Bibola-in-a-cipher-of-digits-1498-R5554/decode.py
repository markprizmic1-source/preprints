#!/usr/bin/env python3
"""Print the note DECODE R5554 line by line from transcription.tsv and key.tsv. Cipher words are decoded with the key; clear words are printed in braces.
usage: python3 decode.py"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
def load(name):
    with open(os.path.join(here, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))
def key():
    return {r['sign']: r['plain'] for r in load('key.tsv')}
def dec(tokens, k):
    return ''.join(k.get(t, '?') for t in tokens.split())
if __name__ == '__main__':
    k = key(); cur = None; out = []
    for r in load('transcription.tsv'):
        if r['line'] != cur:
            if out: print('%2s  %s' % (cur, ' '.join(out)))
            cur, out = r['line'], []
        out.append(dec(r['tokens'], k) if r['kind'] == 'cipher' else '{' + r['reading'] + '}')
    print('%2s  %s' % (cur, ' '.join(out)))
