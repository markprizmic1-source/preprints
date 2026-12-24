"""Merge independent blind readings of the pale-ink strips.
A word occurrence is 'confirmed' when at least two different readers give compatible
spellings on the same strip line (+-1). Chance level: the same clustering with the
readers' line numbers shifted against each other by 5-9 lines."""
import csv, re, unicodedata
def _strip_acc(w):
    w = unicodedata.normalize('NFD', w.lower())
    return ''.join(c for c in w if unicodedata.category(c) != 'Mn').replace('\u2019', "'")
def norm(w): return re.sub(r"^(qu|[ldjnmsc])'", '', _strip_acc(w))
def pat(w): return [re.sub(r"[^a-z0-9]", '', p) for p in re.split(r'\[\?\]', norm(w))]
def known(w): return sum(len(p) for p in pat(w))
def compatible(a, b):
    pa, pb = pat(a), pat(b)
    if len(pa) == 1 and len(pb) == 1: return pa[0] == pb[0] and len(pa[0]) > 0
    if min(known(a), known(b)) < 4: return False
    rx = lambda parts: re.compile('^' + '.{0,3}'.join(map(re.escape, parts)) + '$')
    fa = ''.join(pa) if len(pa) == 1 else None; fb = ''.join(pb) if len(pb) == 1 else None
    if fa is not None: return bool(rx(pb).match(fa))
    if fb is not None: return bool(rx(pa).match(fb))
    return pa[0][:3] == pb[0][:3] and pa[0][:3] != '' and (pa[-1][-2:] == pb[-1][-2:] or pa[-1] == '' or pb[-1] == '')
def load(path):
    rows = []
    for row in csv.reader(open(path, encoding='utf-8'), delimiter='\t'):
        if len(row) < 5 or row[0] == 'line': continue
        conf = row[4].strip().upper(); w = row[3].strip()
        if conf not in ('C', 'P') or w in ('-', '', '[?]') or known(w) < 1: continue
        try: line = int(re.sub(r'\D', '', row[0]))
        except ValueError: continue
        rows.append(dict(line=line, w=w, conf=conf))
    return rows
def clusters(R, shifts=None):
    names = sorted(R); shifts = shifts or {n: 0 for n in names}
    occ = [(n, x['line'] + shifts[n], x['w']) for n in names for x in R[n]]
    used = [False] * len(occ); out = []
    for i, (n, l, w) in enumerate(occ):
        if used[i]: continue
        used[i] = True; mem = [(n, l, w)]; seen = {n}
        for j in range(i + 1, len(occ)):
            m, l2, w2 = occ[j]
            if used[j] or m in seen: continue
            if abs(l2 - l) <= 1 and compatible(w, w2):
                used[j] = True; mem.append((m, l2, w2)); seen.add(m)
        out.append(mem)
    return out
def confirmed(cl, minlen=0):
    return [c for c in cl if len({m[0] for m in c}) >= 2 and min(known(m[2]) for m in c) >= minlen]
def leaf_stats(R):
    names = sorted(R); cl = clusters(R); conf = confirmed(cl); n4 = len(confirmed(cl, 4))
    nul, nul4 = [], []
    for k in (-9, -8, -7, -6, -5, 5, 6, 7, 8, 9):
        sh = {n: (0 if i == 0 else k * (1 if i % 2 else -1)) for i, n in enumerate(names)}
        c2 = clusters(R, sh); nul.append(len(confirmed(c2))); nul4.append(len(confirmed(c2, 4)))
    return conf, n4, sum(nul) / len(nul), sum(nul4) / len(nul4)
