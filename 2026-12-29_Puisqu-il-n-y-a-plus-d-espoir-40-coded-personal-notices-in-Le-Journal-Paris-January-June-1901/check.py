"""Applies the stated key to every coded part of readings_1901_jan_jun.tsv and recounts the words.
In the transcription, {KEY:...} marks a coded part. Run: python3 check.py"""
import csv,re,unicodedata
A26='abcdefghijklmnopqrstuvwxyz';A25=A26.replace('w','')
fold=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe')) if c.isascii())
def sh(t,A,n):return ''.join(A[(A.index(c)+n)%len(A)] if c in A else c for c in t)
rw=lambda t:re.sub(r"[a-z'_]+",lambda m:m[0][::-1],t)
K=dict(Z=lambda t:t[::-1],              # whole coded part written backwards
 R=rw,                                  # each word backwards
 S1=lambda t:sh(t,A25,-1),              # one letter back, alphabet without W
 P1=lambda t:sh(t,A26,1),               # one letter forward
 S2=lambda t:sh(t,A26,-2),              # two letters back, 26 letters
 S2n=lambda t:sh(t,A25,-2),             # two letters back, without W
 S7=lambda t:sh(t,A25,7),               # seven letters forward, without W
 RS1=lambda t:sh(rw(t),A25,-1),         # word backwards, then one letter back
 RS2=lambda t:sh(rw(t),A25,-2))         # word backwards, then two letters back
n=words=unread=rep=0;pct=[]
for r in csv.DictReader(open('readings_1901_jan_jun.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    parts=re.findall(r'\{(\w+):([^}]*)\}',r['transcription'])
    w=[x for k,t in parts for x in re.findall(r"[^\W\d_]+(?:['’_][^\W\d_]*)*",t)]
    u=[x for x in r['not_read'].split(';') if x];p=[x for x in r['repairs'].split(';') if x]
    n+=1;words+=len(w);unread+=len(u);rep+=len(p);pct.append((len(w)-len(u))/len(w))
    print(f"{r['no']:>2} {r['date']} {r['signature']:<15} {len(w)-len(u)}/{len(w)}  "+' / '.join(K[k](fold(t)) for k,t in parts)+(f"   [repaired: {'; '.join(p)}]" if p else '')+(f"   [not read: {', '.join(u)}]" if u else ''))
print(f"\nNotices: {n}. Coded words: {words}; read {words-unread} ({100*(words-unread)/words:.1f}%), of which {rep} rest on a repair of the print; not read {unread}.")
print(f"Notices with every coded word read: {sum(x==1 for x in pct)}; at 90% or more: {sum(x>=.9 for x in pct)}; at 80% or more: {sum(x>=.8 for x in pct)}.")
