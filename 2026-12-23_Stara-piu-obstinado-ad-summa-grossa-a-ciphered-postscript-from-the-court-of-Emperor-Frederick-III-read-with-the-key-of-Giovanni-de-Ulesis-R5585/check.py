# recounts every number in the paper from transcription.tsv and table.tsv
import collections
rows=[l.rstrip('\n').split('\t') for l in open('transcription.tsv') if not l.startswith('#') and l.strip()]
tab=[l.rstrip('\n').split('\t') for l in open('table.tsv') if not l.startswith('#') and l.strip()]
c=collections.Counter(r[4] for r in rows)
lines=sorted(set(int(r[0]) for r in rows))
print('lines:',len(lines)); print('cipher signs:',len(rows))
print('by class:',', '.join(f"{k} {c[k]}" for k in ('letter','double','word','null','lost')))
text=c['letter']+c['double']+c['word']
print('signs that carry text:',text+c['lost'],'; read:',text,f"({100*text/(text+c['lost']):.1f}%)",'; lost in the hole:',c['lost'])
tc=collections.Counter(t[2] for t in tab); print('sign forms in the table:',len(tab),'(',', '.join(f"{k} {tc[k]}" for k in ('letter','double','word','null')),')')
used=collections.Counter(r[2] for r in rows if r[2]!='?')
for t in tab:
    assert int(t[5])==used[t[0]], t
    assert used[t[0]]>0, t
vals={t[0]:(t[1],t[2]) for t in tab}
for r in rows:
    if r[2]=='?': continue
    v,cl=vals[r[2]]; assert cl==r[4] and (r[3]==('' if cl=='null' else v)), r
letters=collections.Counter(vals[r[2]][0] for r in rows if r[4]=='letter')
print('letters of the alphabet used:',len(letters),''.join(sorted(letters)))
print('forms used once:',sum(1 for t in tab if int(t[5])==1))
by_pos=collections.Counter()
for r in rows:
    if r[4]=='null': by_pos['first two places of a line' if int(r[1])<=3 and all(x[4]=='null' for x in rows if x[0]==r[0] and int(x[1])<int(r[1])) else 'elsewhere']+=1
print('nulls at the head of a line (unbroken run from the first sign):',by_pos['first two places of a line'],'; elsewhere:',by_pos['elsewhere'])
assert len(rows)==258 and c['letter']==218 and c['double']==10 and c['word']==5 and c['null']==24 and c['lost']==1
print('all checks passed')
