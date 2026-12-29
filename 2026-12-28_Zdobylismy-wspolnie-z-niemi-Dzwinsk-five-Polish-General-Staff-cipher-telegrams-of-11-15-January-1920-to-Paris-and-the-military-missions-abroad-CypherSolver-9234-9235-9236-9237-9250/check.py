"""usage: python3 -I check.py CYPHERSOLVER_CLONE [fit]   (transcriptions.txt and values.tsv beside it; 'fit' takes about 3 minutes)
Recounts every share in the paper: decodes each telegram with targets/kodst1920/key.tsv (grade A/B), then adds the
values of values.tsv by tier; key grade C values count as read only if listed as K (fit everywhere) and are rejected if
listed as R. With 'fit' it re-derives each digit order from the code's unit frequencies (CypherSolver fit.py) with the
target's pass rule, and runs a control of 2,000 random digit orders."""
import csv, sys, os, random
H = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[1]
def tsv(p): return csv.DictReader([l for l in open(p, encoding='utf-8') if not l.startswith('#')], delimiter='\t', quoting=csv.QUOTE_NONE)
K = {r['unit']: r for r in tsv(R + '/targets/kodst1920/key.tsv') if r['unit']}
V = {r['unit']: r for r in tsv(H + '/values.tsv')}
TAU = {'9250': '7906348512', '9234': '7163082954', '9235': '5467130829', '9236': '7549280613', '9237': '1650938724'}
T = {}; k = None
for l in open(H + '/transcriptions.txt', encoding='utf-8'):
    if l[0] == '#': continue
    if l[0] == '@': k = l[1:5]; T[k] = []
    else: T[k] += l.split()
cols = ['ab', 'kc', 'p', 'x', 's', 'u']
tot = dict.fromkeys(cols, 0)
print('no. units | key A/B | key C fitting (K) | new P | agp1p7 X | forced S | unread | read % | % without S | key A/B alone %')
for k, tau in TAU.items():
    n = dict.fromkeys(cols, 0); out = []
    for x in T[k][1:]:
        u = ''.join(tau[int(d)] for d in x); r = K.get(u, {}); val = r.get('value') or ''; v = V.get(u)
        if val and r['grade'] in 'AB' and not v: c, w = 'ab', val   # values.tsv goes first (version 2)
        elif v and v['tier'] in 'PXSK': c, w = {'P': 'p', 'X': 'x', 'S': 's', 'K': 'kc'}[v['tier']], '{' + v['value'].split(' ')[0] + '}'
        elif v and v['tier'] == 'C': c, w = 'u', '[' + v['value'].split(' ')[0] + '?]'
        else: c, w = 'u', '<' + u + '>'
        n[c] += 1; out.append(w)
    N = sum(n.values()); rd = N - n['u']
    for c in cols: tot[c] += n[c]
    print(k, N, n['ab'], n['kc'], n['p'], n['x'], n['s'], n['u'], '%.1f' % (100 * rd / N), '%.1f' % (100 * (rd - n['s']) / N), '%.1f' % (100 * n['ab'] / N))
    print('   ', ' '.join(out))
N = sum(tot.values()); rd = N - tot['u']
print('all', N, *[tot[c] for c in cols], '%.1f' % (100 * rd / N), '%.1f' % (100 * (rd - tot['s']) / N), '%.1f' % (100 * tot['ab'] / N))
if len(sys.argv) > 2:
    sys.path.insert(0, R + '/targets/kodst1920'); sys.dont_write_bytecode = True
    import fit; lp, _ = fit.frame_logp()
    for k, t in TAU.items():
        g = T[k][1:]; tau, sc, m = fit.search(g, lp); r = random.Random(1920)
        z = max(float(fit.totals([''.join(r.sample(x, 4)) for x in g], lp).max()) for _ in range(10))
        print(k, 'groups', len(g), 'tau', tau, 'same' if tau == t else 'DIFFERENT', 'margin %.1f above null %.1f' % (m, sc - z),
              'PASS' if len(g) >= 8 and m >= 12 and sc - z >= 15 else 'FAIL', flush=True)
print('control: 2000 random digit orders, hits on key grade A/B units')
AB = {u for u, x in K.items() if x['value'] and x['grade'] in 'AB'}; r = random.Random(1920)
for k, t in TAU.items():
    g = T[k][1:]; f = lambda p: sum(''.join(p[int(d)] for d in x) in AB for x in g); h = []
    for _ in range(2000): p = list('0123456789'); r.shuffle(p); h.append(f(p))
    print(k, 'groups', len(g), 'real', f(t), 'random max', max(h), 'mean %.1f' % (sum(h) / 2000), '>= real:', sum(x >= f(t) for x in h))
