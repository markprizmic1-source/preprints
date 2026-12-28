"""Recount every number in the paper on twelve Kod St I telegrams of January-October 1920 (CAW-WBH I.301.8.640 and 652).

    git clone https://github.com/dbourdeau/cyphersolver
    KODST=cyphersolver/targets/kodst1920 python3 check.py

Needs Python 3 and NumPy (for the CypherSolver fit.py); about 10 minutes. For each key segment it
  1. turns the groups into four-figure units (indicator dropped; five-figure groups joined and cut into fours),
  2. re-derives the digit order with the target's own fit.py (no plaintext) and compares it with the stated one,
  3. decodes with key.tsv (grade A/B) and values.tsv, prints the reading and counts units and words by tier,
  4. decodes with 2000 random digit orders and counts how often the key's grade A/B entries are hit as often as with the real order.
Totals are then given per telegram and for all twelve, with and without the one-place values (tier S).
"""
import csv, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KODST = os.environ.get('KODST', 'cyphersolver/targets/kodst1920')
sys.path.insert(0, KODST)
sys.dont_write_bytecode = True
import fit  # CypherSolver targets/kodst1920/fit.py

PUNCT = {'.', '·', '-', '–', ',', ':'}
READ = 'KPNS'


def rows(path):
    return list(csv.DictReader([l for l in open(path, encoding='utf-8') if not l.startswith('#')],
                               delimiter='\t', quoting=csv.QUOTE_NONE))


KEY = {r['unit']: (r['value'], r['grade']) for r in rows(os.path.join(KODST, 'key.tsv')) if r['unit']}
VAL = {r['unit']: (r['value'], r['tier']) for r in rows(os.path.join(HERE, 'values.tsv'))}


def tier(u):
    if u in VAL:
        return VAL[u][1], VAL[u][0]
    v, g = KEY.get(u, ('', ''))
    if v and g in ('A', 'B'):
        return 'K', v
    return 'U', ''


def telegrams():
    out, cur = [], None
    for l in open(os.path.join(HERE, 'telegrams.txt'), encoding='utf-8'):
        l = l.strip()
        if not l or l.startswith('#'):
            continue
        if l.startswith('['):
            f = [x.strip() for x in l.strip('[]').split('|')]
            cur = {'label': f[0], 'page': f[1], 'to': f[2], 'date': f[3], 'groups': [], 'segs': []}
            out.append(cur)
        elif l.startswith('seg '):
            _, lab, order, a, b = l.split()
            cur['segs'].append({'label': lab, 'order': order, 'a': int(a), 'b': None if b == '-' else int(b)})
        elif l.startswith('words '):
            lab, text = l[6:].split(':', 1)
            seg = next(s for s in cur['segs'] if s['label'] == lab)
            seg['words'] = [w.split('+') for w in text.split()]
        else:
            cur['groups'] += l.split()
    return out


def units(groups):
    s = ''.join(groups)
    return [s[i:i + 4] for i in range(0, len(s) - 3, 4)]


def apply(order, us):
    return [''.join(order[int(c)] for c in u) for u in us]


def ab_hits(fr):
    return sum(1 for u in fr if KEY.get(u, ('', ''))[0] and KEY[u][1] in ('A', 'B'))


def pc(a, b):
    return f'{100 * a / b:.1f}%'


lp, _ = fit.frame_logp()
ALL = {k: 0 for k in ['units', *'KPNSCU', 'words', 'wread', 'wreadS', 'wkey']}
per = []
print('Kod St I, twelve telegrams: recount at', KODST)
for t in telegrams():
    T = {k: 0 for k in ALL}
    for s in t['segs']:
        us = units(t['groups'][s['a']:s['b']])
        tau, score, margin = fit.search(us, lp)
        rnd = random.Random(1920)
        null = max(float(fit.totals([''.join(rnd.sample(u, 4)) for u in us], lp).max()) for _ in range(10))
        passes = len(us) >= 8 and margin >= 12 and score - null >= 15
        fr = apply(s['order'], us)
        real = ab_hits(fr)
        rr = random.Random(int(t['label'][:4]) + s['a'])
        ctl = []
        for _ in range(2000):
            p = list('0123456789'); rr.shuffle(p)
            ctl.append(ab_hits(apply(''.join(p), us)))
        ts = [tier(u) for u in fr]
        flat = [x for w in s['words'] for x in w]
        assert len(flat) == len(fr), (s['label'], len(flat), len(fr))
        bad = [i + 1 for i, (x, (k, v)) in enumerate(zip(flat, ts)) if (x == 'X') != (k in 'CU') and k != 'C']
        c = {k: sum(1 for x in ts if x[0] == k) for k in 'KPNSCU'}
        i, toks, nw, nr, nrs, nk = 0, [], 0, 0, 0, 0
        for w in s['words']:
            part = ts[i:i + len(w)]; i += len(w)
            toks.append('+'.join(v if k in READ else ('[' + v + ']' if k == 'C' else '<..>') for k, v in part))
            if all(k in READ and v in PUNCT for k, v in part):
                continue
            nw += 1; nr += all(k in READ for k, v in part); nrs += all(k in 'KPN' for k, v in part)
            nk += all(k == 'K' for k, v in part)
        read = c['K'] + c['P'] + c['N'] + c['S']
        print(f"\n== {s['label']} ({t['page']}, to {t['to']}, {t['date']}), units from group {s['a']} to {s['b'] or 'end'}")
        print(f"   fit.py: order {tau} {'= stated' if tau == s['order'] else '!= stated ' + s['order']}, margin {margin:.1f}, "
              f"{score - null:.1f} above best shuffle: {'passes' if passes else 'below'} the acceptance rule")
        print(f"   key A/B hits: real order {real}; 2000 random orders max {max(ctl)}, reaching real {sum(x >= real for x in ctl)}")
        print(f"   units {len(fr)}: key {c['K']}, others {c['P']}, new {c['N']}, one-place {c['S']}: read {read} ({pc(read, len(fr))}), "
              f"without one-place {read - c['S']} ({pc(read - c['S'], len(fr))}); conjecture {c['C']}, open {c['U']}"
              + (f"; word-line marks disagree at {bad}" if bad else ''))
        print(f"   words {nw}: read {nr} ({pc(nr, nw)}), without one-place {nrs}, from the key alone {nk}")
        print('   ' + ' '.join(toks))
        T['units'] += len(fr); T['words'] += nw; T['wread'] += nr; T['wreadS'] += nrs; T['wkey'] += nk
        for k in 'KPNSCU':
            T[k] += c[k]
    per.append((t['label'], T))
    for k in ALL:
        ALL[k] += T[k]
print('\nPer telegram: units, key, others, new, one-place, read (%), read without one-place (%), conj., open, words read (%)')
for lab, T in per + [('ALL', ALL)]:
    r = T['K'] + T['P'] + T['N'] + T['S']
    print(f"{lab:5} {T['units']:4} {T['K']:4} {T['P']:4} {T['N']:4} {T['S']:3}  {r:4} ({pc(r, T['units'])})  "
          f"{r - T['S']:4} ({pc(r - T['S'], T['units'])})  {T['C']:2} {T['U']:3}  "
          f"{T['wread']}/{T['words']} ({pc(T['wread'], T['words'])}), without one-place {T['wreadS']} ({pc(T['wreadS'], T['words'])}), key alone {T['wkey']}")
