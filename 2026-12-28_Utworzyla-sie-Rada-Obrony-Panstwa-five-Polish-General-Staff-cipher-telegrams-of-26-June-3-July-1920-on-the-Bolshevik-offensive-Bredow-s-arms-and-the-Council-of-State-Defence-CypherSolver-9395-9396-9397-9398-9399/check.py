"""check.py: recount the five Kod St I telegrams of this paper (CypherSolver 9395-9399).

Needs a clone of github.com/dbourdeau/cyphersolver (key by Craig Vander Galien,
targets/kodst1920/key.tsv and fit.py). Usage:
    python check.py /path/to/cyphersolver
Reads transcriptions.txt and values.tsv from this folder. Prints, for each part, the
digit order found by fit.search (pass rule: margin >= 12 and >= 15 above the best of
5 shuffled texts), then the share of code units read: by key grades A/B alone, with
other workers' values, and with this paper's values (A/B/S; C not counted). Last, a
control: the number of key A/B units under the real orders against 2000 random orders.
"""
import csv, sys, random, collections, os
R = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('CYPHERSOLVER', 'cyphersolver')
sys.path.insert(0, os.path.join(R, 'targets', 'kodst1920')); sys.dont_write_bytecode = True
import fit
HERE = os.path.dirname(os.path.abspath(__file__))

def tsv(p):
    return csv.DictReader([l for l in open(p, encoding='utf-8') if not l.startswith('#')],
                          delimiter='\t', quoting=csv.QUOTE_NONE)

K = {r['unit']: (r['value'], r['grade']) for r in tsv(os.path.join(R, 'targets/kodst1920/key.tsv')) if r['value']}
V = {r['unit']: r for r in tsv(os.path.join(HERE, 'values.tsv'))}

P = {}; k = None
for l in open(os.path.join(HERE, 'transcriptions.txt'), encoding='utf-8'):
    if l[0] == '#' or l.startswith('sw'): continue
    if l[0] == '@': k = l.split()[0][1:]; P[k] = []; continue
    P[k] += l.split()

HASIND = {'26274a', '27326a', '27344a', '27347a', '27375a'}   # parts that open with an indicator group
KW = {'27326a': 3, '27344a': 4, '27347a': 4, '27375a': 5}     # key word before a key change: left out
TEL = {'9395': ['26274a'], '9396': ['27326a', '27326b'], '9397': ['27344a', '27344b'],
       '9398': ['27347a', '27347b'], '9399': ['27375a', '27375b']}
EXPECT = {'26274a': '6054273918', '27326a': '5680491732', '27326b': '1359674280',
          '27344a': '9370185426', '27344b': '6487203159', '27347a': '0268439571',
          '27347b': '2069735148', '27375a': '0689413752', '27375b': '1374906582'}

lp, _ = fit.frame_logp()
TAU = {}
print('== fits (fit.search on the text groups)')
for k, g in P.items():
    gs = g[1:] if k in HASIND else g
    tau, sc, m = fit.search(gs, lp)
    r = random.Random(1920)
    null = max(float(fit.totals([''.join(r.sample(x, 4)) for x in gs], lp).max()) for _ in range(5))
    ok = len(gs) >= 8 and m >= 12 and sc - null >= 15
    print(f'{k}: {len(gs)} groups, order {tau}, score {sc:.1f}, margin {m:.1f}, best shuffled {null:.1f} -> {"PASS" if ok else "FAIL"}'
          + ('' if tau == EXPECT[k] else f'  (paper has {EXPECT[k]})'))
    TAU[k] = tau

def body(k, tau=None):
    t = tau or TAU[k]
    g = P[k][1:] if k in HASIND else P[k]
    u = [''.join(t[int(c)] for c in x) for x in g]
    return u[:len(u) - KW.get(k, 0)]

def tag(u):
    v = K.get(u)
    if v and v[1] in 'AB': return 'K'
    w = V.get(u)
    if w and w['source'] == 'OTHER': return 'O'
    if w and w['grade'] in ('A', 'B', 'S'): return 'M'
    return 'c' if (w or v) else 'u'

print('\n== shares of code units read (key A/B | + other workers | + this paper A/B/S; C and open not counted)')
T = collections.Counter()
for t, ks in TEL.items():
    c = collections.Counter(tag(u) for k in ks for u in body(k)); n = sum(c.values()); T += c
    print(f"{t}: {n} units  {100*c['K']/n:.1f}% | {100*(c['K']+c['O'])/n:.1f}% | {100*(c['K']+c['O']+c['M'])/n:.1f}%"
          f"  (conjectures {c['c']}, open {c['u']})")
n = sum(T.values())
print(f"all: {n} units  key {T['K']} ({100*T['K']/n:.1f}%), + others {T['O']} ({100*(T['K']+T['O'])/n:.1f}%),"
      f" + this paper {T['M']} ({100*(T['K']+T['O']+T['M'])/n:.1f}%), conjectures {T['c']}, open {T['u']}")
c1 = collections.Counter(tag(u) for u in body('27326a')); n1 = sum(c1.values())
print(f"9396 part 1 only (the part not published before): {n1} units, {100*(c1['K']+c1['O']+c1['M'])/n1:.1f}%")

print('\n== control: key A/B units under the real orders vs 2000 random orders per part')
real = sum(1 for k in P for u in body(k) if K.get(u, ('', 'x'))[1] in 'AB')
r = random.Random(7); best = 0; hit = 0
for _ in range(2000):
    s = 0
    for k in P:
        d = list('0123456789'); r.shuffle(d)
        s += sum(1 for u in body(k, ''.join(d)) if K.get(u, ('', 'x'))[1] in 'AB')
    best = max(best, s); hit += s >= real
print(f'real {real}; random best {best}; random >= real: {hit}/2000')
