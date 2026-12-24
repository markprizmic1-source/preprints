#!/usr/bin/env python3
"""Recount every figure given in paper.md from the data files in this folder.

python3 check.py            -> the counts from the tables
python3 check.py corp.txt   -> also the two chance tests (needs the period word list, see DATA_README.md)
"""
import csv, sys
from collections import Counter


def rows(name):
    with open(name, encoding="utf-8") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"))


def conflicts(pairs):
    """Number of signs given a second, different value (a homophonic cipher may give
    one letter several signs, but one sign only one letter)."""
    k, bad = {}, []
    for sign, value in pairs:
        if k.setdefault(sign, value) != value:
            bad.append((sign, k[sign], value))
    return bad


print("== R7768 (Cowley, Paris, 28 Dec 1652) and R7769")
R = rows("R7768_numbers.tsv")
total = len(R)
read = [r for r in R if r["status"] == "read"]
cand = [r for r in R if r["status"].startswith("candidate")]
print("code numbers in the two letters:", total, "| in R7768:", sum(r["run"] != "5" for r in R))
print("read:", len(read), "of", sum(r["run"] != "5" for r in R),
      "= %.0f%%" % (100 * len(read) / sum(r["run"] != "5" for r in R)))
print("conflicts in SMITH + the HILANDS:", conflicts([(r["number"], r["reading"]) for r in read]))
rep = Counter(r["number"] for r in read)
print("numbers used twice inside the reading:", sorted(n for n, c in rep.items() if c > 1))
print("with the Massonet candidate: conflicts", conflicts([(r["number"], r["reading"]) for r in read + cand]),
      "| would be", len(read) + len(cand), "of", sum(r["run"] != "5" for r in R),
      "= %.0f%%" % (100 * (len(read) + len(cand)) / sum(r["run"] != "5" for r in R)))
print("numbers shared by the candidate and the read words:",
      sorted({r["number"] for r in cand} & {r["number"] for r in read}))

print("\n== R8357 (Burghley to Walsingham, 2 Sept 1571)")
S = rows("R8357_signs.tsv")
item2 = [r for r in S if r["item"] == "2"]
word = "".join(r["reading"] for r in item2)
print("item 2:", len(item2), "signs, read as", word)
print("conflicts on the signs as printed by Digges:", conflicts([(r["Digges_1655_p133"], r["reading"]) for r in item2]))
print("conflicts on the signs as copied in Harley 260:", conflicts([(r["Harley_260_f143v"], r["reading"]) for r in item2]))
items = sorted({r["item"] for r in S})
read_items = sorted({r["item"] for r in S if r["status"] == "read"})
print("items read:", len(read_items), "of", len(items))

print("\n== Known plaintext: Digges p. 245 against Read 1925 i. 238")
A = rows("p245_alignment.tsv")
print("signs aligned:", len(A), "| conflicts:", conflicts([(r["sign"], r["plain"]) for r in A]))
vals = {}
for r in A:
    vals.setdefault(r["sign"], set()).add(r["plain"])
for s in ("5", "8", "4"):
    print("  sign %s in the alignment = %s ; in item 2 of R8357 = %s" % (
        s, "/".join(sorted(vals.get(s, []))),
        "/".join(sorted({r["reading"] for r in item2
                         if s in (r["Digges_1655_p133"], r["Harley_260_f143v"])}))))

print("\n== Group shares (items counted as read)")
group = {"R7768": (13, 22), "R7769": (0, 1), "R8356": (0, 3), "R8357": (1, 2), "R8358": (0, 11)}
assert group["R7768"][0] == len(read)
assert group["R8357"][0] == len(read_items)
a = sum(v[0] for v in group.values()); b = sum(v[1] for v in group.values())
for k, (x, y) in group.items():
    print("  %s: %d of %d" % (k, x, y))
print("  all five: %d of %d = %.0f%%" % (a, b, 100 * a / b))

if len(sys.argv) > 1:
    print("\n== Chance test for item 2 (word list: %s)" % sys.argv[1])
    W = open(sys.argv[1], encoding="utf-8").read().split()
    T = "".join(W); starts, ends, p = [], set(), 0
    for w in W:
        starts.append(p); ends.add(p); p += len(w)
    c = Counter()
    for p in starts:
        t = T[p:p + 13]
        if len(t) == 13 and p + 13 in ends and t[0] == t[3] == t[10] and t[4] == t[5]:
            c[t] += 1
    hit = {t: n for t, n in c.items() if t[0] == "o" and t[1] == "f" and t[12] == "s"}
    print("13-letter phrases ending at a word end with the repeats of item 2 (1=4=11, 5=6):", len(c))
    print("of these with O, F, S where the outside values have them:", len(hit), sorted(hit))
