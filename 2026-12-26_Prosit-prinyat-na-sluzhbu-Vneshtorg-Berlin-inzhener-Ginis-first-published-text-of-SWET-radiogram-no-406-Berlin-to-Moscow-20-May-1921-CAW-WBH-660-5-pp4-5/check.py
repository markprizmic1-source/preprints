#!/usr/bin/env python3
"""Recount every number in the paper on SWET radiogram no. 406 (20 May 1921, CAW-WBH I.301.8.660/5 pp. 4-5).

usage: python3 check.py /path/to/cyphersolver
Reads the frozen SWET table targets/swet1921/key.tsv (recovered by Craig Vander Galien), decimal.txt
and the swet1921 Russian readings (for the letter model) from a CypherSolver clone.
Python 3 only; no other packages.
"""
import csv, glob, hashlib, json, math, os, random, re, sys
from collections import Counter

CS = sys.argv[1]
T = os.path.join(CS, "targets")
H = os.path.dirname(os.path.abspath(__file__))
kp = os.path.join(T, "swet1921/key.tsv")
assert hashlib.sha256(open(kp, "rb").read().replace(b"\r", b"")).hexdigest() == \
    "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423", "SWET table changed"
KEY = {r["pair"]: r["text"] for r in csv.DictReader(open(kp, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
DIG = {x: str(i) for i, r in enumerate(open(os.path.join(T, "swet1921/decimal.txt"))) for x in r.split()}
K = json.load(open(os.path.join(H, "key.json")))

# transcription: opener + body; counters (00025, 00050, and the "0075" written as 00075) removed
g = " ".join(l for l in open(os.path.join(H, "transcription.txt")) if not l.startswith("#")).split()
k, groups = 25, []
for x in g:
    if x == f"{k:05d}":
        k += 25
        continue
    groups.append(x)
opener, body = groups[0], groups[1:]

def lab(s): return DIG.get(s[:2], "?") + DIG.get(s[2:4], "?") + s[4]
early = "".join(s[2] for s in body[:10]); late = "".join(body[-3:-1])
stream = "".join((x[:2] + x[3:]) if i < 10 else x for i, x in enumerate(body) if i not in (len(body) - 3, len(body) - 2))

def inv(seq, o, L):
    seq = (seq + "?" * L)[:L]; w = len(o); row = ["?"] * L
    for p, c in zip((i for kk in o for i in range(kk, L, w)), seq): row[p] = c
    return "".join("?" if "?" in a + b else KEY.get(a + b, "?") for a, b in zip(row[::2], row[1::2]))

ABC = "абвгдежзийклмнопрстуфхцчшщъыьэюя"; fo = str.maketrans("ёй", "еи")
tri, bi = Counter(), Counter()
for f in glob.glob(os.path.join(T, "swet1921/texts/*/ru.txt")):
    s = "  " + re.sub(f"[^{ABC}]", "", open(f, encoding="utf-8").read().lower().translate(fo))
    for i in range(2, len(s)):
        tri[s[i - 2:i + 1]] += 1; bi[s[i - 2:i]] += 1

def score(t):
    s = n = 0; c = "  "
    for ch in t:
        if ch == "?":
            c = "  "; s -= 1.5; n += 1; continue
        if ch not in ABC: continue
        s += math.log((tri[c + ch] + .3) / (bi[c] + .3 * 32)) + math.log(32); n += 1; c = (c + ch)[-2:]
    return s / max(n, 1)

print(f"opener {opener}; body groups {len(body)}; payload digits {len(stream)}")
print(f"indicators: early {lab(early[:5])}/{lab(early[5:])}, late {lab(late[:5])}/{lab(late[5:])}")
L, o = K["length"], K["order"]
print(f"order {K['order_code']}, width {len(o)}, length {L}, fill {len(stream) - L}")
t = inv(stream, o, L)
assert t == open(os.path.join(H, "reading_literal.txt"), encoding="utf-8").read().strip()
print(f"decoded: {L // 2} pairs, {t.count('?')} without a value")
sc = score(t)
rng = random.Random(20261226); ctrl = []
for _ in range(999):
    b = body[:]; rng.shuffle(b)
    s2 = "".join((x[:2] + x[3:]) if i < 10 else x for i, x in enumerate(b) if i not in (len(b) - 3, len(b) - 2))
    ctrl.append(score(inv(s2, o, L)))
print(f"control: score {sc:.3f}; {sum(c >= sc for c in ctrl)}/999 shuffled bodies at or above (max {max(ctrl):.3f}, mean {sum(ctrl)/len(ctrl):.3f})")
W = list(csv.DictReader(open(os.path.join(H, "words.tsv"), encoding="utf-8"), delimiter="\t"))
n = len(W); c = Counter(w["status"] for w in W)
print(f"words {n}: literal {c['L']} ({100 * c['L'] / n:.1f}%), restored {c['D']}, unread {c['H']}")

# every column order held in CypherSolver (pool.tsv, wires.json, single-dispatch key.json files), fills 0-4
bank = {}
def add(lab, od):
    if isinstance(od, list) and len(od) >= 10 and sorted(od) == list(range(len(od))): bank.setdefault(tuple(od), lab)
for ln in list(open(os.path.join(T, "swet1921/pool.tsv")))[1:]:
    p = ln.rstrip("\n").split("\t"); add(p[0], list(map(int, p[3].split())))
for kk, w in json.load(open(os.path.join(T, "swet1921/wires.json"))).items(): add(w.get("code", "?"), w.get("order"))
for f in glob.glob(os.path.join(T, "*1921*/key.json")):
    try: j = json.load(open(f))
    except Exception: continue
    add(j.get("order_code", "?"), j.get("wire_block_to_grid_col_zero_based") or j.get("order"))
res = sorted(((score(inv(stream, list(od), len(stream) - fl)), lab, fl) for od, lab in bank.items() for fl in range(5) if (len(stream) - fl) % 2 == 0), reverse=True)
print(f"order bank: {len(bank)} orders; best {res[0][1]} (fill {res[0][2]}) {res[0][0]:.3f}; next other order {next(r for r in res if r[1] != res[0][1])[1]} {next(r for r in res if r[1] != res[0][1])[0]:.3f}")
