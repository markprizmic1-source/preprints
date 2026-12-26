"""Recount every number in the paper on radiogram 485 (CAW-WBH I.301.8.660/7 pp. 35-36).

python3 check.py                      # decryption and counts, from the files here alone
python3 check.py /path/to/cyphersolver   # also the control: the key against 1000 shuffled orders,
                                         # scored with letter statistics from CypherSolver's own
                                         # decryptions of this traffic (targets/salambo*, kopp1920*,
                                         # chicherin1920*, karakhan1920*, moscow1920*)
"""
import sys, os, re, json, csv, glob, math, random, statistics as st
from collections import Counter

H = os.path.dirname(os.path.abspath(__file__))
f = lambda n: os.path.join(H, n)


def tape(name):
    t = open(f(name)).read()
    return re.sub('[^a-z?]', '', t)


def groups(name):
    return open(f(name)).read().split()


def gapped(s, gaps, n):
    out, p = '', 0
    for k in sorted(gaps, key=int):
        out += s[p:int(k)] + '?' * gaps[k]
        p = int(k)
    out += s[p:]
    assert len(out) == n, (len(out), n)
    return out


def decrypt(ct, order):
    w = len(order); q, r = divmod(len(ct), w); buf = ['?'] * len(ct); p = 0
    for c in order:
        for i in range(q + (c < r)):
            buf[i * w + c] = ct[p]; p += 1
    return ''.join(buf)


key = json.load(open(f('key.json')))
order, W, N = key['send_order'], key['width'], key['declared_cells']
assert sorted(order) == list(range(W))

# 1. transcription
g2, g1 = groups('transcription.txt'), groups('transcription_pass1.txt')
s, s1 = tape('transcription.txt'), tape('transcription_pass1.txt')
print(f"transcription: {len(g2)} groups, {len(s)} letters received (declared {N}; {N - len(s)} cells lost)")
diff = [(a, b) for a, b in zip(g1, g2) if a != b]
print(f"second pass changed {len(diff)} groups: " + ', '.join(f'{a}->{b}' for a, b in diff))

# 2. decryption
plain = decrypt(gapped(s, key['gaps_before_tape_offset'], N), order)
stored = ''.join(l.strip() for l in open(f('decryption.txt')))
assert plain == stored, 'decryption.txt does not match transcription + key'
print(f"decryption: {N} cells in {math.ceil(N / W)} rows of {W}; matches decryption.txt")

# 3. reading, cell by cell
rows = [l.rstrip('\n') for l in open(f('reading_rows.txt')) if not l.startswith('#')]
R = ''.join(rows); assert len(R) == N
assert all(a == b for a, b in zip(R, plain) if a.islower()), 'a lower-case cell differs from the key output'
same = sum(a.islower() for a in R)
gapfill = sum(a.isupper() and b == '?' for a, b in zip(R, plain))
changed = sum(a.isupper() and b != '?' for a, b in zip(R, plain))
unread = R.count('.')
print(f"cells: {same} as the key gives them ({same / N:.1%}); {changed} letters changed; {gapfill} lost cells filled; {unread} not read")
pairs = Counter((b, a.lower()) for a, b in zip(R, plain) if a.isupper() and b != '?')
print("commonest changes (received->read): " + ', '.join(f'{b}->{a} {n}' for (b, a), n in pairs.most_common(8)))

# 4. reading, word by word
Wd = list(csv.DictReader(open(f('words.tsv')), delimiter='\t')); c = Counter(w['status'] for w in Wd); n = len(Wd)
print(f"words: {n}; whole from the key {c['E']} ({c['E'] / n:.1%}); identified with letters in brackets {c['C']}; "
      f"identified in all {c['E'] + c['C']} ({(c['E'] + c['C']) / n:.1%}); not read {c['U']}")

# 5. control (optional)
if len(sys.argv) > 1:
    T = []
    for d in sorted(glob.glob(os.path.join(sys.argv[1], 'targets', '*'))):
        if re.match(r'(salambo|kopp1920|chicherin1920|karakhan1920|moscow1920)', os.path.basename(d)) and os.path.exists(d + '/decryption.txt'):
            T.append(re.sub('[^a-z?]', '', open(d + '/decryption.txt', encoding='utf-8', errors='ignore').read().lower()))

    def cnt(n):
        a, b = Counter(), Counter()
        for t in T:
            for i in range(len(t) - n + 1):
                x = t[i:i + n]
                if '?' not in x: a[x] += 1; b[x[:-1]] += 1
        return a, b
    bi, tri = cnt(2), cnt(3); uni = Counter(''.join(T).replace('?', '')); U = sum(uni.values())

    def lp(g):
        pu = (uni[g[-1]] + 1) / (U + 26); pb = (bi[0][g[-2:]] + 8 * pu) / (bi[1][g[-2]] + 8)
        return math.log(pb / pu) if len(g) == 2 else math.log(((tri[0][g] + 6 * pb) / (tri[1][g[:2]] + 6)) / pu)

    def score(t):
        S = k = 0
        for i in range(1, len(t)):
            a = t[max(0, i - 2):i + 1]
            if '?' in a[-2:]: continue
            if len(a) == 3 and a[0] == '?': a = a[1:]
            S += lp(a); k += 1
        return S / k
    ct = gapped(s, key['gaps_before_tape_offset'], N)
    obs = score(decrypt(ct, order)); random.seed(20261226)
    v = [score(decrypt(ct, random.sample(order, W))) for _ in range(1000)]
    print(f"control: {len(T)} decryptions in the model; key {obs:.4f}; 1000 shuffled orders mean {st.mean(v):.4f}, "
          f"sd {st.pstdev(v):.4f}, best {max(v):.4f}; z = {(obs - st.mean(v)) / st.pstdev(v):.1f}; shuffles at or above the key: {sum(x >= obs for x in v)}")
