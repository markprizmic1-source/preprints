#!/usr/bin/env python3
"""Recount for the working paper on DECODE R5532.
Reads transcription.txt, key.json and reading.txt in its own folder and prints every count the paper states.
Run: python3 check.py"""
import json, re, collections, os, sys
D = os.path.dirname(os.path.abspath(__file__))
def P(name): return os.path.join(D, name)

K = json.load(open(P('key.json'), encoding='utf-8'))          # unit -> value; "" = null; "?" = no value
SIGNWORDS = {'Bo', 'DELTA', 'CROSSO', 'R.sta'}                   # units printed in braces in the reading
T = collections.OrderedDict(); changes = []; recuts = None; notrev = {}
for l in open(P('transcription.txt'), encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('# CHANGE '):
        f = [x.strip() for x in l[9:].split('|')]; changes.append(f); continue
    if l.startswith('# RECUTS '):
        f = l.split('|')[0].split(); recuts = (int(f[2]), int(f[4]), int(f[6])); continue
    if l.startswith('# NOTREVIEWED '):
        f = l.split(); notrev[f[2]] = [int(x) for x in f[3:]]; continue
    if l.startswith('#') or not l.strip(): continue
    f = l.split(); T[(f[0], int(f[1][1:]))] = f[2:]
R = collections.OrderedDict()
for l in open(P('reading.txt'), encoding='utf-8'):
    m = re.match(r'(p\d) L(\d+) (.*)', l.rstrip('\n'))
    if m: R[(m.group(1), int(m.group(2)))] = m.group(3)
pages = ('p1', 'p2', 'p3')
ok = list(T) == list(R)

print('1. LINES')
n = {p: sum(1 for k in T if k[0] == p) for p in pages}
print(f"   lines: {sum(n.values())} (image 1: {n['p1']}; image 2: {n['p2']}; image 3: {n['p3']}); reading.txt has the same lines: {ok}")

print('2. CIPHER UNITS AND THE KEY')
cnt = collections.Counter(); clear = collections.Counter(); blots = 0; per = {p: [0, 0] for p in pages}
for (p, l), toks in T.items():
    for u in toks:
        if u.startswith('{'): clear[u[1:-1]] += 1; continue
        if u == '[]': blots += 1; continue
        cnt[u] += 1; per[p][1] += 1
        if K.get(u, '?') != '?': per[p][0] += 1
tot = sum(cnt.values()); val = sum(c for u, c in cnt.items() if K.get(u, '?') != '?')
nul = sum(c for u, c in cnt.items() if K.get(u) == '')
noval = {u: c for u, c in cnt.items() if K.get(u, '?') == '?'}
print(f"   cipher units: {tot}; with a key value: {val} ({100*val/tot:.1f}%); of these nulls {nul} ({100*nul/tot:.1f}% of all units), letters or word signs {val-nul}")
for p in pages: print(f"      {p}: {per[p][0]}/{per[p][1]} = {100*per[p][0]/per[p][1]:.1f}%")
print(f"   unit types: {len(cnt)}; with a value: {len(cnt)-len(noval)}; without: {len(noval)} types, {sum(noval.values())} units; blots or holes []: {blots}")
print(f"   key.json entries not found in the transcription: {sorted(u for u in K if u not in cnt)}")
byval = collections.defaultdict(list)
for u, c in cnt.most_common(): byval[K.get(u, '?')].append((u, c))
def show(v): return ' '.join(f"{u}({c})" for u, c in byval[v])
print('   key table (value: units with the number of times each stands in the transcription)')
print(f"      null: {show('')}")
letters = sorted(v for v in byval if len(v) == 1 and v.isalpha())
for v in letters: print(f"      {v}: {show(v)}  [{sum(c for _, c in byval[v])}]")
for v in sorted(v for v in byval if v not in letters and v not in ('', '?')): print(f"      {v}: {show(v)}")
print(f"      no value: {show('?')}")
four = byval[''][:4]
print(f"   the four common nulls: {' '.join(show('').split(' ')[0:4])} = {sum(c for _, c in four)} units; other null units: {nul-sum(c for _, c in four)} in {len(byval[''])-4} types")
rank = [u for u, _ in cnt.most_common()]
print(f"   commonest units: {', '.join(f'{u}({c})' for u, c in cnt.most_common(3))}; the commonest null, {rank[rank.index(byval[''][0][0])]}, is number {rank.index(byval[''][0][0])+1} among all units")
allh = sum(len(byval[v]) for v in letters); h10 = sum(1 for v in letters for _, c in byval[v] if c >= 10); l10 = sum(1 for v in letters if any(c >= 10 for _, c in byval[v]))
print(f"   single letters with a value: {len(letters)} ({''.join(letters)}); unit types for them: {allh} ({allh/len(letters):.1f} a letter); types that stand ten times or more: {h10} for {l10} letters ({h10/l10:.1f} a letter)")
print(f"   values that rest on fewer than ten units: {sum(1 for u, c in cnt.items() if K.get(u, '?') != '?' and c < 10)} unit types, {sum(c for u, c in cnt.items() if K.get(u, '?') != '?' and c < 10)} units")

print('3. WORDS IN CLEAR')
NULLW = ['sicut', 'quid', 'nihil']
CODE = [w for w, _ in clear.most_common() if re.fullmatch(r'[a-z]+', w) and w not in NULLW and w != 'et']
print(f"   clear tokens: {sum(clear.values())}")
print(f"   null words: {', '.join(f'{w} {clear[w]}' for w in NULLW)} (total {sum(clear[w] for w in NULLW)})")
print(f"   code words: {len(CODE)}: {', '.join(f'{w} {clear[w]}' for w in CODE)} (total {sum(clear[w] for w in CODE)})")
rest = [w for w in clear if w not in NULLW and w not in CODE]
print(f"   other clear: {', '.join(f'{w} {clear[w]}' for w in rest)}")

print('4. THE READING')
Rd = collections.Counter(); N = collections.Counter(); bad = collections.Counter()
doubt_w = stretches = stretch_l = supplied = 0
for (p, l), s in R.items():
    s = re.sub(r'\{[^}]*\}', ' ', s)
    for w in s.split():
        doubt = '(?)' in w; w2 = w.replace('(?)', '')
        un = [int(x) for x in re.findall(r'\[\.\.(\d+)\]', w2)]
        stretches += len(un); stretch_l += sum(un)
        w3 = re.sub(r'\[\.\.\d+\]', '', w2)
        supplied += sum(len(re.findall(r'[A-Za-z]', x)) for x in re.findall(r'\[([^\]]*)\]', w3))
        w3 = re.sub(r'\[[^\]]*\]', '', w3)
        let = len(re.findall(r'[A-Za-z]', w3))
        if doubt:
            doubt_w += 1; N[p] += let + sum(un); bad[(p, l)] += let + sum(un)
        else:
            Rd[p] += let; N[p] += sum(un); bad[(p, l)] += sum(un)
r = sum(Rd.values()); u = sum(N.values())
print(f"   plaintext letters: {r+u}; in words accepted as read: {r} ({100*r/(r+u):.1f}%); not read: {u}")
for p in pages: print(f"      {p}: {Rd[p]}/{Rd[p]+N[p]} = {100*Rd[p]/(Rd[p]+N[p]):.1f}%; not read {N[p]}")
print(f"   not read = {stretches} stretches [..n] with {stretch_l} letters, and {doubt_w} doubtful words (?) with {u-stretch_l} letters")
print(f"   letters short of 90%: {-(-9*(r+u)//10) - r}")
print(f"   letters supplied by the editor in [ ] (not counted): {supplied}")
print(f"   lines with ten or more unread letters: {sum(1 for c in bad.values() if c >= 10)}: " + ', '.join(f"{p} L{l:02d} ({c})" for (p, l), c in bad.most_common() if c >= 10))
print(f"   lines with no unread letter: {sum(1 for k in R if bad[k] == 0)} of {len(R)}")

print('5. DOES THE READING SPELL WHAT THE KEY GIVES?')
def dec(toks):
    o = []
    for t in toks:
        if t.startswith('{') or t in SIGNWORDS: continue
        if t == '[]': o.append('*'); continue
        v = K.get(t, '?')
        if v == '': continue
        if v == '?': o.append('*'); continue
        o += list(v.replace('.', '').lower())
    return o
def flat(s):
    s = re.sub(r'\{[^}]*\}', ' ', s).replace('(?)', '')
    s = re.sub(r'\[\.\.(\d+)\]', lambda m: '*' * int(m.group(1)), s)
    s = re.sub(r'\[[^\]]*\]', '', s)
    return list(re.sub(r'[^a-z0-9*]', '', s.lower()).replace('v', 'u'))
def dist(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + (0 if x == y or x == '*' or y == '*' else 1)))
        prev = cur
    return prev[-1]
