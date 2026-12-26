"""Recount the agreement figures of paper.md from sign_readings.tsv (Python 3, no packages)."""
import csv,re,collections,os
R=list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sign_readings.tsv')),delimiter='\t',quoting=csv.QUOTE_NONE))
LONG={'jo','mr','mrs','bro','16','j','fitz','kels'}
def norm(r):
    r=re.sub(r'\(h-a-v\)|\(b-e-n\)','',r).lower(); r=r.split('/')[0].strip(' ().?')
    r=re.sub(r'\(.*?\)','',r).strip(' .?'); r=r.split(' or ')[0].strip()
    if r.startswith('ke'): r='kels'
    if r=='bro[ther]': r='bro'
    return None if r in('','-','–') or '[' in r else r
def near(L,x,used):
    k=[(abs(int(j['x'])-x),a) for a,j in enumerate(L) if a not in used]
    if k and min(k)[0]<=45: used.add(min(k)[1]); return L[min(k)[1]]
tot=collections.Counter()
for leaf in('front','back'):
    t=collections.Counter()
    for ln in dict.fromkeys(r['line'] for r in R if r['leaf']==leaf):
        s=[[r for r in R if r['leaf']==leaf and r['line']==ln and r['reading_no']==k] for k in '123']
        u1,u2=set(),set()
        for i in s[2]:
            tr=[i,near(s[0],int(i['x']),u1),near(s[1],int(i['x']),u2)]
            w=[norm(q['value']) if q and q['status']!='unread' else None for q in tr]
            f=[bool(q) and q['status']=='firm' for q in tr]
            c=collections.Counter(x for x in w if x); t['signs']+=1
            if c and c.most_common(1)[0][1]>=2:
                m=c.most_common(1)[0][0]; t['two agree']+=1
                if sum(a==m and b for a,b in zip(w,f))>=2: t['two firm']+=1; t['longhand or figures']+=m in LONG
    print(leaf,dict(t)); tot+=t
print('both',dict(tot)); print('two firm %.0f%%, two agree %.0f%%'%(100*tot['two firm']/tot['signs'],100*tot['two agree']/tot['signs']))
