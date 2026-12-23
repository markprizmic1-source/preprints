#!/usr/bin/env python3
"""Decode a sign transcription with the key table. No language model, no choice between values.
usage: python3 decode.py key.tsv R5424_transcription.tsv
Rules: the sign 2 followed by o is u/v (written u here); points are written "."; crosses and struck-out signs are dropped;
signs lost in a hole are printed in [ ]; letters written above the line are kept in their place."""
import sys

def load_key(fn):
    k = {}
    for ln in open(fn, encoding='utf-8'):
        if ln.startswith('#') or not ln.strip():
            continue
        a = ln.rstrip('\n').split('\t')
        k[a[0]] = a[1]
    return k

def load(fn):
    out = []
    for ln in open(fn, encoding='utf-8'):
        if ln.startswith('#') or not ln.strip():
            continue
        lab, t = ln.rstrip('\n').split('\t')
        out.append((lab, t.split()))
    return out

def base(t):
    return t.strip('[]').lstrip('^').rstrip('?')

def decode(toks, key):
    """returns a list of (letter, [token indexes])"""
    res, i = [], 0
    while i < len(toks):
        t = toks[i]
        if base(t) == '2' and i + 1 < len(toks) and base(toks[i + 1]) == 'o':
            res.append(('u', [i, i + 1])); i += 2; continue
        v = key[base(t)]
        if t.startswith('['):
            v = '[' + v + ']'
        res.append((v, [i])); i += 1
    return res

if __name__ == '__main__':
    key = load_key(sys.argv[1])
    for lab, toks in load(sys.argv[2]):
        print(lab, ''.join(v for v, _ in decode(toks, key)))
