#!/usr/bin/env python3
"""Recount every number in the paper on SWET radiogram no. 666 (17 July 1921).

Run:  python3 check.py   (standard library only; reads the files in this folder)

Files: copyA_p16.txt, copyB_p6.txt (transcriptions), collation.tsv (adopted groups),
body_collated.txt, key.json (order 071), swet_table.tsv and decimal.txt (CypherSolver
swet1921), words.tsv (word division), bigrams.tsv (control model).
"""
import csv, json, math, random, statistics

def groups(path, drop=()):
    return [g for line in open(path, encoding="utf-8") if not line.startswith("#")
            for g in line.split() if g not in drop]

TABLE = {r["pair"]: r["text"] for r in csv.DictReader(
    open("swet_table.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
DIGIT = {x: str(i) for i, row in enumerate(open("decimal.txt").read().splitlines()) for x in row.split()}
KEY = json.load(open("key.json"))
ORDER, FILL, CELLS, WIDTH = KEY["transmit_order_zero_based"], KEY["fill"], KEY["cells"], KEY["width"]

# 1. Witnesses
A = groups("copyA_p16.txt")
B = groups("copyB_p6.txt", drop=("00025", "00050", "00075", "00100"))
print(f"Copy A (p. 16): opener {A[0]} + {len(A) - 1} body groups (counters removed)")
print(f"Copy B (p. 6): {len(B)} body groups (counters removed; no opener)")

# 2. Collation: every adopted digit comes from A or B, except in the two restored groups
rows = list(csv.DictReader(open("collation.tsv", encoding="utf-8"), delimiter="\t"))
body = groups("body_collated.txt")
assert [r["adopted"] for r in rows] == body and len(body) == 112
kinds = {}
for r in rows:
    kinds[r["basis"].split(":")[0]] = kinds.get(r["basis"].split(":")[0], 0) + 1
    if r["basis"].startswith("restored"):
        continue
    for d, c in enumerate(r["adopted"]):
        assert c in (r["A_p16"][d:d + 1], r["B_p6"][d:d + 1]), (r["group"], d)
print(f"Collated body: {len(body)} groups; " + "; ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
restored = {int(r["group"]) - 1: r for r in rows if r["basis"].startswith("restored")}
print("Restored groups:", ", ".join(f"{i + 1} ({r['A_p16'] or r['B_p6']} -> {r['adopted']})" for i, r in restored.items()))

# 3. Indicators (CypherSolver swet1921 rule)
def label(s):
    return DIGIT.get(s[:2], "?") + DIGIT.get(s[2:4], "?") + s[4]
early = "".join(g[2] for g in body[:10])
late = "".join(body[-3:-1])
print(f"Early indicator digits {early}: code {label(early[:5])}, size {label(early[5:])}")
print(f"Late indicator groups {body[-3]} {body[-2]}: code {label(late[5:])}, size {label(late[:5])}")

# 4. Stream and decryption
def stream(b):
    s = []
    for i, g in enumerate(b):
        if i in (len(b) - 3, len(b) - 2):
            continue
        s += [c for d, c in enumerate(g) if i >= 10 or d != 2]
    return s

def decrypt(s, order=ORDER):
    s = s[:len(s) - FILL]
    assert len(s) == CELLS
    row = [None] * CELLS
    for p, c in zip((i for col in order for i in range(col, CELLS, WIDTH)), s):
        row[p] = c
    return [TABLE.get(row[i] + row[i + 1], "?") if "?" not in row[i] + row[i + 1] else "?"
            for i in range(0, CELLS, 2)]

S = stream(body)
print(f"Digits after removing indicators: {len(S)} = {CELLS} cells + {len(S) - CELLS} fill; pairs {CELLS // 2}")
collated = decrypt(S)
received = list(body)
for i, r in restored.items():
    received[i] = r["A_p16"] if i == 17 else r["B_p6"]
received[17] = "03??3"          # A typed only 0393: digits 1, 2 and 5 are taken as 0, 3, 3; 3 and 4 unknown
received_cells = decrypt(stream(received))

# 5. Word count
words = list(csv.DictReader(open("words.tsv", encoding="utf-8"), delimiter="\t"))
assert "".join(w["cells_collated"] for w in words) == "".join(collated)
n = strict = lenient = 0
holes_strict, holes_lenient = [], []
for w in words:
    if w["word"] == ".":
        continue
    a, b = int(w["pair_from"]) - 1, int(w["pair_to"])
    n += 1
    if "".join(received_cells[a:b]) == w["word"]:
        strict += 1
    else:
        holes_strict.append(w["word"])
    if "".join(collated[a:b]) == w["word"]:
        lenient += 1
    else:
        holes_lenient.append(w["word"])
print(f"Words: {n}")
print(f"Literal, received digits only (strict): {strict}/{n} = {100 * strict / n:.1f}%")
print(f"Literal, with the two restored groups: {lenient}/{n} = {100 * lenient / n:.1f}%")
print("Holes with restorations:", ", ".join(holes_lenient))
print("Holes on received digits only:", ", ".join(holes_strict))

# 6. Control: order 071 against shuffled column orders of the same width, collated stream
big = {}
for r in csv.DictReader(open("bigrams.tsv", encoding="utf-8"), delimiter="\t"):
    big[(r["first"], r["second"])] = int(r["count"])
uni = {}
for (a, b), c in big.items():
    uni[a] = uni.get(a, 0) + c
tot = sum(uni.values()); V = 32
def score(cells):
    t = [c for c in "".join(cells) if "а" <= c <= "я"]
    return sum(math.log((big.get((a, b), 0) + 0.5) / (uni.get(a, 0) + 0.5 * V))
               - math.log((uni.get(b, 0) + 0.5) / (tot + 0.5 * V)) for a, b in zip(t, t[1:]))
true = score(collated)
rng = random.Random(6340)
ctrl = []
for _ in range(2000):
    o = ORDER[:]; rng.shuffle(o); ctrl.append(score(decrypt(S, o)))
m, sd = statistics.mean(ctrl), statistics.pstdev(ctrl)
print(f"Control: order 071 scores {true:.1f}; 2000 shuffled orders {m:.1f} +/- {sd:.1f} (max {max(ctrl):.1f}); "
      f"z = {(true - m) / sd:.1f}; shuffles at or above: {sum(c >= true for c in ctrl)}")
print("Collated decryption:", "".join(collated))
