#!/usr/bin/env python3
"""Recount R1924 f. 80 from the transcription file. Usage: python3 check.py [transcription.txt]"""
import sys, re, collections
tot=dbt=odd=0; codes=[]; types=collections.Counter(); vals=collections.Counter()
print("line signs sign-doubt word-odd code text")
for ln in open(sys.argv[1] if len(sys.argv)>1 else "transcription.txt", encoding="utf-8"):
    if not ln.startswith("L"): continue
    lab, body = ln.split(":",1); n=d=o=c=0; words=[]
    for w in body.strip().split(" / "):
        w=w.strip()
        if w.startswith("{"): continue
        if w.startswith("["): codes.append(w); c+=1; words.append(w); continue
        s=""
        for t in w.split():
            m=re.fullmatch(r"([a-z]+)(\d)([?!]?)", t); assert m, (lab,t)
            n+=1; types[m.group(1)+m.group(2)]+=1; vals[m.group(1)]+=1
            if m.group(3)=="?": d+=1
            if m.group(3)=="!": o+=1
            s+= "?" if m.group(1)=="x" else m.group(1)
        words.append(s)
    tot+=n; dbt+=d; odd+=o
    print(lab, n, d, o, c, " ".join(words))
print(f"\ncipher signs {tot}; sign-level doubts {dbt}; word-level oddities {odd}")
print(f"read without sign doubt: {tot-dbt} of {tot} = {100*(tot-dbt)/tot:.1f}%")
print(f"read without any flag:   {tot-dbt-odd} of {tot} = {100*(tot-dbt-odd)/tot:.1f}%")
print(f"with the code words as units: {tot-dbt-odd} of {tot+len(codes)} = {100*(tot-dbt-odd)/(tot+len(codes)):.1f}%")
print(f"sign types used {len(types)}; code words/signs {len(codes)} ({len(set(codes))} different): {' '.join(codes)}")
print("sign-type counts:", " ".join(f"{k}:{v}" for k,v in sorted(types.items())))
