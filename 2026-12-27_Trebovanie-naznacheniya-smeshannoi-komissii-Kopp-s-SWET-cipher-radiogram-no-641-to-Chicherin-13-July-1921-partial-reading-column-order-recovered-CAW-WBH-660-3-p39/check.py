"""Recount every number in the paper on radiogram no. 641 (CypherSolver 9007).
Run: python3 -I check.py <path to a clone of dbourdeau/cyphersolver>"""
import csv, json, math, random, re, sys
from collections import Counter
from pathlib import Path

R = Path(sys.argv[1]); sw = R / 'targets/swet1921'; here = Path(__file__).parent
KEY = {r['pair']: r['text'] for r in csv.DictReader(open(sw / 'key.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
DIG = {x: str(i) for i, row in enumerate(open(sw / 'decimal.txt').read().splitlines()) for x in row.split()}
k = json.load(open(here / 'key.json'))

# 1. counters in the typed copy (counter groups 000NN with NN a multiple of 25; 00100 is typed 00800)
raw = ' '.join(l for l in open(here / 'raw_with_counters.txt') if not l.startswith('#')).split()
cpos = [i for i, x in enumerate(raw) if x in ('00025', '00050', '00075', '00800', '00125', '00150', '00175')]
print('raw groups', len(raw), '; counters at', cpos, '; groups between counters', [b - a - 1 for a, b in zip(cpos, cpos[1:])])

# 2. transcription without counters; opener first
g = ' '.join(l for l in open(here / 'transcription.txt') if not l.startswith('#')).split()
body = g[1:]
print('groups without counters', len(g), '(opener + %d body groups)' % len(body))
lab = lambda s: (DIG.get(s[:2], '?') + DIG.get(s[2:4], '?') + s[4])
early = ''.join(s[2] for s in body[:10]); late = ''.join(body[-3:-1])
print('indicator fields: early', early, '-> a', lab(early[:5]), 'c', lab(early[5:]), '| late', late, '-> e', lab(late[:5]), 'b', lab(late[5:]))

# 3. restore the two lost groups as unknowns, at the body positions in key.json
bb = list(body)
for p in sorted(k['lost_groups_at_body_positions'], reverse=True):
    bb.insert(p, '?????')
early2 = ''.join(s[2] for s in bb[:10])
q = ''.join(f if i >= 10 else f[:2] + f[3:] for i, f in enumerate(bb) if i not in (len(bb) - 3, len(bb) - 2))
print('payload digits with the lost groups restored', len(q), '= length', len(q) - k['fill'], '+ fill', k['fill'],
      '; width', len(k['order']), 'x', (len(q) - k['fill']) // len(k['order']), 'rows')

def inv(q, o, f):
    q = q[:len(q) - f]; n = len(q); w = len(o); row = [None] * n; it = iter(q)
    for c in o:
        for i in range(c, n, w): row[i] = next(it)
    return [row[i] + row[i + 1] for i in range(0, n - 1, 2)]

cor = re.sub('[^а-я]+', '', ' '.join(p.read_text(encoding='utf-8') for p in sw.glob('texts/*/ru.txt')).lower().replace('ё', 'е'))
c3 = Counter(cor[i:i + 3] for i in range(len(cor) - 2)); c2 = Counter(cor[i:i + 2] for i in range(len(cor) - 1)); c1 = Counter(cor); N = len(cor)
def lp(a, b, c):
    p1 = (c1[c] + 1) / (N + 32); p2 = (c2[b + c] + 8 * p1) / (c1[b] + 8)
    return math.log((c3[a + b + c] + 5 * p2) / (c2[a + b] + 5) / p1)
def score(pr):
    s = re.sub('[^а-я]', '', ''.join((KEY.get(p) or '?') if '?' not in p else '?' for p in pr).lower())
    return sum(lp(*s[i:i + 3]) for i in range(len(s) - 2)) / (len(s) - 2)

pr = inv(q, k['order'], k['fill'])
text = ''.join((KEY.get(p) or '?') if '?' not in p else '?' for p in pr)
s0 = score(pr)
print('decode (%d pairs):' % len(pr))
for i in range(0, len(text), 60): print('  ', text[i:i + 60])
print('score %.3f per letter' % s0)
for f in (0, 4):
    print('  same order, fill %d: %.3f' % (f, score(inv(q, k['order'], f))))
rng = random.Random(20261227); o = list(k['order']); ctl = []
for _ in range(999):
    rng.shuffle(o); ctl.append(score(inv(q, o, k['fill'])))
print('shuffled orders: %d/999 >= observed; max %.3f mean %.3f' % (sum(c >= s0 for c in ctl), max(ctl), sum(ctl) / 999))
if 'previous_order' in k:
    print('previous order (Batch 5 notes, 26 Dec), lost groups at 2 and 112: score %.3f' % score(
        inv(''.join(f if i >= 10 else f[:2] + f[3:] for i, f in enumerate(
            (lambda b: b[:2] + ['?????'] + b[2:])(body[:112] + ['?????'] + body[112:])) if i not in (len(body) - 1, len(body))),
            k['previous_order'], k['fill'])))

# 4. words
W = list(csv.DictReader(open(here / 'words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
c = Counter(w['status'] for w in W)
print('word tokens %d: exact %d (%.1f%%), marked %d, unread %d; exact or marked %.1f%%' % (
    len(W), c['exact'], 100 * c['exact'] / len(W), c['marked'], c['unread'], 100 * (c['exact'] + c['marked']) / len(W)))
pos = 0; miss = []
for w in W:
    j = text.find(w['as_decoded'], pos)
    if j < 0: miss.append(w['as_decoded'])
    else: pos = j + len(w['as_decoded'])
print('every as_decoded form found in order in the decode:', not miss, miss[:5])
