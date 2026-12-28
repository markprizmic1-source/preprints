"""check.py - rebuilds the decryption of SWET no. 753 (CypherSolver catalogue 11240)
from the transcription, the corrections, the framing and the key, and recounts every
number quoted in the paper.  Python 3, numpy only.  Run:  python3 check.py
"""
import csv, gzip, json, os, random, re, sys
CS = sys.argv[1] if len(sys.argv) > 1 else '.'   # CypherSolver clone (dbourdeau/cyphersolver)
OR = sys.argv[2] if len(sys.argv) > 2 else '.'   # Oranchak clone (doranchak/misc-crypto-mysteries)
def src(rel_cs, local):
    return local if os.path.exists(local) else rel_cs
import numpy as np

# --- inputs -----------------------------------------------------------------
fields = []
for line in open(src(os.path.join(OR,'cyphersolver-6254-radiogram/swet_open/transcripts/11240.txt'),'transcription_oranchak_11240.txt')):
    if re.match(r'L\d', line):
        fields += line.split(':', 1)[1].split()
counters = [f for f in fields if re.fullmatch(r'00(025|050|075|100|125|150)', f)]
fields = [f for f in fields if f not in counters]
fr = json.load(open('framing_11240.json'))
for old, new in fr['corrections']:
    fields[fields.index(old)] = new   # each correction checked on the page
fields = [f + '?' * (5 - len(f)) if len(f) < 5 else f for f in fields]
order = json.load(open('order_049.json'))['order']
key = {r['pair']: r['value'] for r in csv.DictReader(open(src(os.path.join(CS,'targets/swet1921_latin/extended_key.tsv'),'key_latin_ext.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)}

# --- framing: opener aside, digit 3 of body groups 1-10 and the two groups before the last are indicators
opener, body = fields[0], fields[1:]
n = len(body)
raw = []
for i, g in enumerate(body):
    if i in (n - 3, n - 2):
        continue
    raw += [c for d, c in enumerate(g) if i >= 10 or d != 2]

def build(raw, gaps):
    seq, p, gi, gs = [], 0, 0, sorted(gaps)
    while p <= len(raw):
        while gi < len(gs) and gs[gi][0] == p:
            c = gs[gi][1]
            if c > 0:
                seq += ['?'] * c
            else:
                p += -c
            gi += 1
        if p < len(raw):
            seq.append(raw[p])
        p += 1
    return seq

def invert(seq, order):
    w = len(order); size = len(seq); row = [None] * size
    pos = (i for col in order for i in range(col, size, w))
    for q, it in zip(pos, seq):
        row[q] = it
    return row

L = fr['length']
seq = build(raw, fr['gaps'])
fill = len(seq) - L
row = invert(seq[:L], order)   # the grid holds L cells; the fill digits at the end are dropped
pairs = [row[i] + row[i + 1] for i in range(0, len(row) - 1, 2)]
text = ''.join(key.get(p, '?') if '?' not in p else '?' for p in pairs)

# --- language score (CypherSolver de-trim 4-gram counts) ----------------------
a = np.frombuffer(gzip.open(src(os.path.join(CS,'targets/swet1921_latin/de-trim.u32.gz'),'de-trim.u32.gz')).read(), dtype='<u4').astype(float)
o = 26 + 26**2 + 26**3
q = a[o:o + 26**4].reshape(26, 26, 26, 26) + 0.5
lp = np.log(q / q.sum(axis=3, keepdims=True))
def score(pairs):
    segs, cur = [], []
    for p in pairs:
        v = key.get(p, '?') if '?' not in p else '?'
        if v in ('?', '.', ''):
            segs.append(cur); cur = []
        else:
            cur.append(v.strip())
    segs.append(cur)
    tot = n4 = 0
    for s in segs:
        x = [ord(c) - 97 for c in ''.join(s) if 'a' <= c <= 'z']
        for i in range(3, len(x)):
            tot += lp[x[i-3], x[i-2], x[i-1], x[i]]; n4 += 1
    return tot / max(n4, 1), n4

# --- words ---------------------------------------------------------------------
words = [r for r in csv.DictReader(open('words_11240.tsv'), delimiter='\t')]
# recount: a word is literal if it occurs exactly in the decryption near its expected place
p, recount = 0, []
for r in words:
    w = r['word']; i = text.find(w, max(0, p - 3), p + len(w) + 12)
    if i != -1: recount.append('literal'); p = i + len(w)
    else: recount.append('hole'); p += len(w)
assert recount == [r['status'] for r in words], 'word list disagrees with the decryption'
lit = recount.count('literal')

s, n4 = score(pairs)
print('transcribed groups incl. opener:', len(fields), ' counters removed:', len(counters))
print('raw payload digits:', len(raw), ' after framing:', len(seq), ' grid length:', L, ' fill:', fill)
print('pairs:', len(pairs), ' unknown pairs:', sum('?' in p or key.get(p, '?') == '?' for p in pairs))
print('score (mean 4-gram log-prob):', round(s, 4), 'over', n4, 'windows')
print('words literal:', lit, 'of', len(words), f'({100*lit/len(words):.1f}%)')
print('decryption:'); print(text)

# --- control: same framing, random width-26 orders ----------------------------
rng = random.Random(753)
ctl = []
for _ in range(999):
    oo = order[:]; rng.shuffle(oo)
    r2 = invert(seq[:L], oo)
    ctl.append(score([r2[i] + r2[i + 1] for i in range(0, len(r2) - 1, 2)])[0])
print('control, 999 random orders at the same framing: best', round(max(ctl), 4), ' >= true:', sum(c >= s for c in ctl))
