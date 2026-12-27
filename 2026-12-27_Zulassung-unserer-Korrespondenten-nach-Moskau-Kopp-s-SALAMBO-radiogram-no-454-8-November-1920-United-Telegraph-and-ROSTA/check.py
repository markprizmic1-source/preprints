"""Recount every number in the paper from transcription.txt, key.json and reading.tsv.
Standard library only. Run: python3 check.py"""
import json, random, csv, collections, pathlib
D = pathlib.Path(__file__).resolve().parent
K = json.load(open(D / 'key.json')); W = K['width']; order = [c - 1 for c in K['columns_in_sending_order_from_1']]
groups = (D / 'transcription.txt').read_text().split()
s = ''.join(groups).upper()
def dec(s, order):
    n = len(s); g = [''] * n; p = 0
    for c in order:
        m = len(range(c, n, W)); g[c::W] = s[p:p + m]; p += m
    return ''.join(g)
p = dec(s, order)
assert ''.join(''.join(p[c::W]) for c in order) == s
print('groups:', len(groups), '| letters (with ? for lost or doubtful letters):', len(s), '| unknown letters:', s.count('?'))
print('grid: width %d, %d full rows and a last row of %d' % (W, len(s) // W, len(s) % W))
assert len(s) == K['cells']
assert p == ''.join((D / 'decryption.txt').read_text().split())
rows = list(csv.DictReader(open(D / 'reading.tsv'), delimiter='\t'))
q = 0
for r in rows:
    L = len(r['reading']); assert p[q:q + L] == r['received'], (r, p[q:q + L]); q += L
assert q == len(p)
C = collections.Counter(r['status'] for r in rows)
words = C['L'] + C['R'] + C['U']
print('words (separators x left out):', words, '| as received:', C['L'], '| corrected:', C['R'], '| unread:', C['U'], '| separators:', C['M'])
print('words read: %d of %d (%.1f%%)' % (C['L'] + C['R'], words, 100 * (C['L'] + C['R']) / words))
reading = ''.join(r['reading'] if r['status'] != 'M' else '?' * len(r['reading']) for r in rows)
def agree(t): return sum(a == b for a, b in zip(t, reading) if b != '?')
lett = sum(1 for b in reading if b != '?')
a = agree(p); print('letters of read words equal to the decryption: %d of %d (%.1f%%)' % (a, lett, 100 * a / lett))
rng = random.Random(20261227); b = []
for _ in range(1000):
    o = list(range(W)); rng.shuffle(o); b.append(agree(dec(s, o)))
print('control, 1000 random column orders: mean %.1f, max %d, at or above %d: %d' % (sum(b) / len(b), max(b), a, sum(x >= a for x in b)))
