"""Recount every number in the paper on dispatch 113 (CypherSolver catalogue 6214).

  python3 check.py                 # counts only (no other files needed)
  python3 check.py CS              # counts + language-model controls; CS = a clone of
                                   # https://github.com/dbourdeau/cyphersolver (checked at 9f16294).
                                   # The model uses targets/stomoniakov1921/ru_wiki_corpus.txt.gz and the
                                   # reading*.md / decryption*.txt files of the target folders whose names
                                   # begin rossia1920, kopp1920, chicherin19, salambo, violet1920
                                   # (a sparse checkout of those folders is enough).
"""
import json, random, re, sys

K = json.load(open('key.json'))
ORDER, N, W = K['order_sent_zero_based'], K['cells'], K['width']
H, R = N // W, N % W
assert sorted(ORDER) == list(range(W)) and (H, R) == (9, 5)

# --- the received stream ---------------------------------------------------
rows = [l.rstrip('\n').split('\t') for l in open('transcription.txt', encoding='utf-8')
        if l[0].isdigit()]
assert len(rows) == 36
groups = []      # (group number, letters as used for scoring, W letters, T letters)
for g, w, t in rows:
    pick = t if K['copy_choice'].get(g) == 'T' or w == '-' else w
    groups.append((int(g), pick, w if w != '-' else t, t))
stream, alt = [], []     # alt[i] = set of letters the two copies give for stream position i
for g, x, w, t in groups:
    if g == 1:
        part = [{'r'}, {'i'}, set(), {'l'}, {'t'}]       # 'rilt': first sent column, rows 0-4
    elif g == 2:
        part = [set()] * 5                              # '08': rows 5-9 of that column lost
    else:
        part = [{a, b} for a, b in zip(w, t)]
    stream += [x[i] if g > 2 else ('ri?lt' if g == 1 else '?????')[i] for i in range(5)]
    alt += part
    if g == K['frame']['lost_group_after']:
        stream += ['?'] * 5; alt += [set()] * 5          # group lost in both copies
assert len(stream) == N == len(alt), len(stream)

def decrypt(s, order):
    grid, p = [None] * N, 0
    for c in order:
        h = H + (c < R)
        for j in range(h):
            grid[c + W * j] = s[p + j]
        p += h
    return grid

grid = decrypt(stream, ORDER)
grid_alt = decrypt(alt, ORDER)
print('Deciphered grid (? = no received letter; letters as chosen in key.json):')
for i in range(0, N, W):
    print('  ' + ''.join(grid[i:i + W]))

# --- the reading ---------------------------------------------------------------
words = [l.rstrip('\n').split('\t') for l in open('words.tsv', encoding='utf-8')][1:]
plain = ''.join(w[1] for w in words)
assert len(plain) == N, len(plain)
p = 0; exact = 0; marked = []
received = sum(1 for c in grid_alt if c)
same = sum(1 for a, b in zip(grid_alt, plain) if b in a)
for n, wd, ru in words:
    cells = grid_alt[p:p + len(wd)]
    m = ''.join(ch if ch in g else '[' + ch + ']' for g, ch in zip(cells, wd)).replace('][', '')
    ok = all(ch in g for g, ch in zip(cells, wd))
    lost = any(not g for g in cells)
    exact += ok
    marked.append((m, ok, lost))
    p += len(wd)
print('\nReading:', ' '.join(m for m, _, _ in marked))
nl = sum(1 for _, ok, lost in marked if lost)
print('\nwords %d; exact %d (%.1f%%); touching a lost cell %d; ceiling %d (%.1f%%)'
      % (len(words), exact, 100 * exact / len(words), nl, len(words) - nl, 100 * (len(words) - nl) / len(words)))
print('cells %d; received %d; received and equal to the reading %d (%.1f%%); corrected %d'
      % (N, received, same, 100 * same / N, received - same))

