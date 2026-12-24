"""Recount for the Guinea code of 1917.
Group d1 d2 d3 d4 d5: row = d1 d2; label L = d3 d4 d5 (odd).
Page number n = (L - 109)/2 for L <= 499 and (L - 111)/2 for L >= 503 (no label 501).
Printed page = n for the words (n <= 214) and n + 2 for the list of places.
Run: python check.py   (in this folder)"""
import re, collections
def rule(g):
    L, r = int(g[2:]), int(g[:2])
    if L % 2 == 0 or L == 501 or not 111 <= L <= 583: return None
    n = (L - 109)//2 if L <= 499 else (L - 111)//2
    return (n if n <= 214 else n + 2), r
key = {}
for l in open('key.tsv', encoding='utf-8'):
    if l[0].isdigit():
        g, p, r, e = l.rstrip('\n').split('\t'); key[g] = (int(p), int(r), e)
bad = [g for g, (p, r, e) in key.items() if rule(g) != (p, r)]
print('key.tsv: %d groups; the rule gives another page or row for: %s' % (len(key), bad or 'none'))
CORRECTED = {('168974', '27471'): '27481'}   # correction telegram 168440
tot = collections.Counter(); direct = collections.Counter(); corr = collections.Counter(); rest = collections.Counter(); opn = collections.Counter()
seen = set(); out = []; cur = None; counted = True; rep = []
for l in open('transcriptions.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('#'): continue
    if l[:1] in '@%':
        cur = l[1:].split()[0]; counted = l[0] == '@'; out.append('\n' + l); continue
    line = []
    for t in l.split():
        m = re.fullmatch(r'<?(\d{4}[\d?])>?', t)
        if not m: line.append(t); continue
        g = m.group(1)
        if not counted:
            rep.append(g); line.append('{%s %d.%02d}' % (key[g][2], key[g][0], key[g][1]) if g in key else '[?%s]' % g); continue
        tot[cur] += 1
        g2 = CORRECTED.get((cur, g), g)
        if g2 in key:
            seen.add(g2)
            if g2 != g: corr[cur] += 1
            elif t.startswith('<'): rest[cur] += 1
            else: direct[cur] += 1
            line.append('{%s %d.%02d}' % (key[g2][2], key[g2][0], key[g2][1]) + ('*' if g2 != g else ''))
        else:
            opn[cur] += 1; line.append('[?%s]' % g)
    out.append(' '.join(line))
open('decode.txt', 'w', encoding='utf-8').write('# key.tsv applied to transcriptions.txt. {entry of the book page.row}; * = read with the figure of the correction telegram; [?group] = open.\n' + '\n'.join(out) + '\n')
for k in tot:
    print('%s: %d groups; %d read as they stand, %d through the correction telegram, %d completed from the book, %d open' % (k, tot[k], direct[k], corr[k], rest[k], opn[k]))
T = sum(tot.values()); R = sum(direct.values()) + sum(corr.values()) + sum(rest.values())
five = [k for k in tot if k != '168411']
T5 = sum(tot[k] for k in five); R5 = sum(direct[k] + corr[k] + rest[k] for k in five)
print('five telegrams: %d of %d groups read (%.0f%%)' % (R5, T5, 100*R5/T5))
print('with the correction telegram 168411: %d of %d (%.0f%%); read as they stand %d, through the correction telegram %d, completed from the book %d, open %d' % (R, T, 100*R/T, sum(direct.values()), sum(corr.values()), sum(rest.values()), sum(opn.values())))
print('different groups read: %d (all in key.tsv: %s)' % (len(seen), seen == set(key)))
print('repeats in the uncounted correction telegram 168440: %d groups, %d in key.tsv' % (len(rep), sum(g in key for g in rep)))
hi = sorted(g for g in key if int(g[2:]) >= 503)
print('groups with label 503 or more: %d (%d of them places)' % (len(hi), sum(key[g][0] > 216 for g in hi)))
n = y = 0
for l in open('minute.tsv', encoding='utf-8'):
    if not l[0].isdigit(): continue
    g, w, p, r, e, a = l.rstrip('\n').split('\t'); n += 1
    assert rule(g) == (int(p), int(r)), g
    y += a == 'yes'
print('minute 136284: %d glossed groups, %d agree with the rule and the book' % (n, y))
