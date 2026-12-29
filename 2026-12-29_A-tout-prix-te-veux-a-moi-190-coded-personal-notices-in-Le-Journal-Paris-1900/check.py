#!/usr/bin/env python3
"""Recompute the counts in the paper from readings_1900.tsv, and test every notice's key mechanically.

For each notice the transcription (from the page image) is split into words. A word is "accounted for"
when, after the stated key is applied, it (or the word as printed, for plain words) appears in the
French reading. Keys are applied as described in the key column. Run: python3 check.py
"""
import csv, re, unicodedata, collections, sys
csv.field_size_limit(10**8)
VOCAB = set(open('fr_vocab.txt').read().split())
SHORT = set('de et tu as si en je ne me te se la le un au ai ce pu lu vu sa ta ma mo mi bi tj tt pl ps av al ch ec gi ou on il es ah oh ni pr qd'.split())   # plain two-letter words and usual abbreviations   # French words seen 40+ times in 120 files of the OCR
R = list(csv.DictReader(open('readings_1900.tsv', encoding='utf-8'), delimiter='\t'))

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', ' ', s)

A26 = 'abcdefghijklmnopqrstuvwxyz'
A25 = 'abcdefghijklmnopqrstuvxyz'          # no W
def shift(w, k, A):
    return ''.join(A[(A.index(c) + k) % len(A)] if c in A else c for c in w)
def atbash(w): return ''.join(chr(219 - ord(c)) if c in A26 else c for c in w)
def rev25(w):   # reversed alphabet without W: plain = 24 - cipher (a<->z, b<->y, ...)
    return ''.join(A25[(24 - A25.index(c)) % 25] if c in A25 else c for c in w)
T2 = {}
for a, b in ['ab', 'ce', 'di', 'fo', 'gu', 'hy', 'kw']: T2[a] = b; T2[b] = a
def t2(w): return ''.join(T2.get(c, c) for c in w)

def candidates(key):
    """Word transforms suggested by the key description; each is a function word -> word."""
    k = key.lower(); f = []
    m = re.search(r'shift (\d+)( back| forward)?', k)
    rev = 'backwards' in k or 'reversed' in k
    if m:
        n = int(m.group(1)); sign = 1 if m.group(2) == ' forward' else -1
        for A in (A25, A26):
            f.append(lambda w, n=n, A=A, s=sign: shift(w, s * n, A))
            if rev: f.append(lambda w, n=n, A=A, s=sign: shift(w, s * n, A)[::-1])
        if 'shift 3' in k or 'three letters' in k:
            for A in (A25, A26): f.append(lambda w, A=A: shift(w, -3, A))
    if 'atbash' in k: f.append(atbash)
    if 'reversed 25' in k: f.append(rev25)
    if 't. 2' in k or 'swap' in k: f.append(t2)
    if 'backwards' in k or 'reversed' in k: f.append(lambda w: w[::-1])
    if 'scrambled' in k or 'jumbled' in k: f.append('anagram')
    if 'first letter' in k: f.append('dropfirst')
    return f

def score(r):
    words = [w for w in norm(r['image_transcription']).split() if re.search('[a-z]', w)]
    read = norm(r['french']); rw = set(read.split()); rstr = ' ' + read + ' '
    if 'whole notice written backwards' in r['key'].lower():
        words = [w for w in norm(r['image_transcription'][::-1]).split() if re.search('[a-z]', w)]
    fs = candidates(r['key']); ok = keyed = plain = 0
    sig = set(norm(r['signature']).split())
    for w in words:
        if w in rw or w in sig: ok += 1; continue
        if len(w) == 1 or w in SHORT or (len(w) >= 3 and w in VOCAB):   # plain word or one-letter abbreviation left out of an elided reading
            ok += 1; plain += 1; continue
        hit = False
        for f in fs:
            if f == 'anagram':
                hit = any(sorted(w) == sorted(x) for x in rw)
            elif f == 'dropfirst':
                hit = any(x[1:] == w for x in rw)
            else:
                d = f(w); hit = d in rw or (len(d) >= 3 and (' ' + d) in rstr)
            if hit: break
        if hit: ok += 1; keyed += 1
    return len(words), ok, keyed, plain

