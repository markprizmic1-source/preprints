#!/usr/bin/env python3
"""Print the letter DECODE R5536 line by line from transcription.tsv. No language model.
usage: python3 decode.py [transcription.tsv]
Clear words are printed in {braces}; cipher as read; . = a null; ~ = a padding sign; <label> = a sign not read."""
import sys

def load(fn='transcription.tsv'):
    rows = []
    with open(fn, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for l in f:
            p = l.rstrip('\n').split('\t')
            p += [''] * (len(head) - len(p))
            rows.append(dict(zip(head, p)))
    return rows

def render(rows):
    lines, cur, out = [], None, []
    for r in rows:
        if r['line'] != cur:
            if cur is not None:
                lines.append((cur, ''.join(out)))
            cur, out = r['line'], []
        if r['kind'] == 'clear':
            out.append(' {' + r['value'] + '} ')
        elif r['kind'] == 'stroke':
            out.append(' ')
        else:
            s = r['source']
            out.append('.' if s == 'N' else '~' if s == 'F' else '' if s == 'G' else '<' + r['label'] + '>' if s == 'U' else r['value'])
    lines.append((cur, ''.join(out)))
    return lines

if __name__ == '__main__':
    for k, t in render(load(sys.argv[1] if len(sys.argv) > 1 else 'transcription.tsv')):
        print('L' + k, t)