exact = 0; dsum = 0; off = []
for k in T:
    d = dist(dec(T[k]), flat(R[k]))
    if d == 0: exact += 1
    else: dsum += d; off.append(f"{k[0]} L{k[1]:02d} ({d})")
print(f"   lines on which the reading is letter for letter what the key gives (u = v; unread stretches and valueless signs match anything): {exact} of {len(T)}")
print(f"   on the other {len(off)} lines the reading departs from the key's letters by {dsum} letters in all: " + ', '.join(off))

print('6. RECORD OF THE SECOND PASS (as recorded in transcription.txt; not recomputable)')
ci = sum(1 for c in changes if c[3] == 'image'); cs = sum(1 for c in changes if c[3] == 'sense')
print(f"   label changes after the first pass: {len(changes)+recuts[0]} = {len(changes)} edits ({ci} seen on the image, {cs} from the sense only) + {recuts[0]} re-cuts ({recuts[1]} seen on the image, {recuts[2]} from the sense only)")
print(f"   seen on the image: {ci+recuts[1]}; from the sense only: {cs+recuts[2]}")
nr = sum(len(v) for v in notrev.values())
print(f"   lines not looked at again on the image: {nr} of {len(T)} (" + '; '.join(f"{p}: {len(notrev[p])}" for p in pages) + f"); looked at again in full or at their doubtful places: {len(T)-nr}")
sys.exit(0 if ok else 1)
