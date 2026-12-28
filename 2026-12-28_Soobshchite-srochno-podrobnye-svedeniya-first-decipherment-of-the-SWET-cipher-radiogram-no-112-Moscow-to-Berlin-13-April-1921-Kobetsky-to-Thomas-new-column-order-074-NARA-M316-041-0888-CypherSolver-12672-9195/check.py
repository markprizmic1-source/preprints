"""Recount every number in the 12672 / 9195 note (SWET no. 112, 13 April 1921).
Needs a clone of github.com/dbourdeau/cyphersolver (table targets/swet1921/key.tsv, Russian counts dvp.u32.gz).
Usage: python3 check.py /path/to/cyphersolver"""
import sys, csv, gzip, random, numpy as np
CS = sys.argv[1] if len(sys.argv) > 1 else 'cyphersolver'
KEY = {r['pair']: r['text'] for r in csv.DictReader(open(f'{CS}/targets/swet1921/key.tsv', encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
GROUPS = """42062
69236 50760 12360 17573 55415 36000 10705 19401 91830 21025
28841 85468 28213 77128 76335 53504 03023 85399 40251 52318
08139 72726 26751 31620 18160 72834 32874 33592 99016 13475
34185 10161 97283 52102 49713 40311 08721 31205 99990 11020
09837 02851 09901 21770 19604 50147""".split()
# The two witnesses (counter 00025 removed; first group = opener). '?' = blotted on the typed copy.
A = """42062 69236 50760 12360 17573 55415 36000 10705 19401 91830 21025 28841 8?468 28213 77128 76335 53504 03023 85399 40251 52318 08139 72726 26751 31620 18160 72834 32874 33592 99016 13475 34185 10161 97283 52102 49713 40311 08721 31205 99990 11020 098?7 02851 09901 21770 19604 50147""".split()
P = """42062 69236 50760 12360 77573 53415 36000 17005 19401 91830 21025 28841 85468 28213 77128 76335 53504 03023 85399 40257 52318 08139 72726 26757 31620 18160 72834 32874 33572 92016 13475 34185 10161 97283 52102 49713 40311 08721 31205 49990 11020 09837 02857 09201 21770 19604 50147""".split()
# Collation rule: the typed copy A, except where A's digit is blotted ('?'), then P.
COLL = [p if '?' in a else a for a, p in zip(A, P)]
assert COLL == GROUPS, 'collation does not give the text used'
print('variant groups between A and P:', sum(a != p for a, p in zip(A, P)), '| taken from P:', sum('?' in a for a in A))
ORDER = [1, 3, 8, 14, 20, 9, 17, 10, 2, 5, 15, 13, 19, 4, 0, 11, 21, 7, 6, 12, 16, 18]
READING = ('от кобецкого для томаса . сообщите срочно подробные сведения о времени и месте общебалканскои '
           'конференции и болгарского партииного с"езда . можете узнать у алкалая . нр девяносто два')
def payload(g):
    body = g[1:]
    early = ''.join(x[2] for x in body[:10])          # third digit of the first ten groups = indicator
    late = body[-3] + body[-2]                         # last two groups but one = indicator
    digits = ''.join(x if i >= 10 else x[:2] + x[3:] for i, x in enumerate(body) if i not in (len(body) - 3, len(body) - 2))
    return early, late, digits
DEC = {}
for i, row in enumerate(open(f'{CS}/targets/swet1921/decimal.txt').read().splitlines()):
    for x in row.split(): DEC[x] = str(i)
def label(s): return DEC[s[:2]] + DEC[s[2:4]] + s[4]
def decode(d, order):
    n = len(d); w = len(order); row = [None] * n
    pos = (i for c in order for i in range(c, n, w))
    for p, ch in zip(pos, d): row[p] = ch
    return [KEY.get(row[i] + row[i + 1], '?') for i in range(0, n - 1, 2)]
early, late, d = payload(GROUPS)
print('early indicator', early, '-> code', label(early[:5]), 'length', label(early[5:]))
print('late indicator ', late, '-> length', label(late[:5]), 'code', label(late[5:]))
print('payload digits', len(d), 'pairs', len(d) // 2)
T = decode(d, ORDER); text = ''.join(T)
want = READING.replace(' ', '').replace('й', 'и')
print('decoded text :', text)
print('literal match with the reading:', text == want, '| pairs', len(T), '| unreadable pairs', T.count('?'))
print('words in the reading (without stops):', len([w for w in READING.split() if w != '.']))
# Per witness: cipher pairs (of 105) whose letters differ from the collated text
TF = T
for name, g in (('A alone (? kept)', A), ('P alone', P)):
    t = decode(payload(g)[2], ORDER)
    print(name, ': pairs differing from the collated decode', sum(x != y for x, y in zip(t, TF)))
# letter 4-gram model from CypherSolver's Russian counts (as in swet1921)
ru = 'абвгдежзиклмнопрстуфхцчшщыьэюя'; n = 30
raw = np.frombuffer(gzip.decompress(open(f'{CS}/targets/swet1921/dvp.u32.gz', 'rb').read()), dtype='<u4')
h = raw[:n].astype(np.int64); st = n; p = (h + 50 / n) / (h.sum() + 50); P = p
for j, wt in ((2, 50), (3, 25), (4, 12)):
    old = h; h = raw[st:st + n ** j].astype(np.int64); st += len(h); P = (h + wt * np.tile(P, n)) / np.repeat(old + wt, n)
L4 = np.log(P).reshape(n, n, n, n)
def rate(T):
    s = ''.join(T).lower().replace('ё', 'е').replace('й', 'и').replace('ъ', 'ь'); ix = [ru.index(c) for c in s if c in ru]
    return sum(L4[ix[i-3], ix[i-2], ix[i-1], ix[i]] for i in range(3, len(ix))) / len(ix)
real = rate(T); rng = random.Random(12672)
ro = [rate(decode(d, rng.sample(ORDER, len(ORDER)))) for _ in range(999)]
body = GROUPS[1:]; sb = []
for _ in range(999):
    b = body[10:-3]; rng.shuffle(b); sb.append(rate(decode(payload([GROUPS[0]] + body[:10] + b + body[-3:])[2], ORDER)))
print('score per letter %.3f; 999 random width-22 orders: max %.3f, >= real %d; 999 shuffled bodies: max %.3f, >= real %d'
      % (real, max(ro), sum(x >= real for x in ro), max(sb), sum(x >= real for x in sb)))
