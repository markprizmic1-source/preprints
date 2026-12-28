"""Recount every number in the paper on three Kod St I telegrams of December 1920 to Col. Matuszewski in Riga (CAW-WBH I.301.8.640, part 2, PDF 52, 55, 58).

    git clone https://github.com/dbourdeau/cyphersolver
    KODST=cyphersolver/targets/kodst1920 python3 check.py

Needs Python 3 and NumPy (for the CypherSolver fit.py); about 3 minutes. For each telegram it
  1. turns the five-digit groups into four-figure units (indicator dropped),
  2. re-derives the digit order with the target's own fit.py (no plaintext) and compares it with the stated one,
  3. decodes with key.tsv (grade A/B) and values.tsv, prints the reading and counts units and words by tier,
  4. decodes with 2000 random digit orders and counts how often the key's grade A/B entries are hit as often as with the real order.
"""
import csv, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KODST = os.environ.get('KODST', 'cyphersolver/targets/kodst1920')
sys.path.insert(0, KODST)
sys.dont_write_bytecode = True
import fit  # CypherSolver targets/kodst1920/fit.py

PUNCT = {'.', '·', '-', ',', ':', '"', '/', '–'}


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
            cur = {'label': f[0], 'page': f[1], 'order': f[2], 'to': f[3], 'date': f[4], 'groups': [], 'words': []}
            out.append(cur)
        elif l.startswith('words:'):
            cur['words'] = [int(x) for x in l.split()[1:]]
        else:
            cur['groups'] += l.split()
    return out


def units(groups):
    s = ''.join(groups[1:])
    return [s[i:i + 4] for i in range(0, len(s) - 3, 4)]


def apply(order, us):
    return [''.join(order[int(c)] if c != '?' else '?' for c in u) for u in us]


def ab_hits(fr):
    return sum(1 for u in fr if KEY.get(u, ('', ''))[0] and KEY[u][1] in ('A', 'B'))


lp, _ = fit.frame_logp()
tot = {'units': 0, 'K': 0, 'P': 0, 'N': 0, 'C': 0, 'U': 0, 'words': 0, 'wread': 0, 'wkey': 0}
print('Kod St I, three Riga telegrams of Dec 1920: recount at', KODST)
for t in telegrams():
    us = units(t['groups'])
    ok = [u for u in us if '?' not in u]  # units with a lost digit: counted, never read, left out of the fit
    tau, score, margin = fit.search(ok, lp)
    rnd = random.Random(1920)
    null = max(float(fit.totals([''.join(rnd.sample(u, 4)) for u in ok], lp).max()) for _ in range(10))
    passes = len(ok) >= 8 and margin >= 12 and score - null >= 15
    fr = apply(t['order'], us)
    real = ab_hits(fr)
    rr = random.Random(int(t['label'][:4]))
    ctl = []
    for _ in range(2000):
        p = list('0123456789'); rr.shuffle(p)
        ctl.append(ab_hits(apply(''.join(p), us)))
    ts = [tier(u) for u in fr]
    c = {k: sum(1 for x in ts if x[0] == k) for k in 'KPNCU'}
    assert sum(t['words']) == len(fr), (t['label'], sum(t['words']), len(fr))
    i, toks, nw, nr, nk = 0, [], 0, 0, 0
    for n in t['words']:
        part = ts[i:i + n]; i += n
        toks.append('+'.join(v if k in 'KPN' else '<..>' for k, v in part))
        if all(v in PUNCT for k, v in part if k in 'KPN') and all(k in 'KPN' for k, v in part):
            continue
        nw += 1; nr += all(k in 'KPN' for k, v in part); nk += all(k == 'K' for k, v in part)
    read = c['K'] + c['P'] + c['N']
    print(f"\n== {t['label']} ({t['page']}, to {t['to']}, {t['date']})")
    print(f"   fit.py: order {tau} {'= stated' if tau == t['order'] else '!= stated ' + t['order']}, margin {margin:.1f}, "
          f"{score - null:.1f} above best shuffle: {'passes' if passes else 'below'} the acceptance rule")
    print(f"   key A/B hits: real order {real}; 2000 random orders max {max(ctl)}, reaching real {sum(x >= real for x in ctl)}")
    print(f"   units {len(fr)}: key {c['K']} ({100*c['K']/len(fr):.1f}%), +others {c['K']+c['P']} ({100*(c['K']+c['P'])/len(fr):.1f}%), "
          f"+new = read {read} ({100*read/len(fr):.1f}%); conjecture {c['C']}, open {c['U']}")
    print(f"   words {nw}: read {nr} ({100*nr/nw:.1f}%), from the key alone {nk}")
    print('   ' + ' '.join(toks))
    tot['units'] += len(fr); tot['words'] += nw; tot['wread'] += nr; tot['wkey'] += nk
    for k in 'KPNCU':
        tot[k] += c[k]
r = tot['K'] + tot['P'] + tot['N']
print(f"\nALL: units {tot['units']}: key {tot['K']} ({100*tot['K']/tot['units']:.1f}%), +others {tot['K']+tot['P']} "
      f"({100*(tot['K']+tot['P'])/tot['units']:.1f}%), read {r} ({100*r/tot['units']:.1f}%); conjecture {tot['C']}, open {tot['U']}")
print(f"ALL: words {tot['words']}: read {tot['wread']} ({100*tot['wread']/tot['words']:.1f}%), from the key alone {tot['wkey']}")
