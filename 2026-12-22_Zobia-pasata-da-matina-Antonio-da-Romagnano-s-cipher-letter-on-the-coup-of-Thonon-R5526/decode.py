#!/usr/bin/env python3
"""Decode the transcription of DECODE record 5526 with the key of Albertoni 97, f. 123v.

usage:  python3 decode.py key.tsv R5526_transcription.tsv [v]

key.tsv          one line per sign: plain value <TAB> sign label [<TAB> note]; '#' lines are comments
transcription    one line per line of the letter: line number <TAB> signs;
                 signs are separated by spaces, the writer's word spaces by ' | ';
                 {...} is writing in clear; '?' after a sign marks a doubtful form;
                 '!' after a sign marks a sign whose value is not the one the word needs
                 (a slip of the writer or of the reading)
v                also print each word sign by sign

Each sign has exactly one value; nothing is guessed and no language model is used.
"""
import re, sys, collections

def load_key(path):
    key = {}
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        plain, sign, *note = l.rstrip('\n').split('\t')
        if sign in key:
            raise SystemExit('sign %r has two values' % sign)
        key[sign] = plain
    return key

def decode(key, path, verbose=False, out=print):
    tot = collections.Counter(); use = collections.Counter(); unk = collections.Counter()
    marks = []
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        n, t = l.rstrip('\n').split('\t')
        words = []; syl = []
        for w in t.split(' | '):
            o = []; sy = []
            for tok in re.findall(r'\{.*?\}|\S+', w):
                if tok.startswith('{'):
                    o.append(tok); sy.append(tok); tot['clear'] += 1
                    continue
                mark = ''
                if len(tok) > 1 and tok[-1] in '?!':
                    mark = tok[-1]; tok = tok[:-1]
                    tot['doubtful' if mark == '?' else 'slip'] += 1
                v = key.get(tok); tot['signs'] += 1; use[tok] += 1
                if v is None:
                    unk[tok] += 1; v = '<' + tok + '>'; tot['unknown'] += 1
                elif v == '[NULL]':
                    tot['null'] += 1; v = ''
                elif len(v) == 1:
                    tot['letters'] += 1
                elif len(v) == 2:
                    tot['syllables'] += 1
                else:
                    tot['words'] += 1
                if mark:
                    marks.append((n, mark, tok, v))
                o.append(v + mark); sy.append((v or '0') + mark)
            s = ''.join(o)
            if s:
                words.append(s)
            syl.append('-'.join(sy)); tot['groups'] += 1
        out(n + ' ' + ' '.join(words))
        if verbose:
            out('     ' + ' '.join(syl))
    return tot, use, unk, marks

if __name__ == '__main__':
    key = load_key(sys.argv[1])
    tot, use, unk, marks = decode(key, sys.argv[2], len(sys.argv) > 3)
    print(dict(sorted(tot.items())))
    print(len(use), 'sign types')
    print('unknown', dict(unk))
