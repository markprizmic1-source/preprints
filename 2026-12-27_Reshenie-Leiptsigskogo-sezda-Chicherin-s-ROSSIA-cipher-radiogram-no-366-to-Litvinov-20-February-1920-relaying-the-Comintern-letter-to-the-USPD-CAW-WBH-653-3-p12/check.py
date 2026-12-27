"""Recount every number in the paper on ROSSIA radiogram no. 366 (CypherSolver catalogue 6280).

Usage: python3 check.py /path/to/cyphersolver
Needs Python 3 only. The CypherSolver clone supplies (a) the held column orders and
(b) the Russian decryptions used to build the letter model (targets/rossia1920/*/decryption.txt).
"""
import sys, os, json, csv, glob, math, random, re, difflib

HERE = os.path.dirname(os.path.abspath(__file__))
CS = sys.argv[1] if len(sys.argv) > 1 else '../cyphersolver'
P = lambda f: os.path.join(HERE, f)

key = json.load(open(P('key.json')))
W, R = key['width'], key['rows']; N = W * R
ORDER = key['readout_order_zero_based']

raw = ''.join(ch for ch in open(P('transcription.txt')).read() if ch.isalpha() or ch == '?')
groups = open(P('transcription.txt')).read().split()
k0 = key['lost_letter_inserted_before']
stream = raw[:k0] + '?' + raw[k0:]

def grid_from(stream, order, changes):
    off = [0] * N
    for j, d in changes:
        for i in range(j, N): off[i] += d
    cells = [r * W + col for col in order for r in range(R)]
    g = ['?'] * N; seen = set()
    for j in range(N):
        i = j + off[j]
        if 0 <= i < len(stream) and i not in seen:
            g[cells[j]] = stream[i]; seen.add(i)
    return ''.join(g)

def grid_plain(stream, order):  # no changes: stream as received, padded or cut to N
    return grid_from(stream, order, [])

# ---------- letter model ----------
# Russian of CypherSolver's own readings (Cyrillic, transliterated as in the 1920 telegrams) plus the Latin
# decryptions of rossia1920, kopp1920*, chicherin19* and salambo*; interpolated 4-gram model.
TR = dict(zip('абвгдезийклмнопрстуфхцыэё', 'abvgdeziiklmnoprstufhcyee'))
TR.update({'ж': 'j', 'ч': 'ch', 'ш': 'sh', 'щ': 'sc', 'ю': 'iu', 'я': 'ia', 'ь': '', 'ъ': '', 'і': 'i', 'ѣ': 'e'})
seen_p = set(); parts = []
for f in sorted(glob.glob(os.path.join(CS, 'targets', '*', '**', '*.md'), recursive=True)):
    t = open(f, encoding='utf8', errors='ignore').read()
    if len(re.findall('[а-я]', t)) < 400: continue
    for para in t.split('\n'):
        w = re.findall('[А-Яа-яёіѣ]+', para)
        if len(w) >= 6:
            p = ''.join(TR.get(c, '') for c in ' '.join(w).lower())
            if p not in seen_p: seen_p.add(p); parts.append(p)
for pat in ['rossia1920/*/decryption.txt', 'kopp1920*/decryption*.txt', 'chicherin19[12]*/decryption*.txt', 'salambo*/decryption*.txt']:
    for f in sorted(glob.glob(os.path.join(CS, 'targets', pat))):
        t = open(f, errors='ignore').read()
        if not re.search('[а-я]', t): parts.append(re.sub('[^a-z]', '', t.lower()))
txt = ''.join(parts)
C = [dict() for _ in range(5)]
for n in range(1, 5):
    d = C[n]
    for i in range(len(txt) - n + 1):
        k = txt[i:i + n]; d[k] = d.get(k, 0) + 1
CTX = [dict() for _ in range(5)]
for n in range(2, 5):
    for k, v in C[n].items(): CTX[n][k[:-1]] = CTX[n].get(k[:-1], 0) + v
TOT1 = sum(C[1].values())
from functools import lru_cache
@lru_cache(maxsize=None)
def prob(k):
    if len(k) == 1: return (C[1].get(k, 0) + 0.5) / (TOT1 + 13.0)
    low = prob(k[1:]); n = len(k)
    return (C[n].get(k, 0) + 8 * low) / (CTX[n].get(k[:-1], 0) + 8)
@lru_cache(maxsize=None)
def lp(k): return math.log10(prob(k))
def score(g):
    s = n = 0
    for i in range(len(g) - 3):
        t = g[i:i + 4]
        if '?' in t: continue
        s += lp(t); n += 1
    return s / n

def stats(xs):
    m = sum(xs) / len(xs); sd = (sum((x - m) ** 2 for x in xs) / len(xs)) ** 0.5
    return max(xs), m, sd

