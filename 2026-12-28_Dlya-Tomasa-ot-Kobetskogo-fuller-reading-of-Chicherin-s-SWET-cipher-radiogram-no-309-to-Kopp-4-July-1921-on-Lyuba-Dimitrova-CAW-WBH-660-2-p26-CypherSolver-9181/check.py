"""Recount every number in the paper on SWET no. 309 (CypherSolver catalogue 9181).

  python3 check.py CS          CS = a clone of https://github.com/dbourdeau/cyphersolver
                               (uses targets/swet1921: key.tsv, contacts.tsv, dvp.u32.gz and
                               the scoring code in indicators.py, all unchanged).
  python3 check.py CS --quick  skips the phrase-family controls (they take several minutes).
"""
import csv, itertools, json, random, sys
from pathlib import Path

CS = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(CS / 'targets' / 'swet1921'))
import indicators as I                    # CypherSolver's frozen SWET scorer
import numpy as np

HERE = Path(__file__).resolve().parent
K = json.load(open(HERE / 'key.json', encoding='utf-8'))
KEY = {r['pair']: r['text'] for r in csv.DictReader(
    open(CS / 'targets/swet1921/key.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
TABLE = I.score_table()
ORDER, N, W = K['order_wire_block_to_grid_column'], K['length_cells'], 14

# ---------------------------------------------------------------- transcription
G = []
for line in open(HERE / 'transcription.txt', encoding='utf-8'):
    if line.startswith('L'):
        G += line.split(':', 1)[1].split()
opener, groups = G[0], G[1:]
assert opener == '20864' and len(groups) == 41
fix = {2: '44583', 19: '69355', 28: '94491'}          # see key.json, transcription_fixes
for n, v in fix.items():
    groups[n - 1] = v

def stream(gr):
    """Payload digits: drop the counter 00025, the third digit of the first ten body groups,
    and the two late indicator groups; cut to the indicator length (the rest is zero fill)."""
    body = [x for x in gr if x != '00025']
    n = len(body); s = []
    for i, x in enumerate(body):
        if i in (n - 3, n - 2):
            continue
        s += [c for d, c in enumerate(x) if i >= 10 or d != 2]
    assert len(s) == N + 4 and s[N:] == ['0'] * 4, len(s)
    return s[:N]

def pairs(s, order):
    row = [None] * len(s)
    pos = (i for c in order for i in range(c, len(s), W))
    for p, x in zip(pos, s):
        row[p] = x
    return [a + b for a, b in zip(row[::2], row[1::2])]

def text(pp):
    return ''.join(KEY.get(p, '?') for p in pp)

def score(pp):
    z = np.array([100, 100] + [int(p) if p.isdigit() else 100 for p in pp])
    return float(TABLE[z[:-2], z[1:-1], z[2:]].mean(dtype='f8'))

received = stream(groups)
em = list(groups)
for e in K['emendations']:
    x = list(em[e['field'] - 1]); assert x[e['digit'] - 1] == e['from'], e
    x[e['digit'] - 1] = e['to']; em[e['field'] - 1] = ''.join(x)
emended = stream(em)

t0, t1 = text(pairs(received, ORDER)), text(pairs(emended, ORDER))
assert t0 == K['expected_received'] and t1 == K['expected_emended']
print('received:', t0)
print('emended: ', t1)

# ---------------------------------------------------------------- the changes
MORSE = dict(zip('1234567890', ['.----', '..---', '...--', '....-', '.....',
                                '-....', '--...', '---..', '----.', '-----']))
ch = K['emendations']
near = sum(sum(a != b for a, b in zip(MORSE[e['from']], MORSE[e['to']])) == 1 for e in ch)
print(f'changed digits: {len(ch)}; one Morse element from the received digit: {near}')
cells = sum(a != b for a, b in zip(received, emended))
print(f'cells changed in the payload: {cells} of {N}')

# ---------------------------------------------------------------- words
rows = list(csv.DictReader(open(HERE / 'words.tsv', encoding='utf-8'), delimiter='\t'))
c = {k: sum(r['status'] == k for r in rows) for k in ('received', 'emended', 'unread')}
tot = len(rows)
print(f"words: {tot} slots; as received {c['received']} ({100*c['received']/tot:.1f}%); "
      f"emended {c['emended']}; unread {c['unread']}; "
      f"read with emendations {c['received']+c['emended']} ({100*(c['received']+c['emended'])/tot:.1f}%)")

# ---------------------------------------------------------------- scores and order control
s0, s1 = score(pairs(received, ORDER)), score(pairs(emended, ORDER))
print(f'score: received {s0:.3f}; emended {s1:.3f}')
rng = random.Random(9181)
ctl = []
for _ in range(999):
    o = list(range(W)); rng.shuffle(o); ctl.append(score(pairs(received, o)))
ctl = np.array(ctl)
print(f'order 095 on the received text: {s0:.3f}; 999 random width-14 orders: best {ctl.max():.3f}, '
      f'mean {ctl.mean():.3f}, sd {ctl.std():.3f}, z {(s0-ctl.mean())/ctl.std():.1f}, '
      f'{int((ctl >= s0).sum())} at or above')

if '--quick' in sys.argv:
    sys.exit()

# ---------------------------------------------------------------- phrase-family controls
# Fewest digit changes that make some phrase of a family appear anywhere in the pair sequence.
TOK = {v: k for k, v in KEY.items() if v not in ('?', '"', '.') and v}
DIG = 'ноль один два три четыре пять шесть семь восемь девять'.split()
NAMES = ('томаса кобецкого коппа литвинова чичерина радека зиновьева ленина троцкого красина '
         'крестинского стомонякова бухарина карахана уншлихта дзержинского ганецкого рейха леви '
         'пятницкого раковского иоффе мархлевского менжинского сталина рыкова каменева аралова').split()
FAM = {
    'для X от Y': ['для' + a + 'от' + b for a in NAMES for b in NAMES if a != b]
                + ['от' + a + 'для' + b for a in NAMES for b in NAMES if a != b],
    'нр <number> абзац': ['нр' + ''.join(d) + 'абзац' for r in (2, 3) for d in itertools.product(DIG, repeat=r)],
    'не расшифровывается': ['нерасшифровывается', 'нерасшифровываются', 'повторите', 'срочноповторите'],
}

def fewest(seq, order):
    pp = pairs(seq, order); n = len(pp); s = np.arange(n)
    T = {c: np.array([(p[0] != c[0]) + (p[1] != c[1]) for p in pp] + [50] * 80, dtype=np.int32)
         for c in set(TOK.values())}
    out = {}
    for fam, phrases in FAM.items():
        best = 10 ** 4
        for ph in phrases:
            dp = [dict() for _ in range(len(ph) + 1)]; dp[0][0] = np.zeros(n, dtype=np.int32)
            for i in range(len(ph)):
                for j, v in dp[i].items():
                    for ln in (1, 2):
                        t = ph[i:i + ln]
                        if len(t) < ln or t not in TOK:
                            continue
                        cost = v + T[TOK[t]][s + j]
                        d = dp[i + ln]
                        d[j + 1] = np.minimum(d[j + 1], cost) if j + 1 in d else cost
            for j, v in dp[len(ph)].items():
                ok = (s + j) <= n
                if ok.any():
                    best = min(best, int(v[ok].min()))
        out[fam] = best
    return out

real = fewest(received, ORDER)
print('phrase families, real message:', real)
rng = random.Random(7)
ctls = []
for i in range(50):
    x = received[:]; rng.shuffle(x); ctls.append(fewest(x, ORDER))
    o = list(range(W)); rng.shuffle(o); ctls.append(fewest(received, o))
for fam in FAM:
    v = np.array([cc[fam] for cc in ctls])
    print(f'  {fam}: real {real[fam]}; 100 controls best {v.min()}, median {int(np.median(v))}; '
          f'controls at or below real: {int((v <= real[fam]).sum())}')
