"""Seam variants: B = {0}; stage k: N_k = -[1, NK), P_k = [1, PK); stage k+1: N = -[NK, X), P = [PK, Y);
order within each stage: negatives first ('NP') or positives first ('PN'). Beyond X / Y: unknown (D)."""
import sys, time
sys.path.insert(0, '.')
from mw import solve, brute_check
def inst(NK, PK, X, Y, pat):
    Nk = set(range(-NK + 1, 0)); Pk = set(range(1, PK))
    Nn = set(range(-X + 1, -NK + 1)); Pn = set(range(PK, Y))
    if pat == 'NP': wins = [Nk, Pk, Nn, Pn]
    else: wins = [Pk, Nk, Pn, Nn]
    idx = {x: i + 1 for i, W in enumerate(wins) for x in W}
    def cls(x):
        if x in idx: return idx[x]
        if x == 0: return 'B'
        return 'D'
    return cls, wins
if __name__ == "__main__":
  for spec in sys.argv[1:]:
        NK, PK, X, Y, pat = spec.split(',')
        NK, PK, X, Y = map(int, (NK, PK, X, Y))
        cls, wins = inst(NK, PK, X, Y, pat)
        t0 = time.time()
        ok, orders, forced = solve(cls, wins)
        extra = ''
        if ok:
            extra = f' check: {len(brute_check(cls, wins, orders, -4*max(X,Y), 4*max(X,Y)))} bad'
        print(f'SEAMV(NK={NK},PK={PK},X={X},Y={Y},{pat}): {"SOLVABLE" if ok else "NO SOLUTION"} ({time.time()-t0:.1f}s){extra}', flush=True)
