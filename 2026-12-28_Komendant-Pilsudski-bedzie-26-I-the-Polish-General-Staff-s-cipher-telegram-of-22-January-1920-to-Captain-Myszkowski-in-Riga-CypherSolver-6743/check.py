"""Recounts every number in the paper.   python3 check.py /path/to/cyphersolver   (needs numpy; a few minutes)"""
import sys, os, csv, glob, json, random, collections
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(sys.argv[1], 'targets', 'kodst1920')
sys.path.insert(0, R)
import fit
G = [g for l in open(os.path.join(H, 'transcription_6743.txt'), encoding='utf-8') if l[0] != '#' for g in l.split()]
D = json.load(open(os.path.join(H, 'digit_order.json'))); body = G[1:]
assert G[0] == D['indicator'] and len(body) == 85 and all(len(g) == 4 for g in G)
print('groups after the indicator:', len(body))
# 1. the digit order, from the code's vocabulary alone
lp, c = fit.frame_logp(); tau, score, margin = fit.search(body, lp); assert tau == D['tau']
r = random.Random(1920)
ctl = [float(fit.totals([''.join(r.sample(g, 4)) for g in body], lp).max()) for _ in range(10)]
print(f'digit order {tau}: score {score:.1f}, margin {margin:.1f}, best of 10 shuffled controls {max(ctl):.1f} (difference {score-max(ctl):.1f})')
K = fit.sheet_keys(); print('same order in CypherSolver for:', [d for d in ('6742', '6744') if K[d]['tau'] == tau])
# 2. the published key applied
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(R, 'key.tsv'), encoding='utf-8') if l[0] != '#']
key = {x[0]: dict(zip(rows[0], x)) for x in rows[1:]}
fr = [''.join(tau[int(x)] for x in g) for g in body]
val = [(key.get(u, {}).get('value') or '', key.get(u, {}).get('grade') or '') for u in fr]
g = collections.Counter(b if a else 'no value' for a, b in val)
print('units by grade in the published key:', dict(g), f"| A or B: {g['A']+g['B']} of 85 = {(g['A']+g['B'])/85:.1%}")
print('key output:', ' '.join(a if a else '<'+u+'>' for (a, b), u in zip(val, fr)))
# 3. new values must be absent from the published key, or differ from a grade C value there
for l in csv.DictReader(open(os.path.join(H, 'new_values.tsv'), encoding='utf-8'), delimiter='\t'):
    for u in l['unit'].split(): k = key.get(u, {}); print('new', u, '=', l['value'], '| published:', (k.get('value') or 'none'), k.get('grade') or '-', '|', l['basis'])
# 4. the sign 7814 in the sister telegrams
n = 0
for f in sorted(glob.glob(os.path.join(R, 'texts', '*_decryption.txt')) + glob.glob(os.path.join(R + 'b', 'texts', '*_decryption.txt'))):
    t = [l.rstrip('\n').split('\t') for l in open(f, encoding='utf-8')]; t = [x for x in t if len(x) > 3 and x[0].isdigit()]
    for i, x in enumerate(t):
        if x[2] == '7814':
            n += 1; print('  7814 in', os.path.basename(f)[:4], ':', ' '.join(y[3] if 'no value' not in y[3] else '<'+y[2]+'>' for y in t[max(0, i-2):i]), '[7814]', ' '.join(y[3] if 'no value' not in y[3] else '<'+y[2]+'>' for y in t[i+1:i+3]))
print('occurrences of 7814 in the sister telegrams:', n)
# 5. words
W = collections.Counter(x['status'] for x in csv.DictReader(open(os.path.join(H, 'reading_6743.tsv'), encoding='utf-8'), delimiter='\t')); N = sum(W.values()); s = 0
for st, name in (('exact', 'published key alone'), ('supported', '+ sister telegrams or elimination'), ('notice', '+ the Riga notice'), ('conjecture', '+ conjecture')):
    s += W[st]; print(f'words, {name}: {W[st]} more, {s} of {N} = {s/N:.1%}')
