#!/usr/bin/env python3
"""Decode the three telegrams with key.tsv; count; test the vowel rule of the table."""
from collections import Counter
K = {}
for l in open("key.tsv", encoding="utf8").read().split("\n")[1:]:
    if l: n, v, k = l.split("\t"); K[int(n)] = (v, k)
use, words = Counter(), []
L = [l.strip() for l in open("telegrams.txt", encoding="utf8") if l.strip() and l[0] != "#"]
for head, body in zip(L[::2], L[1::2]):
    out, cur, nums = [], "", []
    for t in body.split():
        if t.isdigit():
            n = int(t); use[n] += 1; nums.append(n); v, k = K[n]; cur += f"[{v}?]" if k == "guess" else v
        elif t == "|":
            words.append((cur, nums)); out.append(cur); cur, nums = "", []
        else:
            cur += t if nums or t in ("me", "á", "de") and t != "á" else ""
            if not nums and not cur: out.append(t.replace("_", " "))
    print(head); print("   ", " ".join(out)); print()
g = [w for w in words if any(K[n][1] == "guess" for n in w[1])]
print("numbers", sum(use.values()), "| different", len(use), "| used once", sum(v == 1 for v in use.values()))
print("cipher words", len(words), "| resting on a guessed whole-word code", len(g), [w[0] for w in g])
fam = {}
for n, (v, k) in K.items():
    if k == "syllable" and len(v) == 2 and v[1] in "aeiou" and v not in ("el",): fam.setdefault(v[0], []).append((n, "aeiou".index(v[1]), v))
steps = bad = 0
for c, x in sorted(fam.items()):
    x.sort(); b = x[0][0] - x[0][1]; steps += len(x) - 1; bad += sum(n - i != b for n, i, _ in x)
    print("  ", c + "-", " ".join(f"{v}={n}" for n, _, v in x))
print("families", len(fam), "| syllables", sum(map(len, fam.values())), "| places fixed by the first of each family", steps, "| exceptions", bad)
