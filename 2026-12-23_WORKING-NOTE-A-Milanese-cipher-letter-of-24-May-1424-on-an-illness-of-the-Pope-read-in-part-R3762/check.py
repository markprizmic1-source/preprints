#!/usr/bin/env python3
"""Recounts the numbers of the R3762 paper from transcription.tsv, table.tsv, words.tsv and reading.tsv. No other input."""
import csv,itertools,sys
def rd(f): return [r for r in csv.reader((l for l in open(f,encoding='utf8') if not l.startswith('#')),delimiter='\t')][1:]
T=rd('transcription.tsv'); tab=rd('table.tsv'); W=rd('words.tsv'); R=rd('reading.tsv')
n=len(T); lines=sorted({int(r[0]) for r in T})
print(f"cipher signs: {n} in lines {lines[0]}-{lines[-1]}; sign labels: {len(tab)}")
nov=[r for r in tab if r[1]=='']; print(f"labels without a value: {len(nov)} ({sum(int(r[3]) for r in nov)} signs)")
src={}
for r in tab: src[r[2]]=src.get(r[2],0)+1
print("labels by source:",', '.join(f"{k} {v}" for k,v in sorted(src.items())))
assert sum(int(r[3]) for r in tab)==n
# hand reading
bypos={(int(r[0]),int(r[1])):r for r in T}
tot={'S':0,'P':0}; forced=0; seen=set(); ok=True
for ln,st,k,w,g in R:
    ln,st,k=int(ln),int(st),int(k); cells=[bypos[(ln,st+i)] for i in range(k)]
    for i in range(k):
        assert (ln,st+i) not in seen; seen.add((ln,st+i))
    alts=[c[3].split('|') if c[3] else [''] for c in cells]
    build=any(''.join(p)==w for p in itertools.product(*alts))
    if g.endswith('*'):
        forced+=k
        if build: print("note: marked * but buildable:",w)
    elif not build:
        ok=False; print("NOT buildable from the listed values:",ln,st,w)
    tot[g[0]]+=k
s,p=tot['S'],tot['P']
print(f"hand reading: {len(R)} words; signs in sure words {s} ({100*s/n:.1f}%); in probable words {p} ({100*p/n:.1f}%); together {s+p} ({100*(s+p)/n:.1f}%)")
print(f"  of the probable signs, {forced} are in words that need a sign changed (marked P*)")
# mechanical cut, rule A
short={'a','ab','ac','ad','at','de','e','ex','et','in','is','id','ea','eo','ei','me','te','se','si','ut','ne','nos','non','que','qui','quo','quam','cum','per','pro','sed','nec','hec','hoc','his','tua','sua','tue','sue','sub','est','sit','res','rei','rem','re','iam','eum','eam','eis','ita','tam','uel','aut','an','ob'}
A=[r for r in W if r[0]=='A']; cov=0; long5=0
for _,st,k,w,c in A:
    k=int(k); c=int(c)
    assert w in short or (len(w)>=4 and c>=3) or (len(w)==3 and c>=50), w
    cov+=k
    if len(w)>=5: long5+=k
assert cov==sum(1 for r in T if r[4])
print(f"mechanical cut (rule A): {cov} signs ({100*cov/n:.1f}%) fall in list words; {long5} ({100*long5/n:.1f}%) in words of 5 letters or more")
print("all checks passed" if ok else "CHECK FAILED"); sys.exit(0 if ok else 1)
