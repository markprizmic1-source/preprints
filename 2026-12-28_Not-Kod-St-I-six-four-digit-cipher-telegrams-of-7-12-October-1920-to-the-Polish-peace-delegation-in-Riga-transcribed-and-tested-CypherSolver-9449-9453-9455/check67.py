"""Tests on six four-digit sheets of 7-12 October 1920 to the Polish peace delegation in Riga (CAW-WBH I.301.8.640/2,
PDF 123-127, 129), with a Kod St I sheet of the same file as control. Shows that they are not Kod St I under a digit
permutation (the model of CypherSolver targets/kodst1920).

    KODST=cyphersolver/targets/kodst1920 python3 check67.py      (Python 3, NumPy; about 12 minutes)

1. fit.py full search (all 10! digit orders) on the groups after the indicator, and after dropping 0-5 leading groups;
   acceptance rule of the target: >= 8 groups, margin >= 12, best score >= 15 above the best of 10 in-group shuffles.
2. Best margin in sliding windows of 26 groups (step 13), and on every 2nd / 3rd group.
3. Repeated groups (groups minus distinct groups) against the number expected for random groups.
"""
import os, sys, random
KODST = os.environ.get('KODST', 'cyphersolver/targets/kodst1920')
sys.path.insert(0, KODST); sys.dont_write_bytecode = True
import fit
HERE = os.path.dirname(os.path.abspath(__file__))

def sheets():
    out, cur = [], None
    for l in open(os.path.join(HERE, 'sheets.txt'), encoding='utf-8'):
        l = l.strip()
        if not l or l.startswith('#'): continue
        if l.startswith('['):
            cur = {'label': l.strip('[]').split('|')[0].strip(), 'groups': []}; out.append(cur)
        else: cur['groups'] += l.split()
    return out

lp, _ = fit.frame_logp()
def rule(us):
    tau, score, margin = fit.search(us, lp)
    rnd = random.Random(1920)
    null = max(float(fit.totals([''.join(rnd.sample(u, 4)) for u in us], lp).max()) for _ in range(10))
    return tau, margin, score - null, len(us) >= 8 and margin >= 12 and score - null >= 15

S = sheets()
print('Six Riga delegation sheets of 7-12 Oct 1920 and a Kod St I control: tests at', KODST)
for s in S:
    g = s['groups']; us = g[1:]; n = len(us)
    print(f"\n== {s['label']}: {len(g)} groups, indicator {g[0]}")
    tau, m, above, ok = rule(us)
    print(f"   1. full search, groups after the indicator: best order {tau}, margin {m:.1f}, {above:.1f} above best shuffle: {'passes' if ok else 'fails'} the rule")
    res = []
    for k in [0, 2, 3, 4, 5]:
        if n - k + 1 < 8: continue
        res.append((fit.search(g[k:], lp)[2], k))
    mb = max(res); print(f"      keeping the indicator or dropping 2-5 leading groups instead: best margin {mb[0]:.1f} (k = {mb[1]})")
    if n >= 39:
        wm = max(fit.search(us[i:i + 26], lp)[2] for i in range(0, n - 25, 13)); print(f"   2. best margin in 26-group windows: {wm:.1f}")
    for st in (2, 3):
        sub = us[::st]
        if len(sub) >= 8: print(f"      every {'2nd' if st == 2 else '3rd'} group: margin {fit.search(sub, lp)[2]:.1f}")
    rep = n - len(set(us)); exp = n * (n - 1) / 2 / 1e4
    print(f"   3. repeated groups: {rep} (random groups: about {exp:.1f})")