# --- lost-group placement and controls (need the CypherSolver clone) ------------------
if len(sys.argv) > 1:
    import glob, gzip
    import numpy as np
    CS = sys.argv[1].rstrip('/') + '/targets/'
    BASE = {"а":"a","б":"b","в":"v","г":"g","д":"d","е":"e","ё":"e","ж":"j","з":"z","и":"i","й":"i","к":"k","л":"l","м":"m","н":"n","о":"o","п":"p","р":"r","с":"s","т":"t","у":"u","ф":"f","ч":"ch","ш":"sh","ъ":"","ь":"","ы":"y","э":"e"}
    def tr(t, seed):
        r = random.Random(seed); o = []
        for c in t.lower():
            if c in BASE: o.append(BASE[c])
            elif c == 'ю': o.append(r.choice(['iu', 'iu', 'u', 'ju']))
            elif c == 'я': o.append(r.choice(['ia', 'ia', 'a', 'ja']))
            elif c == 'х': o.append(r.choice(['h', 'h', 'h', 'kh', 'ch', 'x']))
            elif c == 'ц': o.append(r.choice(['c', 'c', 'z', 'ts']))
            elif c == 'щ': o.append(r.choice(['sch', 'sc', 'shch']))
            elif c == '.' and r.random() < .35: o.append(r.choice(['stop', 'tchk', 'x']))
        return ''.join(o)
    parts = [tr(gzip.open(CS + 'stomoniakov1921/ru_wiki_corpus.txt.gz', 'rt', encoding='utf8').read(), 1)]
    dom = []
    FOLDERS = ('rossia1920', 'kopp1920', 'chicherin19', 'salambo', 'violet1920')
    def mine(f): return f[len(CS):].split('/')[0].startswith(FOLDERS)
    for f in sorted(x for x in glob.glob(CS + '**/reading*.md', recursive=True) if mine(x)):
        t = open(f, encoding='utf8').read()
        t = '\n'.join(l for l in t.split('\n') if not l.startswith(('#', '>', '|', '-')))
        dom.append(re.sub(r'\[|\]|\?|…', '', t))
    d = '\n'.join(dom)
    for s in range(6): parts.append(tr(d, s + 10))
    dec = []
    for f in sorted(x for x in glob.glob(CS + '**/decryption*.txt', recursive=True) if mine(x) and 'chicherin1920no113' not in x):
        ls = [l.strip() for l in open(f, encoding='utf8')]
        ls = [l for l in ls if re.fullmatch(r'[a-z?.]{8,}', l)]
        dec.append(re.sub('[^a-z]', '', ''.join(ls)))
    parts += dec * 4
    S = ''.join(parts); a = np.frombuffer(S.encode(), dtype=np.uint8).astype(np.int64) - 97
    pr = np.bincount(a, minlength=26) + 1.; pr = pr / pr.sum()
    for n in (2, 3, 4):
        idx = np.zeros(len(a) - n + 1, dtype=np.int64)
        for i in range(n): idx = idx * 26 + a[i:len(a) - n + 1 + i]
        c = np.bincount(idx, minlength=26 ** n).astype(float).reshape(-1, 26)
        low = np.tile(pr.reshape(-1, 26), (26, 1)) if n > 2 else np.tile(pr, (26, 1))
        pr = ((c + 6 * low) / (c.sum(1, keepdims=True) + 6)).reshape(-1)
    Q = np.log(pr)
    def score(g):
        v = [ord(x) - 97 if x != '?' else -1 for x in g]
        s = [Q[((v[i]*26+v[i+1])*26+v[i+2])*26+v[i+3]] for i in range(len(v) - 3) if min(v[i:i+4]) >= 0]
        return sum(s) / len(s)
    real = score(grid)
    print('\nscore (mean natural-log 4-gram probability): %.3f' % real)
    # placement of the lost group
    base = [x for x in stream]
    body = [x for g, x, *_ in groups if g > 2]
    res = []
    for k in range(len(body) + 1):
        st = list('ri?lt') + ['?'] * 5
        for i, x in enumerate(body):
            if i == k: st += ['?'] * 5
            st += list(x)
        if k == len(body): st += ['?'] * 5
        res.append((score(decrypt(st, ORDER)), k))
    res.sort(reverse=True)
    names = [x for g, x, *_ in groups if g > 2]
    print('lost group: best after %s (%.3f); next after %s (%.3f), %s (%.3f)' % (
        names[res[0][1] - 1], res[0][0], names[res[1][1] - 1], res[1][0], names[res[2][1] - 1], res[2][0]))
    rnd = random.Random(1920)
    ro = []
    for _ in range(999):
        o = ORDER[:]; rnd.shuffle(o); ro.append(score(decrypt(stream, o)))
    known = [x for x in stream if x != '?']
    sh = []
    for _ in range(999):
        k2 = known[:]; rnd.shuffle(k2); it = iter(k2)
        s2 = [next(it) if x != '?' else '?' for x in stream]
        sh.append(score(decrypt(s2, ORDER)))
    m1, s1 = np.mean(ro), np.std(ro); m2, s2_ = np.mean(sh), np.std(sh)
    print('999 random orders: best %.3f, mean %.3f, sd %.3f, z %.1f, at or above %d' % (max(ro), m1, s1, (real - m1) / s1, sum(x >= real for x in ro)))
    print('999 shuffled streams: best %.3f, mean %.3f, sd %.3f, z %.1f, at or above %d' % (max(sh), m2, s2_, (real - m2) / s2_, sum(x >= real for x in sh)))
