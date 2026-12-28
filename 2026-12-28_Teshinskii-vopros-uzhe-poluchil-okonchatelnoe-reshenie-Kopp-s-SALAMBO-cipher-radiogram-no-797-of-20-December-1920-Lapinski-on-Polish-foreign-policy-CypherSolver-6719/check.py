"""Recount every number in the paper on Kopp's SALAMBO radiogram no. 797 (CypherSolver 6719).
Usage: python3 check.py /path/to/cyphersolver-clone
Needs numpy. Uses the frozen Russian Wikipedia sample in targets/stomoniakov1921/ru_wiki_corpus.txt.gz."""
import sys, json, gzip, random, math, collections
from pathlib import Path
import numpy as np
CS = Path(sys.argv[1] if len(sys.argv) > 1 else '../cyphersolver')
HERE = Path(__file__).resolve().parent
K = json.load(open(HERE / 'keys.json'))
# 1. the key: compare with CypherSolver's file
held = json.load(open(CS / 'targets/kopp1920no774/key.json'))['columns_in_sending_order_from_1']
assert held == K['columns_in_sending_order_from_1'], 'order differs from kopp1920no774'
order = [c - 1 for c in held]; W = len(order); N = K['cells']
assert W == K['width'] == 27 and N == int(K['indicator'][2:]) == 944
# 2. transcription -> wire of 944 cells
rec = ''.join(''.join(l.split()) for l in open(HERE / 'transcription_6719.txt') if not l.startswith('#')).replace('?', '')
groups = [g for l in open(HERE / 'transcription_6719.txt') if not l.startswith('#') for g in l.split()]
print('groups', len(groups), 'received letters', len(rec), 'lost cells', N - len(rec))
wire = ''; r = 0
for e in sorted(K['lost_cells'], key=lambda e: e['after_received_letter']):
    wire += rec[r:e['after_received_letter']] + '?' * e['count']; r = e['after_received_letter']
wire += rec[r:]; assert len(wire) == N
def grid(s, o):
    g = ['?'] * len(s); p = 0
    for c in o:
        for i in range(c, len(s), W): g[i] = s[p]; p += 1
    return ''.join(g)
plain = grid(wire, order)
# 3. model: Russian Wikipedia sample, transliterated as in CypherSolver build_lm.py, noisy 4-gram table
TR = {'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'j','з':'z','и':'i','й':'i','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'h','ц':'c','ч':'ch','ш':'sh','щ':'sc','ъ':'','ы':'y','ь':'q','э':'e','ю':'iu','я':'ia','і':'i','ѣ':'e','ѳ':'f'}
rng = random.Random(1920); out = []
for ch in gzip.open(CS / 'targets/stomoniakov1921/ru_wiki_corpus.txt.gz', 'rt', encoding='utf-8').read().lower():
    if ch in TR: out.append(TR[ch])
    elif ch == '.' and rng.random() < 0.30: out.append('stop')
a = np.frombuffer(''.join(out).encode(), dtype=np.uint8).astype(np.int64) - 97
c4 = np.zeros((26,) * 4); np.add.at(c4, (a[:-3], a[1:-2], a[2:-1], a[3:]), 1)
p1 = c4.sum((0, 1, 2)) + 1; p1 /= p1.sum()
p4 = c4 + 0.02 * c4.sum() * np.einsum('i,j,k,l->ijkl', p1, p1, p1, p1)
for j in range(4):
    s = [1] * 4; s[j] = 26; p4 = (1 - .13) * p4 + .13 * p4.sum(j, keepdims=True) * p1.reshape(s)
p3 = p4.sum(0); p2 = p3.sum(0); q1 = p2.sum(0); q1 /= q1.sum(); Kk = .01
c2 = (p2 + Kk * q1) / (p2.sum(1, keepdims=True) + Kk); c3 = (p3 + Kk * c2[None]) / (p3.sum(2, keepdims=True) + Kk)
cc = (p4 + Kk * c3[None]) / (p4.sum(3, keepdims=True) + Kk); l = np.log(q1)
LM = np.zeros((27,) * 4, np.float32); LM[:26, :26, :26, :26] = np.log(cc) - l
LM[26, :26, :26, :26] = np.log(c3) - l; LM[:, 26, :26, :26] = np.log(c2) - l
def sc(g):
    x = np.array([26, 26, 26] + [26 if ch == '?' else ord(ch) - 97 for ch in g])
    return float(LM[x[:-3], x[1:-2], x[2:-1], x[3:]].sum() / len(g))
real = sc(plain); R = random.Random(1); v = []
for _ in range(2000):
    o = order[:]; R.shuffle(o); v.append(sc(grid(wire, o)))
v = np.array(v)
print(f'score {real:.4f}; 2000 random orders: mean {v.mean():.4f}, sd {v.std():.4f}, max {v.max():.4f}; z = {(real - v.mean()) / v.std():.1f}')
# 4. reading: cells must be the key output, classes are checked
rows = [l.rstrip('\n').split('\t') for l in open(HERE / 'reading_6719.tsv') if not l.startswith('#')]
assert ''.join(r[0] for r in rows) == plain, 'reading cells differ from the key output'
GP = set()
for pr in K['glyph_pairs']:
    ls = pr.split('/')
    for x in ls:
        for y in ls:
            if x != y: GP.add((x, y))
cnt = collections.Counter(); table = []
for cells, cls, rd in rows:
    if cls in 'XZ': continue
    if cls == 'U':
        n = max(1, math.ceil(len(cells) / 6.5)); cnt['U'] += n; table.append((cells, 'U', n)); continue
    d = [(x, y) for x, y in zip(cells, rd)] if len(cells) == len(rd) else None
    if cls == 'E': assert cells == rd, cells
    elif cls == 'G': assert d and cells != rd and all(x == y or (x, y) in GP for x, y in d), cells
    elif cls == 'R': assert d and any(x == '?' for x, y in d) and all(x == y or x == '?' or (x, y) in GP for x, y in d), cells
    elif cls == 'C': assert not (d and all(x == y or x == '?' or (x, y) in GP for x, y in d)), cells
    cnt[cls] += 1; table.append((cells, cls, rd))
T = sum(cnt.values())
names = {'E': 'exact (key output)', 'G': 'look-alike letters only', 'R': 'lost cells restored', 'C': 'corrected', 'U': 'unread (1 per 6.5 cells)'}
print('words', T)
for c in 'EGRCU': print(f'  {names[c]:28s} {cnt[c]:3d}  {100 * cnt[c] / T:.1f}%')
print(f'  exact + look-alike {100 * (cnt["E"] + cnt["G"]) / T:.1f}%; identified (all but unread) {100 * (T - cnt["U"]) / T:.1f}%')
open(HERE / 'decryption_6719.txt', 'w').write('\n'.join(plain[i:i + W] for i in range(0, N, W)) + '\n')
