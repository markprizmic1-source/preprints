#!/usr/bin/env python3
"""Decode the cipher of DECODE R3759 (ASF, Dieci di Balia, Responsive 7, c. 61)
from the transcription and the sign table. No language model, no guessing.

Part 1 prints each line sign by sign: the value read at each place.
  ()        the sign is read as no letter
  <sign>    a sign with no value
  [DLAL]    a code word
  *         after a value: a reading of this place that differs from the table value
Part 2 prints the reading as words, from words.tsv: a word is printed in lower
case if it is accepted (see check.py), in CAPITALS if not. Words run across line
ends; each is printed in the line where it starts. {...} is clear text.

usage:  python3 decode.py [table.tsv] [transcription.tsv] [words.tsv]
"""
import sys


def rows(path):
    out = []
    head = None
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        if head is None:
            head = p
            continue
        out.append(dict(zip(head, p + [''] * (len(head) - len(p)))))
    return out


def load_table(path):
    return {r['sign']: (r['value'], r['source']) for r in rows(path)}


def load_transcription(path):
    return rows(path)


def load_words(path):
    return {int(r['id']): (r['word'], int(r['count']), r['accepted'] == '1') for r in rows(path)}


def main(tpath, rpath, wpath):
    table = load_table(tpath)
    toks = load_transcription(rpath)
    words = load_words(wpath)
    for r in toks:
        if r['source'] != 'X':
            assert r['sign'] in table, r['sign']
            assert r['table_value'] == table[r['sign']][0], (r['line'], r['pos'], r['sign'])
    lines = sorted({int(r['line']) for r in toks})
    print('== Part 1: each sign, line by line')
    for L in lines:
        out = []
        for r in toks:
            if int(r['line']) != L:
                continue
            if r['source'] == 'X':
                out.append('{%s}' % r['reading'])
                continue
            v = r['reading']
            if v == '':
                v = '()'
            if r['source'] in ('P', 'M'):
                v += '*'
            out.append(v)
        print('L%-3d %s' % (L, ' '.join(out)))
    print()
    print('== Part 2: the reading as words (CAPITALS: not accepted)')
    text = {L: [] for L in lines}
    cur = None
    for r in toks:
        L = int(r['line'])
        if r['source'] == 'X':
            text[L].append('{%s}' % r['reading'])
            cur = None
            continue
        v = r['reading']
        if v.startswith('<') or v.startswith('['):
            text[L].append(v)
            cur = None
            continue
        if not r['letters']:
            continue
        for ch, w in zip(r['letters'], r['wordids'].split('.')):
            w = int(w)
            if w != cur:
                word, count, ok = words[w]
                text[L].append(word if ok else word.upper())
                cur = w
    for L in lines:
        print('L%-3d %s' % (L, ' '.join(text[L])))


if __name__ == '__main__':
    a = sys.argv[1:]
    main(a[0] if len(a) > 0 else 'table.tsv',
         a[1] if len(a) > 1 else 'transcription.tsv',
         a[2] if len(a) > 2 else 'words.tsv')
