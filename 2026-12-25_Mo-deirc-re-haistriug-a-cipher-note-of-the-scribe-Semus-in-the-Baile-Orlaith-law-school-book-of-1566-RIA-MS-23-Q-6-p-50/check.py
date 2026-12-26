#!/usr/bin/env python3
"""Recount the note on RIA 23 Q 6 p. 50 from transcription.txt. Usage: python3 check.py [transcription.txt]"""
import sys, collections
rows=[]
for ln in open(sys.argv[1] if len(sys.argv)>1 else "transcription.txt", encoding="utf-8"):
    if ln.startswith("#") or not ln.strip(): continue
    kind, ms, reading, how, status = [x.strip() for x in ln.split("|")]
    rows.append((kind, ms, reading, how, status))
c=[r for r in rows if r[0]=="C"]
n=lambda ms: len(ms.replace("(stroke)","").replace(" ",""))
tot=sum(n(r[1]) for r in c)
by=collections.OrderedDict()
for r in c: by.setdefault(r[4],[]).append(r)
print("cipher words", len(c), "cipher letters", tot)
for st,rs in by.items():
    k=sum(n(r[1]) for r in rs)
    print(f"  {st:5s}: {len(rs)} words, {k} letters ({100*k/tot:.1f}%): " + ", ".join(f"{r[1]} = {r[2]}" for r in rs))
firm=sum(n(r[1]) for r in c if r[4]=="firm")
p80=sum(n(r[1]) for r in c if r[4] in ("firm","p85","p80"))
keyed=sum(n(r[1]) for r in c if "five g" not in r[3])
print(f"letters in words read firmly: {firm} of {tot} = {100*firm/tot:.1f}%")
print(f"letters in words read firmly or as probable: {p80} of {tot} = {100*p80/tot:.1f}%")
print(f"letters given a value by the two systems alone: {keyed} of {tot} = {100*keyed/tot:.1f}%")
print("reading: " + " ".join(r[2] for r in rows[:11]))
