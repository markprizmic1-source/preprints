"""Recounts the figures of the paper on the Kozani telegram of 22 March 1922. Python 3, no packages."""
import csv, os, random, unicodedata as u
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rd = lambda f: list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'))
order = [l.split('\t')[1].strip() for l in open('row_order.tsv', encoding='utf-8') if l[0].isdigit()]
assert sorted(order) == [f'{i:02d}' for i in range(100)]
place = {r: i for i, r in enumerate(order)}
G = rd('groups.tsv'); K = rd('key_1922.tsv'); N = 100000
print('groups', len(G), '| different', len({g['group'] for g in G}))
for s in ('firm', 'probable', 'open'): print(' before the clear text:', s, sum(g['status_before'] == s for g in G))
ok = sum(g['agrees'] == 'yes' for g in G)
print(' agree with the clear text', ok, f'= {100*ok/len(G):.1f}%', '| wrong', [g['group'] for g in G if g['agrees'] == 'no'], '| open', [g['group'] for g in G if g['agrees'] == 'open'])
lab = {k['label_1922'] for k in K}
print('labels fixed', len(lab), '| pages', sum(k['page'] != 'forms' for k in K), '| tables of forms', sum(k['page'] == 'forms' for k in K))
print(' groups of the telegram without a label in the key:', [g['group'] for g in G if len(g['group']) > 3 and g['group'][:2] not in lab])
def best(obs, exp, near, rng):
    b = 0; hits = 0; s = obs[:]; true = sum(abs(a-c) <= near for a, c in zip(obs, exp))
    for _ in range(N):
        rng.shuffle(s); h = sum(abs(a-c) <= near for a, c in zip(s, exp)); b = max(b, h); hits += h >= true
    return true, b, hits
R = rd('rows_11879.tsv'); obs = [place[r['group_1922'][2:]] for r in R]; exp = [int(r['expected_place']) for r in R]
print('row test, telegram Ε19-84:', len(R), 'words | same place', sum(a == b for a, b in zip(obs, exp)), '| within one', best(obs, exp, 1, random.Random(1))[0])
t, b, h = best(obs, exp, 1, random.Random(1)); print(f' best of {N} shuffles within one: {b}; shuffles reaching {t}: {h}')
A = '2097 0804 5049 6785 08005 8168 1334 3372 9431 5819 3372 3448 5781 3379 2364 4915 2132 0801 68635 79368'.split()
C = rd('crib_11880.tsv'); pos = [int(c['position'])-1 for c in C]
assert all(A[p] == c['group_1922'] for p, c in zip(pos, C))
same = lambda s: sum(s[p][2:4] == c['group_1925'][2:] for p, c in zip(pos, C))
rng = random.Random(1); s = A[:]; m = 0
for _ in range(N): rng.shuffle(s); m = max(m, same(s))
print('row test, telegram Ε17-166:', len(A), 'groups |', len(C), 'crib words, same row', same(A), f'| best of {N} shuffles', m)
print('fifth digits:', {d: sorted({g['group']+' '+g['clear_text'] for g in G if len(g['group']) == 5 and g['group'][4] == d}) for d in '13589'})
