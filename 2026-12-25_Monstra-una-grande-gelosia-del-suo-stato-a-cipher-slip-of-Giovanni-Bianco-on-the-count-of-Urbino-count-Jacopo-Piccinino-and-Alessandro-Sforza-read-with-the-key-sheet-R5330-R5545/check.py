#!/usr/bin/env python3
"""Recount R5545 from transcription.txt (v3) and key.tsv. Usage: python3 check.py
Prints, per line: signs, unsure signs, and the letter stream the key gives.
'label=value' = shape not separable on the image, value from the sense; '?' = unsure; the label 'o' is a null (not counted)."""
import collections
key = {}
for l in open("key.tsv", encoding="utf8"):
    l = l.rstrip("\n")
    if l:
        k, v = l.split("\t"); key[k] = v
AMB = {"y~": {"i", "r"}, "a—": {"ep", "er"}, "a^m": {"em", "en"}, "▮": {"r"}}
tot = uns = amb = nul = 0
forms = collections.Counter(); ambc = collections.Counter(); names = collections.Counter()
print("line signs unsure stream")
for l in open("transcription.txt", encoding="utf8"):
    if l.startswith("#") or ":" not in l: continue
    n, toks = l.split(":", 1); out = []; c = u = 0
    for t in toks.split():
        q = t.endswith("?"); t = t.rstrip("?")
        if "=" in t:
            lab, val = t.split("="); assert val in AMB[lab], (lab, val); amb += 1; ambc[lab] += 1
        else:
            lab = t; val = key[lab]
        forms[lab] += 1
        if lab == "o": nul += 1; out.append("·"); continue
        if val.strip() != val: names[val.strip()] += 1
        c += 1; u += q; out.append(("[" + val.strip() + "?]") if q else val)
    tot += c; uns += u
    print(n, c, u, "".join(out))
print(f"\nsigns {tot}; unsure {uns}; read {tot-uns} of {tot} = {100*(tot-uns)/tot:.1f}%")
print(f"forms {len(forms)} (with the null); nulls {nul}")
print(f"signs whose value is taken from the sense because the shape is not separable: {amb} " + str(dict(ambc)))
print(f"read with the shape itself deciding the value: {tot-uns-(amb-ambc['▮'])} of {tot} (the blotted sign is among the unsure)")
print(f"word and name signs {sum(names.values())}: " + ", ".join(f"{k} x{v}" for k, v in sorted(names.items())))
