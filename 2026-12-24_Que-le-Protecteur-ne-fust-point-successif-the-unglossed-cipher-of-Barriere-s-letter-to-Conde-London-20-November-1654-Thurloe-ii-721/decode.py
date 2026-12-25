"""Mechanical decode of transcription.txt with key.tsv: each group gets the value of its number under its printed mark.
No language model and no corrections; corrections.tsv lists the few places where the reading departs from the printed mark.
Usage: python3 decode.py > decode_output.txt"""
import re, collections
K = collections.defaultdict(dict)
for l in open('key.tsv', encoding='utf8'):
    if l.startswith('#') or not l.strip():
        continue
    m, ns, v = l.rstrip('\n').split('\t')
    for n in ns.split(','):
        K[m][n] = v
def dec(t):
    m = re.fullmatch(r'(\d+)(.*)', t)
    if not m:
        return K['sign'].get(t, '{%s}' % t)
    n, mk = m.groups()
    return K[mk or '0'].get(n, '{%s}' % t)
for l in open('transcription.txt', encoding='utf8'):
    if l.startswith('#') or not l.strip():
        continue
    lab, body = l.rstrip('\n').split('\t')
    toks = re.findall(r'<[^>]*>|\S+', body)
    print(lab, ' '.join(t if t.startswith('<') else dec(t) for t in toks if t not in (';', ',')))
