#!/usr/bin/env python3
"""Recount every number in the paper on catalogue 6624 (SWET no. 187, Karakhan to Lutovinov, Moscow to Berlin, 7 May 1921).

Usage: python3 check.py CYPHERSOLVER_DIR ORANCHAK_DIR
  CYPHERSOLVER_DIR  clone of https://github.com/dbourdeau/cyphersolver (uses targets/swet1921: key.tsv, decimal.txt, texts/)
  ORANCHAK_DIR      clone of https://github.com/doranchak/misc-crypto-mysteries (uses
                    cyphersolver-6254-radiogram/swet_open/transcripts/6624.txt = copy A, D. Oranchak's transcription)
Copy B (CAW-WBH I.301.8.660/4 pp. 134-136) is transcribed in transcription_copyB.txt (this package).
Key: SWET table (C. Vander Galien; CypherSolver targets/swet1921/key.tsv) and column order 073 of width 20
(D. Oranchak, swet_open/results/joint_073.json), both used unchanged.
"""
import sys, os, re, math, random, collections, glob
CS, OR = sys.argv[1], sys.argv[2]
S = os.path.join(CS, 'targets', 'swet1921')
K = {l.split('\t')[0]: l.split('\t')[1] for l in open(os.path.join(S, 'key.tsv'), encoding='utf-8').read().splitlines()[1:]}
DIG = {x: str(i) for i, r in enumerate(open(os.path.join(S, 'decimal.txt')).read().splitlines()) for x in r.split()}
O73 = [0, 10, 4, 6, 14, 2, 12, 9, 8, 3, 13, 15, 1, 11, 16, 5, 17, 18, 19, 7]
COUNTERS = ('00025', '00050', '00075', '00100', '00125')

# copy A: Oranchak's transcription (counters out, opener out)
A = [x for l in open(os.path.join(OR, 'cyphersolver-6254-radiogram/swet_open/transcripts/6624.txt'), encoding='utf-8')
     if l[:1] == 'L' for x in l.split(':')[1].split() if x not in COUNTERS][1:]
B = [x for l in open('transcription_copyB.txt', encoding='utf-8') if not l.startswith('#')
     for x in l.split() if x not in COUNTERS][1:]
print('copy A body groups', len(A), '| copy B body groups', len(B), '(B ends at A group', A.index(B[-2]) + 2, ')')

lab = lambda s: DIG[s[:2]] + DIG[s[2:4]] + s[4]
early = ''.join(x[2] for x in A[:10]); late = A[-3] + A[-2]
ind = (lab(early[:5]), lab(early[5:]), lab(late[:5]), lab(late[5:]))
print('indicators', ind); assert ind == ('073', '598', '073', '598')

G = list(A)
# 1. second look at copy A: the cap of a 5 runs into a following 1; 7 is crossed in this hand
for g, old, new in ((86, '57430', '51430'), (58, '57215', '51215'), (112, '79234', '19234'), (18, '70574', '70514')):
    assert G[g] == old; G[g] = new
# 2. from copy B
G[G.index('1119')] = '11119'                 # A writes four figures
for old, new in (('21319', '21219'), ('46480', '46430'), ('34219', '34249')):   # 34249: A 342.9, B ...4.
    G[G.index(old)] = new
pay = ''.join(x[:2] + x[3:] for x in G[:10]) + ''.join(G[10:-3]) + G[-1]
assert len(pay) == 600
# 3. the third digit of body group 11 (A 85991, B 85891) is surplus in both copies; fill 1
assert G[10] in ('85991',) and B[10] == '85891'
Q = (pay[:42] + pay[43:])[:598]

def decode(p, o):
    w = len(o); n = len(p); R = -(-n // w); last = n - (R - 1) * w
    ln = [R if c < last else R - 1 for c in range(w)]; col = {}; i = 0
    for c in o: col[c] = p[i:i + ln[c]]; i += ln[c]
    return ''.join(col[c][r] for r in range(R) for c in range(w) if r < len(col[c]))
text = lambda s: ''.join(K.get(s[i:i + 2], '?') if '?' not in s[i:i + 2] else '_' for i in range(0, len(s) - 1, 2))
c3 = collections.Counter(); c2 = collections.Counter()
for f in glob.glob(os.path.join(S, 'texts', '*', 'literal.txt')):
    t = re.sub('[^а-я]', '', open(f, encoding='utf-8').read().lower())
    for i in range(len(t) - 2): c3[t[i:i + 3]] += 1; c2[t[i:i + 2]] += 1
def score(t):
    t = re.sub('[^а-я]', '', t); return sum(math.log((c3[t[i:i + 3]] + .05) / (c2[t[i:i + 2]] + 1.5)) for i in range(len(t) - 2)) / (len(t) - 2)

A0 = list(A); A0[A0.index('1119')] = '11?19'
p0 = ''.join(x[:2] + x[3:] for x in A0[:10]) + ''.join(A0[10:-3]) + A0[-1]
print('copy A as transcribed, order 073, fill 2: score %.4f' % score(text(decode(p0[:598], O73))))
T = text(decode(Q, O73)); s = score(T)
print('with the readings above: score %.4f' % s)
print(T)
W = [l.rstrip('\n').split('\t') for l in open('words.tsv', encoding='utf-8')][1:]
assert re.sub('[^а-я_]', '', ''.join(w[0] for w in W)) == re.sub('[^а-я_]', '', T), 'word list does not match the decryption'
c = collections.Counter(w[2] for w in W)
print('words %d: exact %d (%.1f%%), marked %d, unread %d' % (len(W), c['E'], 100 * c['E'] / len(W), c['M'], c['U']))
random.seed(2026)
ctl = [score(text(decode(Q, random.sample(range(20), 20)))) for _ in range(999)]
print('999 random width-20 orders: max %.4f; at or above ours: %d' % (max(ctl), sum(x >= s for x in ctl)))
# where the two copies differ (within B's extent)
import difflib
d = [op for op in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if op[0] != 'equal' and op[3] < len(B) - 1]
print('places where the copies differ (within B):', sum(max(op[2] - op[1], op[4] - op[3]) for op in d))
