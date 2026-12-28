# Deciphers each printed notice with the mirror key and counts the letters that agree with the reading.
# {...} marks words printed in plain. Accents, spaces, punctuation and figures are left out;
# letters in [ ] (supplied) are not counted. The writer spells badly and writes without accents,
# so the reading (in normal spelling) differs from the decipherment more than a printer's error would make it.
# Run: python3 check.py
import csv, difflib, re
F = str.maketrans('áéíóöőúüű', 'aeiooouuu')
n = lambda s: re.sub('[^a-z]', '', s.lower().translate(F))
K = {}
for p in 'bm dg ei hp kt lr nz ou sv öü'.split():
    K[p[0]] = p[1]; K[p[1]] = p[0]
def dec(s):
    out, plain, coded = [], False, 0
    for ch in s:
        if ch == '{': plain = True; continue
        if ch == '}': plain = False; continue
        l = ch.lower()
        if not plain and l.isalpha(): out.append(K.get(l, l)); coded += 1
        else: out.append(l)
    return ''.join(out), coded
ok = tot = codedall = 0
csv.field_size_limit(10**7)
for r in csv.DictReader(open('notices.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'):
    d, coded = dec(r['printed'])
    c = n(d); p = n(re.sub(r'\[[^\]]*\]', '', r['reading']))
    m = sum(b.size for b in difflib.SequenceMatcher(None, c, p, autojunk=False).get_matching_blocks())
    ok += m; tot += len(c); codedall += coded
    print(r['no'], r['date'], m, 'of', len(c), f'{100*m/len(c):.1f}%')
print('ALL', ok, 'of', tot, f'{100*ok/tot:.1f}%', '; letters in cipher:', codedall)
