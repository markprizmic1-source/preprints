#!/usr/bin/env python3
"""Recount every number in the paper on CypherSolver catalogue 6220 (Chicherin to Litvinov,
ROSSIA no. 362, 22 February 1920). Run in this folder:  python3 check.py
The language-model controls need lm.bin; build it with  python3 mklm.py /path/to/cyphersolver
(or pass --cs /path/to/cyphersolver and check.py builds it). Output: check_output.txt."""
import json, random, statistics, sys, os, collections

K = json.load(open('key.json'))
out = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

# ---------------------------------------------------------------- 1. the three copies, collated
def load(f):
    return ''.join(x for l in open(f, encoding='utf-8') if not l.startswith('#') for x in l.split())
L = load('transcription_L.txt')
for a, b in (('biq??', 'biq'), ('cpm??', 'cpm'), ('tq???', 'tq'), ('?nseh', 'nseh')):
    L = L.replace(a, b)          # damaged Lwow groups: the illegible tails are left out
S = load('transcription_S10.txt'); Kc = load('transcription_K.txt')

def nw(a, b):
    n, m = len(a), len(b); G = -2
    sc = [[0]*(m+1) for _ in range(n+1)]; bt = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1): sc[i][0] = i*G; bt[i][0] = 1
    for j in range(1, m+1): sc[0][j] = j*G; bt[0][j] = 2
    for i in range(1, n+1):
        ai = a[i-1]
        for j in range(1, m+1):
            bj = b[j-1]; s = 0 if bj in '-?' or ai in '-?' else (2 if ai == bj else -1)
            d = sc[i-1][j-1]+s; u = sc[i-1][j]+G; l = sc[i][j-1]+G
            if d >= u and d >= l: sc[i][j] = d; bt[i][j] = 0
            elif u >= l: sc[i][j] = u; bt[i][j] = 1
            else: sc[i][j] = l; bt[i][j] = 2
    al = ['']*n; ins = ['']*(n+1); i, j = n, m
    while i > 0 or j > 0:
        t = bt[i][j] if i > 0 and j > 0 else (1 if i > 0 else 2)
        if t == 0: al[i-1] = b[j-1]; i -= 1; j -= 1
        elif t == 1: al[i-1] = ''; i -= 1
        else: ins[i] = b[j-1]+ins[i]; j -= 1
    return al, ins

aS, iS = nw(L, S); aK, iK = nw(L, Kc)
C = []; mp = []; nsub = nins = 0
for i in range(len(L)+1):
    a, b = iS[i], iK[i]
    if a and b:                                   # letters both other copies have and Lwow lacks
        x = a if len(a) >= len(b) else b
        for ch in x: C.append(ch); mp.append(None)
        nins += len(x)
    if i == len(L): break
    v = {}
    for c in (L[i], aS[i], aK[i]):
        if c in ('-', '?'): continue
        key = c if c else 'DEL'; v[key] = v.get(key, 0)+1
    best = max(v.items(), key=lambda t: (t[1], t[0] == L[i]))[0] if v else L[i]
    if best != L[i]: nsub += 1
    if best != 'DEL': C.append(best); mp.append(i)
C = ''.join(C)
say('## 1. Copies')
say(f'letters: Lwow {len(L)}, Station 10 {len(S.replace("-",""))}, Krakow {len(Kc.replace("-",""))}; '
    f'majority text {len(C)} letters (grid 875); {nsub} Lwow letters outvoted, {nins} letters added from S10+K')

def agree(x, y):
    al, _ = nw(x, y); n = sum(1 for p, q in zip(x, al) if q and p not in '-?' and q not in '-?'); k = sum(1 for p, q in zip(x, al) if q and p == q)
    return k, n
for name, f1, f2 in (('S10', 'transcription_S10.txt', 'transcription_S10_second.txt'), ('K', 'transcription_K.txt', 'transcription_K_second.txt')):
    k, n = agree(load(f1), load(f2)); say(f'{name}: first and second (blind) reading agree on {k}/{n} aligned letters = {100*k/n:.1f}%')

# ---------------------------------------------------------------- 2. order and frame
o = K['order']['readout_order_zero_based']; FR = K['frame']['blocks']
def build(order, blocks, stream):
    g = ['?']*875; used = {}; lost = []
    for k, (a, s, b) in enumerate(blocks):
        for r in range(35):
            st = 35*k+r+(a if r < s else b); cell = r*25+order[k]
            if 0 <= st < len(stream) and st not in used: used[st] = cell; g[cell] = stream[st]
            else: lost.append((k, r))
    return ''.join(g), used, lost
