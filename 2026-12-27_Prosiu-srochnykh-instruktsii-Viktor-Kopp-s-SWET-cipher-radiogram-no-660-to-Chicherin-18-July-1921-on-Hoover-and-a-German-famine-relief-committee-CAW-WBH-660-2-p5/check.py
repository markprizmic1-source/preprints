#!/usr/bin/env python3
"""Recount every number in the paper on SWET radiogram no. 660 (Berlin to Moscow, 18 July 1921;
CAW-WBH I.301.8.660/2, PDF p. 5; CypherSolver catalogue 6325).

usage: python3 check.py /path/to/cyphersolver
Reads from a CypherSolver clone: the frozen SWET table targets/swet1921/key.tsv (recovered by
Craig Vander Galien), decimal.txt (the indicator digits), wires.json (order 031) and the swet1921
Russian readings (for the letter model). Python 3 only; no other packages.
"""
import csv, glob, hashlib, json, math, os, random, re, sys
from collections import Counter

CS = sys.argv[1]; T = os.path.join(CS, "targets"); H = os.path.dirname(os.path.abspath(__file__))
kp = os.path.join(T, "swet1921/key.tsv")
assert hashlib.sha256(open(kp, "rb").read().replace(b"\r", b"")).hexdigest() == \
    "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423", "SWET table changed"
