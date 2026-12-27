#!/usr/bin/env python3
"""Recount every number in Prizmic (2026), Kopp no. 686 / SALAMBO key 86.
Usage: python3 check.py /path/to/cyphersolver   (a clone of github.com/dbourdeau/cyphersolver; used only for the letter model)
Files read from this folder: transcription_eye.txt, transcription_corrected.txt, key.json, words.tsv."""
import sys, json, glob, re, math, random, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
def path(f): return os.path.join(HERE, f)
K = json.load(open(path('key.json'))); W = K['width']; WB = K['wire_block_for_each_plain_column_zero_based']

def groups(f): return [g for l in open(path(f)) if not l.startswith('#') for g in l.split()]
def grid(ct, wb):
    n = len(ct); h, full = divmod(n, W); ln = [h + (c < full) for c in range(W)]; col = {}; p = 0
    for c in sorted(range(W), key=lambda c: wb[c]): col[c] = ct[p:p + ln[c]]; p += ln[c]
    return ''.join(col[c][r] for r in range(h + 1) for c in range(W) if r < ln[c])

eye_g = groups('transcription_eye.txt'); cor_g = groups('transcription_corrected.txt')
eye = ''.join(eye_g); cor = ''.join(cor_g)
print('groups on the sheet:', len(eye_g), '| letters as read by eye:', len(eye.replace('?', '')), '| marked lost:', eye.count('?'))
assert len(eye) == len(cor) == K['cells'] == 283
ch = [(i, a, b) for i, (a, b) in enumerate(zip(eye, cor)) if a != b]
print('letters changed from the eye transcription:', len(ch), '(of which lost letters filled:', sum(a == '?' for _, a, _ in ch), ')',
      '| groups touched:', len({i // 5 for i, _, _ in ch}) if False else sum(1 for a, b in zip(eye_g, cor_g) if a != b))
pe = grid(eye, WB); pc = grid(cor, WB)

# words
rows = [l.rstrip('\n').split('\t') for l in open(path('words.tsv')) if not l.startswith('#')]
p = 0; tally = collections.Counter(); literal = 0
for w, status in rows:
    L = len(w); assert pc[p:p + L] == w, (w, pc[p:p + L]); 
    if status != 'sep':
        tally[status] += 1
        if status == 'read' and pe[p:p + L] == w: literal += 1
    p += L
assert p == 283
tot = sum(tally.values())
print('words:', tot, '| read:', tally['read'], '(%.1f%%)' % (100 * tally['read'] / tot), '| of these letter-perfect from the eye transcription:', literal,
      '| names as received:', tally['name'], '| unread:', tally['unread'],
      '| read + names: %d (%.1f%%)' % (tally['read'] + tally['name'], 100 * (tally['read'] + tally['name']) / tot))

# control 1: agreement of the eye transcription with the final plaintext, true order vs random orders
def agree(wb): return sum(a == b for a, b in zip(grid(eye, wb), pc))
rr = random.Random(11); v = []
for _ in range(1000):
    q = WB[:]; rr.shuffle(q); v.append(agree(q))
print('control 1: eye transcription agrees with the final plaintext in %d/283 cells under the key; 1000 random orders: mean %.1f, max %d'
      % (agree(WB), sum(v) / 1000, max(v)))

# control 2: letter-trigram score (model from CypherSolver's read 1920 SALAMBO/ROSSIA/Kopp/Chicherin/Karakhan decryptions, Russian and German)
if len(sys.argv) > 1:
    cs = sys.argv[1]; texts = []
    for pat in ['kopp1920*', 'salambo*', 'chicherin1920*', 'karakhan1920*', 'rossia1920']:
        for f in glob.glob(os.path.join(cs, 'targets', pat, '**', 'decryption.txt'), recursive=True):
            L = [l.strip().lower() for l in open(f, encoding='utf8', errors='ignore') if l.strip() and not l.startswith('#')]
            s = ''.join(re.sub(r'[ |\-]', '', l) for l in L if re.fullmatch(r'[a-z?_. |\-]+', l)); s = re.sub('[^a-z]', '?', s)
            if len(s) > 80: texts.append(s)
    c3 = collections.Counter(); c2 = collections.Counter(); c1 = collections.Counter()
    for t in texts:
        for i in range(len(t)):
            if t[i] != '?': c1[t[i]] += 1
            if i + 2 <= len(t) and '?' not in t[i:i+2]: c2[t[i:i+2]] += 1
            if i + 3 <= len(t) and '?' not in t[i:i+3]: c3[t[i:i+3]] += 1
    N = sum(c1.values())
    def lp(g): 
        p1 = (c1[g[2]] + .5) / (N + 13); p2 = (c2[g[1:]] + 5 * p1) / (c1[g[1]] + 5); p3 = (c3[g] + 5 * p2) / (c2[g[:2]] + 5)
        return math.log(p3 / p1)
    def sc(t): return sum(lp(t[i:i+3]) for i in range(len(t) - 2) if '?' not in t[i:i+3])
    print('letter model: %d texts, %d letters' % (len(texts), N))
    for name, txt in (('eye transcription', eye), ('corrected', cor)):
        s = sc(grid(txt, WB)); rr = random.Random(7); v = []
        for _ in range(1000):
            q = WB[:]; rr.shuffle(q); v.append(sc(grid(txt, q)))
        m = sum(v) / 1000; sd = (sum((x - m) ** 2 for x in v) / 1000) ** .5
        print('control 2 (%s): score %.1f; 1000 random orders mean %.1f sd %.1f max %.1f; z = %.1f; at or above: %d'
              % (name, s, m, sd, max(v), (s - m) / sd, sum(x >= s for x in v)))

# short columns: which 2 of the 19 columns are short? all 171 choices, scored with the letter model
if len(sys.argv) > 1:
    import itertools
    def grid_short(ct, wb, short):
        ln = [15 - (c in short) for c in range(W)]; col = {}; p = 0
        for c in sorted(range(W), key=lambda c: wb[c]): col[c] = ct[p:p + ln[c]]; p += ln[c]
        return ''.join(col[c][r] for r in range(15) for c in range(W) if r < ln[c])
    res = sorted(((sc(grid_short(cor, WB, sh)), sh) for sh in itertools.combinations(range(W), 2)), reverse=True)
    print('short columns: %d choices; best %s (score %.1f), next %.1f' % (len(res), res[0][1], res[0][0], res[1][0]))
    # no. 594: a separate, complete 118-letter encipherment under the same key (indicator 86118)
    g594 = groups('transcription_594_p22.txt'); t594 = ''.join(g594); d594 = grid(t594, WB)
    s = sc(d594); rr = random.Random(3); v = []
    for _ in range(1000):
        q = WB[:]; rr.shuffle(q); v.append(sc(grid(t594, q)))
    m = sum(v) / 1000; sd = (sum((x - m) ** 2 for x in v) / 1000) ** .5
    print('no. 594 (%d groups, %d letters) under key 86: score %.1f; 1000 random orders mean %.1f sd %.1f max %.1f; z = %.1f; at or above: %d'
          % (len(g594), len(t594), s, m, sd, max(v), (s - m) / sd, sum(x >= s for x in v)))
    ag = sum(a == b for a, b in zip(d594, pc)); rr = random.Random(5); v = []
    for _ in range(1000):
        q = WB[:]; rr.shuffle(q); v.append(sum(a == b for a, b in zip(grid(t594, q), pc)))
    print('no. 594 decrypted vs no. 686 text (first 118 cells): %d/118 agree; random orders for 594: mean %.1f, max %d' % (ag, sum(v) / 1000, max(v)))
    fixed = [i for i in range(118) if pe[i] != pc[i]]
    conf = [i for i in fixed if d594[i] == pc[i]]; eyeok = [i for i in fixed if d594[i] == pe[i]]
    print('corrected cells of no. 686 within the first 118: %d; no. 594 has the corrected letter in %d, the eye letter in %d, another letter in %d'
          % (len(fixed), len(conf), len(eyeok), len(fixed) - len(conf) - len(eyeok)))
    print('no. 594 plaintext:', ' '.join(d594[i:i+19] for i in range(0, 118, 19)))
# kinds of correction
kinds = collections.Counter(''.join(sorted((a, b))) for _, a, b in ch if a != '?')
print('look-alike changes:', sum(kinds.values()), dict(kinds.most_common()))
print('\nplaintext (corrected), rows of 19:'); print('\n'.join(pc[i:i+19] for i in range(0, 283, 19)))
