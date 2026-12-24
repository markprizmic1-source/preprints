"""Recount for the Guinea telegrams of 1934-35.
Plain form ("impressa"): group = row (two figures) + printed page.
Keyed form: the group is written backwards; reversed it is P + row (row = last two figures);
page = P - 11 + 99k for k = -1, 0 or 1 (the page that makes sense is the one in key.tsv).
Run: python check.py   (in this folder)"""
import re, collections
def plain(g): return [(int(g[2:]), int(g[:2]))]
def keyed(g):
    r = g[::-1]; P, row = int(r[:-2]), int(r[-2:])
    return [(P - 11 + 99*k, row) for k in (-1, 0, 1) if 1 <= P - 11 + 99*k <= 238]
key = {}
for l in open('key.tsv', encoding='utf-8'):
    if l[0] in 'KP':
        f, g, p, r, e = l.rstrip('\n').split('\t'); key[(f, g)] = (int(p), int(r), e)
bad = [k for k, (p, r, e) in key.items() if (p, r) not in (keyed(k[1]) if k[0] == 'K' else plain(k[1]))]
print('key.tsv: %d groups (%d keyed, %d plain); not allowed by the rule: %s' % (len(key), sum(k[0] == 'K' for k in key), sum(k[0] == 'P' for k in key), bad or 'none'))
ks = [(k, keyed(k[1])) for k in key if k[0] == 'K']
print('keyed groups by step: k=0 (P-11) %d, k=-1 (P-110) %d, k=+1 (P+88) %d' % tuple(sum(key[k][0] == int(k[1][::-1][:-2]) - 11 + 99*s for k, c in ks) for s in (0, -1, 1)))
print('keyed groups where the rule leaves more than one page inside the book: %d of %d' % (sum(len(c) > 1 for k, c in ks), len(ks)))
tot = collections.Counter(); ok = collections.Counter(); out = []; cur = None; form = None; un = collections.Counter()
for l in open('transcriptions.txt', encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('#'): continue
    if l[:1] in '@%':
        cur = l[1:].split()[0]; form = None if l[0] == '%' else ('P' if 'plain form' in l else 'K'); out.append('\n' + l); first = True; continue
    line = []; toks = l.split()
    for i, t in enumerate(toks):
        isg = re.fullmatch(r'[\d?]{4,5}', t) and not (cur in ('1935a', '1935b', '1933', '1923') and i == 0) and not (t == '1915')
        if not isg: line.append(t); continue
        if form is None: un[cur] += 1; line.append(t); continue
        tot[cur] += 1
        if (form, t) in key:
            p, r, e = key[(form, t)]; ok[cur] += 1; line.append('{%s %d.%02d}' % (e, p, r))
        else: line.append('[?%s]' % t)
    out.append(' '.join(line))
open('decode.txt', 'w', encoding='utf-8').write('# key.tsv applied to transcriptions.txt. {entry of the book page.row}; [?group] = open.\n' + '\n'.join(out) + '\n')
for k in tot: print('%s: %d of %d groups read' % (k, ok[k], tot[k]))
print('three texts: %d of %d groups read (%.0f%%)' % (sum(ok.values()), sum(tot.values()), 100*sum(ok.values())/sum(tot.values())))
for k in un: print('%s: %d groups, not read' % (k, un[k]))