grid, used, lost = build(o, FR, C)
unused = [(s, C[s]) for s in range(len(C)) if s not in used]
say('\n## 2. Frame')
say(f'lost cells (stream letter already used): {lost}; stream letters left over: {unused}')
say('grid (? = lost):'); [say('  '+grid[r*25:(r+1)*25]) for r in range(35)]
cellstream = {c: s for s, c in used.items()}

# ---------------------------------------------------------------- 3. words and tiers
rows = [l.rstrip('\n').split('\t') for l in open('words.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]
assert ''.join(r[0] for r in rows) == grid, 'words.tsv does not spell the grid'
PAIRS = {tuple(sorted(p)) for p in K['lookalike_pairs']['pairs']}
look = lambda x, y: tuple(sorted((x, y))) in PAIRS
RS = {tuple(k): v for k, v in json.load(open(K['rossia_pairs']['file'])).items()}
RP = {k for k, v in RS.items() if v >= K['rossia_pairs']['threshold']}
ATT = set(K['rereads']['attested']); ALT = set(K['rereads']['alternate'])
def copies(cell):
    st = cellstream.get(cell)
    if st is None or mp[st] is None: return ()
    i = mp[st]; return tuple(ch for ch in (L[i], aS[i], aK[i]) if ch and ch not in '-?')

def tiers(pairfn):
    p = 0; T = collections.Counter(); per = []
    for c, w, *rest in rows:
        if w.startswith('['): T['unread'] += 1; per.append((w, 'unread')); p += len(c); continue
        if c == w: T[0] += 1; per.append((w, 'literal')); p += len(c); continue
        if len(c) != len(w): T['restored'] += 1; per.append((w, 'restored')); p += len(c); continue
        lv = 0
        for j, (x, y) in enumerate(zip(c, w)):
            if x == y: continue
            if x == '?': lv = 9; break
            t = copies(p+j)
            if y in t or w in ATT: l = 1
            elif any(look(ch, y) for ch in t): l = 2
            elif w in ALT: l = 3
            elif pairfn(x, y): l = 4
            else: l = 9
            lv = max(lv, l)
        T[lv if lv < 9 else 'restored'] += 1
        per.append((w, {1: 'attested', 2: 'lookalike', 3: 'reread', 4: 'rossia'}.get(lv, 'restored') if lv else 'literal'))
        p += len(c)
    return T, per
T, per = tiers(lambda x, y: tuple(sorted((x, y))) in RP)
W = len(rows)
say('\n## 3. Count')
cum = 0
for lab, key in (('literal (the letters of the majority text)', 0), ('+ attested (every wrong letter stands in some copy)', 1),
                 ('+ look-alike (a copy has a letter readers confuse with it)', 2), ('+ re-read alternative', 3),
                 ('+ common ROSSIA slip (other telegrams)', 4)):
    cum += T[key]; say(f'{lab:62s} {cum:3d}/{W} = {100*cum/W:.1f}%')
say(f'restored (needs a correction with no support): {T["restored"]}; unread: {T["unread"]}; words: {W}')
say('restored:', [w for w, t in per if t == 'restored']); say('unread:', [w for w, t in per if t == 'unread'])
lit_letters = sum(1 for x, y in zip(''.join(r[0] for r in rows), ''.join(r[1] if not r[1].startswith('[') else '#'*len(r[0]) for r in rows)) if x == y)
say(f'letters of the grid equal to the reading: {lit_letters}/875 = {100*lit_letters/875:.1f}%')

# ---------------------------------------------------------------- 4. controls on the errors
err = []; shared = []; p = 0
for c, w, *rest in rows:
    if not w.startswith('[') and len(c) == len(w):
        for j, (x, y) in enumerate(zip(c, w)):
            if x != y and x != '?':
                err.append((x, y)); t = copies(p+j)
                if t and all(ch == x for ch in t): shared.append((x, y))
    p += len(c)
def shuf(pairs, fn, n, seed):
    xs = [x for x, _ in pairs]; ys = [y for _, y in pairs]; rng = random.Random(seed); cs = []
    for _ in range(n): rng.shuffle(xs); cs.append(sum(fn(a, b) for a, b in zip(xs, ys) if a != b))
    return cs
say('\n## 4. Controls on the wrong letters')
obs = sum(look(x, y) for x, y in err); cs = shuf(err, look, 10000, 1)
say(f'all {len(err)} wrong letters: {obs} in look-alike pairs; shuffled 10,000x mean {statistics.mean(cs):.1f}, max {max(cs)}, >= observed {sum(c>=obs for c in cs)}')
obs = sum(look(x, y) for x, y in shared); cs = shuf(shared, look, 10000, 2)
say(f'{len(shared)} wrong letters identical in every copy: {obs} in look-alike pairs; shuffled mean {statistics.mean(cs):.1f}, max {max(cs)}, >= observed {sum(c>=obs for c in cs)}')
M = {'a':'.-','b':'-...','c':'-.-.','d':'-..','e':'.','f':'..-.','g':'--.','h':'....','i':'..','j':'.---','k':'-.-','l':'.-..','m':'--','n':'-.','o':'---','p':'.--.','q':'--.-','r':'.-.','s':'...','t':'-','u':'..-','v':'...-','w':'.--','x':'-..-','y':'-.--','z':'--..'}
def ed(a, b):
    d = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        pv, d[0] = d[0], i
        for j, y in enumerate(b, 1): pv, d[j] = d[j], min(d[j]+1, d[j-1]+1, pv+(x != y))
    return d[-1]
morse = lambda x, y: ed(M[x], M[y]) <= 1
obs = sum(morse(x, y) for x, y in err); cs = shuf(err, morse, 10000, 3)
say(f'Morse one-element slips among all wrong letters: {obs}; shuffled mean {statistics.mean(cs):.1f}, >= observed {sum(c>=obs for c in cs)}/10000 (no excess)')
allp = [(a, b) for a in 'abcdefghijklmnopqrstuvwxyz' for b in 'abcdefghijklmnopqrstuvwxyz' if a < b]
rng = random.Random(4); add = []
for _ in range(2000):
    Sx = set(rng.sample(allp, len(RP))); Tx, _ = tiers(lambda x, y: tuple(sorted((x, y))) in Sx); add.append(Tx[4])
say(f'ROSSIA slip tier: {len(RP)} pairs add {T[4]} words; 2,000 random sets of {len(RP)} pairs add mean {statistics.mean(add):.2f}, max {max(add)}, >= {T[4]}: {sum(a>=T[4] for a in add)}')

# ---------------------------------------------------------------- 5. language-model controls
if '--cs' in sys.argv and not os.path.exists('lm.bin'):
    os.system(f'python3 mklm.py {sys.argv[sys.argv.index("--cs")+1]}')
say('\n## 5. Language model')
if os.path.exists('lm.bin'):
    import array
    Q = array.array('f'); Q.frombytes(open('lm.bin', 'rb').read())
    def score(g):
        v = [ord(ch)-97 if 'a' <= ch <= 'z' else 26 for ch in g]
        return sum(Q[((v[i-3]*27+v[i-2])*27+v[i-1])*27+v[i]] for i in range(3, len(v)))/(len(v)-3)
    real = score(grid)
    flat, _, _ = build(o, [[0, 35, 0]]*25, C)
    rng = random.Random(5); ro = []
    for _ in range(999):
        oo = o[:]; rng.shuffle(oo); ro.append(score(build(oo, FR, C)[0]))
    rs = []
    for _ in range(999):
        cc = list(C); rng.shuffle(cc); rs.append(score(build(o, FR, ''.join(cc))[0]))
    z1 = (real-statistics.mean(ro))/statistics.pstdev(ro); z2 = (real-statistics.mean(rs))/statistics.pstdev(rs)
    say(f'order and frame: {real:.3f}; same order, no frame: {score(flat):.3f}')
    say(f'999 random orders, same frame: best {max(ro):.3f}, mean {statistics.mean(ro):.3f} (sd {statistics.pstdev(ro):.3f}); z = {z1:.1f}')
    say(f'999 shuffled streams, same order and frame: best {max(rs):.3f}, mean {statistics.mean(rs):.3f} (sd {statistics.pstdev(rs):.3f}); z = {z2:.1f}')
else:
    say('lm.bin not found: run  python3 mklm.py /path/to/cyphersolver  (skipped)')
open('check_output.txt', 'w', encoding='utf-8').write('\n'.join(out)+'\n')
