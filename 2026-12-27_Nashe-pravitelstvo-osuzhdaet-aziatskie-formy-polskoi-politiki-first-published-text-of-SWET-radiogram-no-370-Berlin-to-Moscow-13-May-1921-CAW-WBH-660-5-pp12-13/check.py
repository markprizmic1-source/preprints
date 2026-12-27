#!/usr/bin/env python3
"""Recount every number in the paper on SWET radiogram no. 370 (13 May 1921, CAW-WBH I.301.8.660/5 pp. 12-13).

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

g = " ".join(l for l in open(os.path.join(H, "transcription.txt")) if not l.startswith("#")).split()
k, groups, gaps = 25, [], []
for x in g:
    if x == f"{k:05d}":
        k += 25; gaps.append(len(groups)); continue
    groups.append(x)
opener, body = groups[0], groups[1:]
sizes = [gaps[0]] + [b - a for a, b in zip(gaps, gaps[1:])]
print(f"opener {opener}; body groups {len(body)}; groups between counters {sizes}")
gi = K["lost_groups"]["before_body_index"]; nl = K["lost_groups"]["count"]
body = body[:gi] + ["?????"] * nl + body[gi:]

def lab(s): return DIG.get(s[:2], "?") + DIG.get(s[2:4], "?") + s[4]
def strm(b): return "".join((x[:2] + x[3:]) if i < 10 else x for i, x in enumerate(b) if i not in (len(b) - 3, len(b) - 2))
early = "".join(s[2] for s in body[:10]); late = "".join(body[-3:-1]); stream = strm(body)
print(f"with {nl} masked groups: payload digits {len(stream)}")
print(f"indicators: early {lab(early[:5])}/{lab(early[5:])}, late {lab(late[:5])}/{lab(late[5:])}")

def grid(seq, o, L):
    seq = (seq + "?" * L)[:L]; w = len(o); row = ["?"] * L
    for p, c in zip((i for kk in o for i in range(kk, L, w)), seq): row[p] = c
    return "".join(row)
def dec(r): return "".join("?" if "?" in r[i:i + 2] else KEY.get(r[i:i + 2], "?") for i in range(0, len(r) - 1, 2))
def read(seq, o, L, cut):
    r = grid(seq, o, L); return dec(r[:cut] + r[cut + 1:])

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

L, o, cut = K["length"], K["order"], K["stray_digit"]["grid_cell"]
print(f"order {K['order_code']}, width {len(o)}, length {L}, fill {len(stream) - L}")
t = read(stream, o, L, cut)
assert t == open(os.path.join(H, "reading_literal.txt"), encoding="utf-8").read().strip()
r = grid(stream, o, L)
print(f"decoded: {(L - 1) // 2} pairs after the stray digit, {t.count('?')} without a value")
no_cut = score(dec(r)); cuts = sorted(((score(dec(r[:c] + r[c + 1:])), c) for c in range(L)), reverse=True)
print(f"stray digit: score without deletion {no_cut:.3f}; with cell {cut} deleted {score(t):.3f}; best cells {[c for _, c in cuts[:8]]}")
sc = score(t)
rng = random.Random(20261227); ctrl = []
for _ in range(999):
    b = [x for x in body if x != "?????"]; rng.shuffle(b); b = b[:gi] + ["?????"] * nl + b[gi:]
    ctrl.append(score(read(strm(b), o, L, cut)))
print(f"control: score {sc:.3f}; {sum(c >= sc for c in ctrl)}/999 shuffled bodies at or above (max {max(ctrl):.3f}, mean {sum(ctrl)/len(ctrl):.3f})")
W = list(csv.DictReader(open(os.path.join(H, "words.tsv"), encoding="utf-8"), delimiter="\t"))
n = len(W); c = Counter(w["status"] for w in W)
print(f"words {n}: literal {c['L']} ({100 * c['L'] / n:.1f}%), restored {c['D']}, unread {c['H']}")
