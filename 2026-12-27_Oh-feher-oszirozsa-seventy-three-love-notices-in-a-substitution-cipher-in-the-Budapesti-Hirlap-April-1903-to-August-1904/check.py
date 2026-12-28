# Deciphers each printed notice with its key and counts the letters that agree with the reading.
# {...} marks words printed in plain. Accents, spaces, punctuation and figures are left out;
# letters in [ ] (supplied, or decoded headings) are not counted. Run: python3 check.py
import csv, difflib, re
F = str.maketrans('áéíóöőúüűí', 'aeiooouuui')
n = lambda s: re.sub('[^a-z]', '', s.lower().translate(F))
K2 = dict(a='n', b='r', c='l', d='p', e='u', f='z', g='s', h='t', i='á', j='m', k='v', l='c', m='j',
          n='a', o='é', p='d', r='b', s='g', t='h', u='e', v='k', x='ö', y='ü', z='f', á='i', é='o', ü='y')
K1 = {'l': 'l'}
for p in 'az bv cü du et fr gp hö io jn km áy és'.split():
    K1[p[0]] = p[1]; K1[p[1]] = p[0]
def dec(s, key):
    out, plain, coded = [], False, 0
    for ch in s:
        if ch == '{': plain = True; continue
        if ch == '}': plain = False; continue
        l = ch.lower()
        if not plain and l in key: out.append(key[l]); coded += l.isalpha()
        else: out.append(l)
    return ''.join(out), coded
ok = tot = codedall = 0
csv.field_size_limit(10**7)
for r in csv.DictReader(open('notices.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'):
    d, coded = dec(r['printed'], K1 if r['key'] == '1' else K2)
    c = n(d); p = n(re.sub(r'\[[^\]]*\]', '', r['reading']))
    m = sum(b.size for b in difflib.SequenceMatcher(None, c, p, autojunk=False).get_matching_blocks())
    ok += m; tot += len(c); codedall += coded
    print(r['no'], r['date'], 'key', r['key'], m, 'of', len(c), f'{100*m/len(c):.1f}%')
print('ALL', ok, 'of', tot, f'{100*ok/tot:.1f}%', '; letters in cipher:', codedall)
