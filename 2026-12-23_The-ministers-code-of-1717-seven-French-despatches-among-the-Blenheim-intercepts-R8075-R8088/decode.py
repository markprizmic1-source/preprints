#!/usr/bin/env python3
"""Decode the cipher runs of seven despatches of 1717-18 (BL Add MS 61574)
with the ministers' code (BL Add MS 32263 ff. 4-5, column III).

One value for each number, from table.tsv; no language model, no guessing.
Output: one block per run, the numbers decoded in order.
  NULL      -> '.'      (a null)
  ?         -> '[n]'    (a number whose value is not read)
  missing   -> '[n]'    (a number not in the table)

usage:  python3 decode.py table.tsv transcription.tsv
"""
import sys
from collections import OrderedDict


def load_table(path):
    t = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        t[int(p[0])] = (p[1], p[2])
    return t


def load_runs(path):
    runs = OrderedDict()
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        rec, run, ln, nums = line.rstrip('\n').split('\t')
        runs.setdefault((rec, run), []).append([int(x) for x in nums.split()])
    return runs


def show(n, t):
    if n not in t or t[n][0] == '?':
        return '[%d]' % n
    if t[n][0] == 'NULL':
        return '.'
    return t[n][0]


def main(tpath, rpath):
    t = load_table(tpath)
    for (rec, run), lines in load_runs(rpath).items():
        print('== %s %s' % (rec, run))
        for ln in lines:
            print('   ' + ' '.join(show(n, t) for n in ln))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'table.tsv',
         sys.argv[2] if len(sys.argv) > 2 else 'transcription.tsv')
