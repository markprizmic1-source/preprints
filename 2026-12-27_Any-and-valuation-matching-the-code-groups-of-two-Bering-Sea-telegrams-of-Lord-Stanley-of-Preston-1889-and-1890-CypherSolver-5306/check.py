"""Recount every number in the paper. Run: python3 -I check.py  (standard library only)"""
import csv, collections, itertools, random, pathlib
here = pathlib.Path(__file__).parent
wires = {}
for line in open(here/'transcription.txt', encoding='utf-8'):
    if line[:2] in ('D ', 'E ', 'C '):
        wires[line[0]] = ''.join(line.split()[1:])
units = {k: [s[i:i+4] for i in range(0, len(s), 4)] for k, s in wires.items()}
for k in 'DEC':
    c = collections.Counter(units[k])
    print(k, 'figures', len(wires[k]), 'groups of four', len(units[k]),
          'repeated inside:', {g: [i+1 for i, x in enumerate(units[k]) if x == g] for g in c if c[g] > 1})
print('shared D/E:', sorted(set(units['D']) & set(units['E'])), ' shared D/C:', sorted(set(units['D']) & set(units['C'])))
print('1607 in D:', '1607' in units['D'], ' 2966 in D:', '2966' in units['D'])
rows = list(csv.DictReader(open(here/'groups.tsv', encoding='utf-8'), delimiter='\t'))
for w in 'DE':
    r = [x for x in rows if x['wire'] == w]
    assert [x['group'] for x in r] == units[w]
    print(w, dict(collections.Counter(x['basis'] for x in r)))
typed = ("Your telegram of 8th March Minister of Marine does not think that any interference just now would be of any value "
         "owners of vessel will not bond at present valuation and late Government refused request for re valuation").split()
draft = ("Referring to your telegram of March 8th Minister of Marine does not think that any application would be of value at the "
         "present juncture Owners will not bond at present appraisement and late Government declined request for re appraisement").split()
for n, t in (('typed', typed), ('draft', draft)):
    c = collections.Counter(w.lower() for w in t)
    print(n, 'words', len(t), 'said more than once:', {w: c[w] for w in c if c[w] > 1})
# Control: seven anchors stay put; the two repeated groups are dropped at random on the other 26 places.
anchors = [1, 4, 12, 15, 17, 20, 25]     # Your telegram, Minister, of, owner, vessel, bond, Government
free = [i for i in range(1, 34) if i not in anchors]
between = lambda a, b: [i for i in free if a < i < b]
slots = {'any': (between(4, 12), between(12, 15)),
         'valuation': (between(20, 25), between(25, 34)),
         'not': (between(4, 12), between(17, 20))}
def count(words):
    good = set()
    for a, b in itertools.permutations(words, 2):
        for p in itertools.product(*slots[a]):
            for q in itertools.product(*slots[b]):
                if not set(p) & set(q):
                    good.add((frozenset(p), frozenset(q)))
    return len(good)
total = sum(1 for p in itertools.combinations(free, 2) for q in itertools.combinations(free, 2) if not set(p) & set(q))
for words in (('any', 'valuation'), ('any', 'valuation', 'not')):
    g = count(words); print('chance fit, words', words, ':', g, 'of', total, f'= {100*g/total:.1f}%')
random.seed(1889); hits = 0; N = 200000
for _ in range(N):
    a = random.sample(free, 4); p, q = frozenset(a[:2]), frozenset(a[2:])
    ok = lambda w, s: any({x, y} == set(s) for x in slots[w][0] for y in slots[w][1])
    hits += any(ok(a1, p) and ok(b1, q) for a1, b1 in itertools.permutations(slots, 2))
print(f'same by simulation ({N} draws): {100*hits/N:.1f}%')