KEY = {r["pair"]: r["text"] for r in csv.DictReader(open(kp, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
DIG = {x: str(i) for i, r in enumerate(open(os.path.join(T, "swet1921/decimal.txt"))) for x in r.split()}
K = json.load(open(os.path.join(H, "key.json"))); O, L = K["order"], K["length"]
wires = json.load(open(os.path.join(T, "swet1921/wires.json")))
print("order 031 = swet1921 wires", [w for w in ("240", "285", "604", "650") if w in wires and wires[w].get("order") == O])

# 1. The sheet
sh = " ".join(l for l in open(os.path.join(H, "transcription.txt")) if not l.startswith("#")).split()
CNT = [f"{25*i:05d}" for i in range(1, 8)]
cnt = [x for x in sh if x in CNT]; toks = [x for x in sh if x not in CNT]
pos = [i for i, x in enumerate(sh) if x in CNT]
blocks = [pos[0]] + [b - a - 1 for a, b in zip(pos, pos[1:])] + [len(sh) - pos[-1] - 1]
print(f"sheet: {len(sh)} groups, {len(cnt)} counters {cnt[0]}-{cnt[-1]}, opener {toks[0]}; groups between counters {blocks}")
print("repeated stretch: copy 1 = sheet groups 92-118, copy 2 = 119-146")

# 2. The frame, rebuilt from the sheet
FR = list(csv.DictReader(open(os.path.join(H, "frame.tsv")), delimiter="\t"))
body = json.load(open(os.path.join(H, "frame.json")))["body"]
assert [r["frame_group"] for r in FR] == body and len(body) == 181
kinds = Counter(); used = []
for r in FR:
    if r["source"] == "lost":
        assert r["frame_group"] == "?????"; kinds["lost group"] += 1; continue
    s = toks[int(r["sheet_index"])]; assert s == r["sheet_group"]; used.append(int(r["sheet_index"]))
    ch = {int(c.split(":")[0]) - 1: c for c in r["figure_changes"].split("; ") if c}
    for i, (a, b) in enumerate(zip(s, r["frame_group"])):
        assert (a == b) == (i not in ch), (r, i)
    for c in ch.values(): kinds[c.split(" ", 1)[1]] += 1
    kinds["changed group" if ch else "unchanged group"] += 1
src = Counter(r["source"].split(" (")[0].split(",")[0] for r in FR)
print(f"frame: {len(body)} groups = {kinds['unchanged group']} as on the sheet + {kinds['changed group']} with figure changes + {kinds['lost group']} lost (masked)")
print("frame sources:", dict(src))
print("figure changes:", {k: v for k, v in kinds.items() if 'group' not in k})
unused = [i for i in range(1, len(toks)) if i not in used]
print(f"sheet groups not used: {len(unused)} (all in the repeated stretch: {all(92 <= i <= 146 for i in unused)})")

def lab(s): return DIG.get(s[:2], "?") + DIG.get(s[2:4], "?") + s[4]
def strm(b): return "".join((x[:2] + x[3:]) if i < 10 else x for i, x in enumerate(b) if i not in (len(b) - 3, len(b) - 2))
e = "".join(x[2] for x in body[:10]); l = "".join(body[-3:-1]); s = strm(body)
print(f"indicators: early {lab(e[:5])}/{lab(e[5:])}, late {lab(l[:5])}/{lab(l[5:])}; payload {len(s)} = {L} + fill {len(s)-L} (last group {body[-1]})")

def grid(seq, o, n):
    seq = seq[:n]; w = len(o); row = ["?"] * n
    for p, c in zip((i for kk in o for i in range(kk, n, w)), seq): row[p] = c
    return "".join(row)
def dec(r): return "".join("·" if "?" in r[i:i+2] else KEY.get(r[i:i+2], "#") for i in range(0, len(r) - 1, 2))
t = dec(grid(s, O, L))
assert t == open(os.path.join(H, "reading_literal.txt"), encoding="utf-8").read().strip(), "decode differs"
print(f"decoded {L//2} pairs; {t.count('·')} with a masked figure, {t.count('#')} on an open cell")

ABC = "абвгдежзийклмнопрстуфхцчшщъыьэюя"; fo = str.maketrans("ёй", "еи")
tri, bi = Counter(), Counter()
for f in glob.glob(os.path.join(T, "swet1921/texts/*/ru.txt")):
    z = "  " + re.sub(f"[^{ABC}]", "", open(f, encoding="utf-8").read().lower().translate(fo))
    for i in range(2, len(z)): tri[z[i-2:i+1]] += 1; bi[z[i-2:i]] += 1
def score(x):
    v = n = 0; c = "  "
    for ch in x:
        if ch in "·#": c = "  "; v -= 1.5; n += 1; continue
        if ch not in ABC: continue
        v += math.log((tri[c + ch] + .3) / (bi[c] + .3 * 32)) + math.log(32); n += 1; c = (c + ch)[-2:]
    return v / max(n, 1)
def rd(b, o=O): return dec(grid(strm(b), o, L))
sc = score(t)
sheetfig = [r["sheet_group"] if r["source"] != "lost" else "?????" for r in FR]
noblock = sheetfig[:140] + sheetfig[144:148] + sheetfig[140:144] + sheetfig[148:]
print(f"letter-model score: final frame {sc:.3f}; same frame without the {sum(v for k,v in kinds.items() if 'group' not in k)} figure changes {score(rd(sheetfig)):.3f}; "
      f"and also without the block reorder {score(rd(noblock)):.3f}")
rng = random.Random(20261227); lost = [i for i, x in enumerate(body) if x == "?????"]; real = [x for x in body if x != "?????"]
c1 = []
for _ in range(999):
    b = real[:]; rng.shuffle(b)
    for i in lost: b.insert(i, "?????")
    c1.append(score(rd(b)))
print(f"control 1: {sum(c >= sc for c in c1)}/999 shuffles of the 176 frame groups reach {sc:.3f} (max {max(c1):.3f}, mean {sum(c1)/999:.3f})")
c2 = []
for _ in range(999):
    o = list(range(27)); rng.shuffle(o); c2.append(score(rd(body, o)))
print(f"control 2: {sum(c >= sc for c in c2)}/999 random 27-column orders reach it (max {max(c2):.3f})")

W = list(csv.DictReader(open(os.path.join(H, "words.tsv"), encoding="utf-8"), delimiter="\t"))
c = Counter(); [c.update({w["tier"]: int(w["words"])}) for w in W]; n = sum(c.values())
print(f"words {n}: L {c['L']} ({100*c['L']/n:.1f}%), M {c['M']} (L+M {100*(c['L']+c['M'])/n:.1f}%), "
      f"R {c['R']} (L+M+R {100*(n-c['G'])/n:.1f}%), G {c['G']} ({100*c['G']/n:.1f}%)")
