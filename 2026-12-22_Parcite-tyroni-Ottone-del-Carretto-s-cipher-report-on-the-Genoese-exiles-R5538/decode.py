#!/usr/bin/env python3
"""Decode the transcription of DECODE record 5538 with the key of Albertoni 97, f. 62r.

usage:  python3 decode.py key.tsv R5538_transcription.tsv [v]

key.tsv          one line per sign: sign label <TAB> value <TAB> description; '##' lines are comments;
                 a value in [ ] is a word or name sign, '-' is a null, '?' a sign not read
transcription    one line per line of the letter: line number <TAB> text;
                 cipher signs are separated by spaces, words by ' | ';
                 {...} is the writer's clear text, copied as it stands (abbreviations expanded in ( ));
                 '[' marks text lost at the damaged edge;
                 '?' after a sign marks a doubtful form; '!' after a sign marks a sign whose
                 value is not the one the word needs (a slip of the writer)
v                also print how often each sign occurs

The script gives each sign its one value from the key; clear text is printed between « ».
"""
import sys, re
from collections import Counter

def load_key(path):
    key = {}
    for l in open(path, encoding='utf8'):
        l = l.rstrip('\n')
        if not l or l.startswith('##'):
            continue
        c = l.split('\t')
        if c[0] in key:
            raise SystemExit('sign %r has two values' % c[0])
        key[c[0]] = c[1]
    return key

def kind(v):
    if v == '-': return 'null'
    if v == '?': return 'unread'
    if v.startswith('['): return 'word sign'
    if len(v) == 1: return 'letter'
    return 'syllable'

def decode(key, path, out=print):
    tot = Counter(); types = Counter(); unknown = []; doubt = []; slip = []
    for l in open(path, encoding='utf8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'):
            continue
        n, t = l.split('\t'); words = []
        for w in t.split(' | '):
            s = ''
            for p in re.findall(r'\{[^}]*\}|\S+', w):
                if p.startswith('{'):
                    s += '«' + p[1:-1] + '»'; tot['clear passages'] += 1
                    continue
                if p in ('=', '['):
                    s += p
                    continue
                m = re.match(r'^(.*?)([?!]*)$', p); k, f = m.group(1), m.group(2)
                if k not in key:
                    unknown.append((n, k)); s += '<' + k + '>'; tot['unknown'] += 1
                    continue
                v = key[k]; types[k] += 1; tot['signs'] += 1; tot[kind(v)] += 1
                if v == '-':
                    v = ''
                if '?' in f:
                    doubt.append((n, k)); v += '(?)'
                if '!' in f:
                    slip.append((n, k)); v += '(!)'
                s += v
            words.append(s)
        out(n + '\t' + ' '.join(words))
    return tot, types, unknown, doubt, slip

if __name__ == '__main__':
    key = load_key(sys.argv[1])
    tot, types, unknown, doubt, slip = decode(key, sys.argv[2])
    print()
    print(dict(sorted(tot.items())))
    print('sign types', len(types))
    print('unknown', unknown)
    print('doubtful', doubt)
    print('slips', slip)
    if len(sys.argv) > 3:
        print(types.most_common())
