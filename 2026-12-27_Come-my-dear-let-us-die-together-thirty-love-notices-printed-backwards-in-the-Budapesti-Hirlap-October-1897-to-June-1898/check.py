# Turns each printed line round and counts the letters that agree with the reading.
# Accents, spaces, punctuation and figures are left out; letters in [ ] (supplied) are not counted.
import csv, difflib, re
F = str.maketrans('áéíóöőúüű', 'aeiooouuu')
n = lambda s: re.sub('[^a-z]', '', s.lower().translate(F))
ok = tot = words = 0
for r in csv.DictReader(open('notices.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    c = n(r['printed'])[::-1]
    p = n(re.sub(r'\[[^\]]*\]', '', r['reading']))
    m = sum(b.size for b in difflib.SequenceMatcher(None, c, p, autojunk=False).get_matching_blocks())
    t = r['reading'].replace('[?]', '').replace('[', '').replace(']', '')
    ok += m; tot += len(c); words += len(re.findall(r'[^\W\d_]+', t))
    print(r['no'], r['date'], m, 'of', len(c), f'{100*m/len(c):.1f}%')
print('ALL', ok, 'of', tot, f'{100*ok/tot:.1f}%', 'words', words)
