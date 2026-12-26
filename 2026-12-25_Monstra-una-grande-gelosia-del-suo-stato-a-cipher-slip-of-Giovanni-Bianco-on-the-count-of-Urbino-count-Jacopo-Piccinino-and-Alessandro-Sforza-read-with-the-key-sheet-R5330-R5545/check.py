#!/usr/bin/env python3
"""Recount R5545 from signs.txt. Usage: python3 check.py [signs.txt]
Prints, per line: labels, signs, unsure signs, and the letter stream the key gives.
A sign = a label whose value is not '~'. Unsure = value marked '?'. Null = value '0'."""
import sys, collections
f = sys.argv[1] if len(sys.argv) > 1 else "signs.txt"
L = S = U = N = 0
forms = collections.Counter(); vals = collections.Counter(); names = collections.Counter()
pairs = collections.defaultdict(set)
print("line labels signs unsure stream")
for ln in open(f, encoding="utf-8"):
    if ln.startswith("#") or ":" not in ln: continue
    lab, body = ln.split(":", 1)
    l = s = u = 0; out = []
    for tok in body.split():
        label, val = tok.rsplit("=", 1)
        l += 1
        if val == "~": continue
        s += 1
        uns = val.endswith("?")
        if uns: val = val[:-1]; u += 1
        forms[label] += 1; vals[val] += 1; pairs[label].add(val)
        if val == "0": N += 1; continue
        if val.startswith("["): names[val] += 1; out.append(" " + val + ("?" if uns else "") + " ")
        else: out.append(val + ("?" if uns else ""))
    L += l; S += s; U += u
    print(lab, l, s, u, "".join(out))
print(f"\nlabels {L}; signs {S}; unsure {U}; read {S-U} of {S} = {100*(S-U)/S:.1f}%")
print(f"nulls {N}; word and name signs {sum(names.values())}: " + ", ".join(f"{k} x{v}" for k, v in sorted(names.items())))
print(f"labels in use {len(forms)}; different values {len(vals)}")
multi = {k: sorted(v) for k, v in pairs.items() if len(v) > 1}
print(f"labels that carry more than one value (one label for signs the key keeps apart): {len(multi)}")
for k in sorted(multi, key=lambda k: -forms[k]): print(f"  {k} ({forms[k]}): {' '.join(multi[k])}")
print(f"signs under such labels: {sum(forms[k] for k in multi)} of {S}")