print(f'Model: interpolated letter 4-grams from {len(txt)} letters of CypherSolver Russian readings and decryptions ({CS})')
print(f'Transcription: {len(groups)} groups, {len(raw)} signs ({raw.count("?")} unread)')

# ---------- 1. the order ----------
src = json.load(open(os.path.join(CS, 'targets', 'rossia1920', 'keys.json')))['6243']['readout_order_zero_based']
assert src == ORDER, 'order differs from rossia1920/keys.json entry 6243'
print('\n1. Order = CypherSolver rossia1920/keys.json entry 6243 (dispatch 279, ROSSIA 7805 = key 7), width 23: identical')

# ---------- 2. the frame ----------
g = grid_from(stream, ORDER, key['stream_changes'])
assert g == open(P('grid.txt')).read().strip(), 'grid does not rebuild'
print(f'\n2. Frame rebuilt: {N} cells, {g.count("?")} unknown; changes {key["stream_changes"]} plus one lost letter before {k0}')
real = score(g)
print(f'   score of the frame: {real:.3f}')

# ---------- 3. controls ----------
random.seed(1); ro = []
for _ in range(999):
    q = ORDER[:]; random.shuffle(q); ro.append(score(grid_from(stream, q, key['stream_changes'])))
mx, m, sd = stats(ro)
print(f'\n3a. 999 random width-23 orders, same frame: best {mx:.3f}, mean {m:.3f}, sd {sd:.3f}; real is z = {(real - m) / sd:.1f}; exceedances {sum(x >= real for x in ro)}')
random.seed(2); sh = []
letters = list(stream)
for _ in range(999):
    random.shuffle(letters); sh.append(score(grid_from(''.join(letters), ORDER, key['stream_changes'])))
mx, m, sd = stats(sh)
print(f'3b. 999 letter-shuffled streams, same order and frame: best {mx:.3f}, mean {m:.3f}, sd {sd:.3f}; real is z = {(real - m) / sd:.1f}; exceedances {sum(x >= real for x in sh)}')
g0 = grid_from(raw, ORDER, [])
print(f'3c. same order with no stream changes at all: {score(g0):.3f}')

# ---------- 4. words ----------
rows = list(csv.DictReader(open(P('words.tsv')), delimiter='\t'))
assert ''.join(x['received'] for x in rows) == g, 'words.tsv does not cover the grid in order'
E = [x for x in rows if x['tier'] == 'E']; C = [x for x in rows if x['tier'] == 'C']
for x in E: assert x['reading'].replace(' ', '') == x['received'], x
for x in C: assert x['reading'].replace(' ', '') != x['received'], x
n = len(E) + len(C)
kept = tot = 0
for x in E + C:
    t = re.sub(r'\{[^}]*\}', '', x['reading']).replace('[', '').replace(']', '').replace(' ', '')
    sm = difflib.SequenceMatcher(None, x['received'], t, autojunk=False)
    kept += sum(b.size for b in sm.get_matching_blocks()); tot += len(x['received'])
print(f'\n4. Words: {n} ({len(E)} exact, {len(C)} corrected, 0 unread; separators "x" not counted)')
print(f'   exact share {len(E)}/{n} = {100 * len(E) / n:.1f}%; received letters kept in the reading {kept}/{tot} = {100 * kept / tot:.1f}%')

# ---------- 5. refit control (optional, slow): python3 check.py CS --refit 20 ----------
def refit(order, st, maxc=9, step=2):
    ch = []; best = score(grid_from(st, order, ch))
    for _ in range(maxc):
        cand = None
        for j in range(0, N, step):
            for d in (-2, -1, 1, 2, 3, 4, 5, 6):
                v = score(grid_from(st, order, ch + [[j, d]]))
                if cand is None or v > cand[0]: cand = (v, [j, d])
        if cand[0] <= best + 0.002: break
        best = cand[0]; ch.append(cand[1])
    return best, ch
if '--refit' in sys.argv:
    K = int(sys.argv[sys.argv.index('--refit') + 1])
    rb, rch = refit(ORDER, raw)
    print(f'\n5. Same greedy refit (up to 9 changes, no lost-letter insertion, steps of 2) from the bare transcription:')
    print(f'   order of 6243: {rb:.3f} with changes {rch}')
    random.seed(3); vals = []
    for i in range(K):
        q = ORDER[:]; random.shuffle(q); v, _ = refit(q, raw); vals.append(v)
        print(f'   random order {i + 1}: {v:.3f}', flush=True)
    mx, m, sd = stats(vals)
    print(f'   {K} random orders, each refitted: best {mx:.3f}, mean {m:.3f}, sd {sd:.3f}; order of 6243 z = {(rb - m) / sd:.1f}')
