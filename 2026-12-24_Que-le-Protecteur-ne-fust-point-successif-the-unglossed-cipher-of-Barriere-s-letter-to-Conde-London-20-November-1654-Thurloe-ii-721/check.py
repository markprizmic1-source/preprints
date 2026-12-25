"""Recount every number in the paper from transcription.txt, status.tsv, glossed_lines.txt and corrections.tsv.
Usage: python3 check.py   (run in this folder)"""
import re, collections
def table(path, ncol):
    out = {}
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        p = l.rstrip('\n').split('\t')
        out[p[0]] = p[1:ncol]
    return out
g = {}
for l in open('transcription.txt', encoding='utf8'):
    if l.startswith('#') or not l.strip():
        continue
    lab, body = l.rstrip('\n').split('\t')
    g[lab] = re.sub(r'<[^>]*>', ' ', body).split()
s = {k: v[0].split() for k, v in table('status.tsv', 2).items()}
assert g.keys() == s.keys(), 'line labels differ'
for lab in g:
    assert len(g[lab]) == len(s[lab]), f'{lab}: {len(g[lab])} groups, {len(s[lab])} statuses'
glossed = set(' '.join(l for l in open('glossed_lines.txt') if not l.startswith('#')).split())
assert glossed <= g.keys()
def count(labs):
    c = collections.Counter()
    for lab in labs:
        c.update(s[lab])
    n = sum(c.values())
    return n, c
for title, labs in (('whole letter', list(g)), ('lines with no gloss (' + ' '.join(l for l in g if l not in glossed) + ')', [l for l in g if l not in glossed]), ('lines with a gloss', [l for l in g if l in glossed])):
    n, c = count(labs)
    print(f'{title}: {n} groups; read {c["R"]} ({100*c["R"]/n:.1f}%), probable {c["P"]} ({100*c["P"]/n:.1f}%), unread {c["U"]} ({100*c["U"]/n:.1f}%)')
corr = [l for l in open('corrections.tsv', encoding='utf8') if not l.startswith('#') and l.strip()]
print(f'cipher lines: {len(g)}; mark corrections listed: {len(corr)}')
keyrows = [l for l in open('key.tsv', encoding='utf8') if not l.startswith('#') and l.strip()]
print(f'key rows: {len(keyrows)}')