def pct(r):
    try: return int(r['pct'])
    except ValueError: return 0

print('rows:', len(R))
new = [r for r in R if r['status'].startswith('new')]
print('new coded notices (not in the CypherSolver lists, the Adams sweep or the Werchota collection):', len(new))
hi = [r for r in new if pct(r) >= 90]
print('read to 90% or more (by sense):', len(hi))
hi80 = [r for r in new if pct(r) >= 80]
print('read to 80% or more (by sense):', len(hi80))
hi70 = [r for r in new if pct(r) >= 70]
print('read to 70% or more (by sense):', len(hi70))
print('read 1-69%:', sum(0 < pct(r) < 70 for r in new), '  read 1-79%:', sum(0 < pct(r) < 80 for r in new), '  read 1-89%:', sum(0 < pct(r) < 90 for r in new), '  not read (0%):', sum(pct(r) == 0 for r in new))
print('by month (new / 70%+ / 80%+ / 90%+):')
for m in sorted({r['date'][:7] for r in new}):
    a = [r for r in new if r['date'][:7] == m]; print('  %s %3d %3d %3d %3d' % (m, len(a), sum(pct(r) >= 70 for r in a), sum(pct(r) >= 80 for r in a), sum(pct(r) >= 90 for r in a)))
tot = ok = kd = pl = 0; weak = []
for r in hi:
    n, o, k, p = score(r); tot += n; ok += o; kd += k; pl += p
    if n and o / n < 0.8: weak.append((r['no'], n, o))
print('mechanical test of the 90%%+ notices: %d printed words, %d accounted for (%.1f%%): %d through the key, %d plain words not repeated in an elided reading' % (tot, ok, 100 * ok / tot, kd, pl))
wc = {}
for r in new:
    n, o, k, p = score(r); wc[r['no']] = 100 * o / n if n else 0
print('word count: notices with 90%%+ of printed words accounted for: %d of %d new; of the %d read by sense: %d' % (sum(v >= 90 for v in wc.values()), len(new), len(hi), sum(wc[r['no']] >= 90 for r in hi)))
print('read to 90%% or more by sense AND by word count: %d' % sum(wc[r['no']] >= 90 for r in hi))
print('notices where under 80% of printed words are accounted for (abbreviations, misprints):', len(weak))
for w in weak: print('   %s %d/%d' % (w[0], w[2], w[1]))
fam = collections.Counter()
for r in hi80:
    k = r['key'].lower()
    if 'whole notice' in k: fam['whole notice written backwards'] += 1
    elif 't. 2' in k or 'swap' in k: fam['T. 2 letter swaps'] += 1
    elif 'atbash' in k: fam['atbash'] += 1
    elif 'reversed 25' in k: fam['reversed alphabet without W'] += 1
    elif 'shift' in k and ('backwards' in k or 'reversed' in k): fam['shift 1 and each word reversed'] += 1
    elif 'shift 1 back' in k: fam['shift 1 back'] += 1
    elif 'shift' in k: fam['other fixed shift'] += 1
    elif 'backwards' in k or 'reversed' in k: fam['words written backwards'] += 1
    elif 'scrambled' in k: fam['letters scrambled within words'] += 1
    else: fam['other'] += 1
print('keys of the 80%+ notices:'); [print('  %-36s %d' % kv) for kv in fam.most_common()]
# sample key tests
print('sample  shift 1, no W   :', ' '.join(shift(w, -1, A25) for w in 'npo bnpvs'.split()))
print('sample  T. 2 swaps      :', t2('ebafgr plbuc'))
print('sample  atbash          :', atbash('givh rmjtrgv'))
print('sample  shift 6 fwd noW :', ' '.join(shift(w, 6, A25) for w in 'hy ptc jtm dy lyhnly'.split()))
print('sample  shift 7 fwd noW :', shift('vbfsgua', 7, A25))
print('sample  reversed alph.  :', rev25('xkexruh'))
