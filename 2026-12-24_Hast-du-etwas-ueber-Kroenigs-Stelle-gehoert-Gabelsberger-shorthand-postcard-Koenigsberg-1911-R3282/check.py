"""Counts the shorthand outlines and prints the reading line by line."""
from collections import Counter
R=[l.rstrip('\n').split('\t') for l in open('shorthand.tsv',encoding='utf-8')][1:]
for n in sorted({r[0] for r in R},key=int):
    print(n,' '.join('[..]' if r[4]=='unread' else r[3]+('(?)' if r[4]=='doubtful' else '') for r in R if r[0]==n))
c=Counter(r[4] for r in R); t=len(R)
print(f"{t} outlines: {c['read']} read ({100*c['read']/t:.1f}%), {c['doubtful']} doubtful, {c['unread']} unread")
