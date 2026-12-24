#!/usr/bin/env python3
"""Print the letter DECODE R5570 and the slip R5568 (3) line by line from transcription.tsv.
usage: python3 decode.py   (run in this folder). No language model; the values are those of table.tsv,
except where the column `source` says otherwise (see DATA_README.md)."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def lines(rows):
    out, order = {}, []
    for r in rows:
        if r['line'] not in out: out[r['line']] = []; order.append(r['line'])
        v = '·' if r['source'] == 'N' else r['value']
        if r['source'] == 'W': v = ' et '
        if r['source'] == 'F': v = ' ' + v + ' '
        if r['doubtful'] == '1' and r['source'] != 'N': v = '(' + v + ')'
        out[r['line']].append(v)
    return [(k, ''.join(out[k])) for k in order]
if __name__ == '__main__':
    for k, t in lines(load('transcription.tsv')): print('%-4s%s' % (k, t))
