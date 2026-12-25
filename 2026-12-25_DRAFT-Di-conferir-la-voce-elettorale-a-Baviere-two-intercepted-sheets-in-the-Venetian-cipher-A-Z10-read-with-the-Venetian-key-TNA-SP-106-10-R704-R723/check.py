#!/usr/bin/env python3
# Recounts every number quoted for R704 from r704_transcription.txt, key_z10.tsv (the published Venetian key) and r704_sense.tsv.
import collections,csv
K={r['group']:r['value'] for r in csv.DictReader(open('key_z10.tsv'),delimiter='\t')}
T=[]
for l in open('r704_transcription.txt'):
    if l[0]=='#' or not l.strip(): continue
    p=l.split()
    for t in p[1:]:
        g,_,v=t.partition('='); T.append((p[0],g,v))
n=len(T); per=collections.Counter(t[0] for t in T)
print("R704: lines",len(per),'groups',n,'distinct',len({g.rstrip('?') for _,g,_ in T}))
doubt=[t for t in T if '?' in t[1]]
print('groups whose reading is marked doubtful',len(doubt))
inkey=sum(1 for _,g,_ in T if g.rstrip('?') in K)
sure=sum(1 for _,g,_ in T if g in K)
print('groups with a value in the Z10 key',inkey,f'({inkey/n:.1%}); of them read without doubt',sure,f'({sure/n:.1%})')
unsure=sum(1 for _,g,_ in T if g.rstrip('?') in K and '?' in K[g.rstrip('?')])
print('groups whose key entry I read with doubt from the published figure',unsure)
gl=[(g.rstrip('?'),v.replace('?','').split('/')[-1]) for _,g,v in T if v and not v.startswith('~') and g.rstrip('?') in K]
norm=lambda s:s.lower().replace('v','u').replace('ff','f')
eq=sum(1 for g,v in gl if norm(v)==norm(K[g]) or norm(v)==norm(K[g])[:len(norm(v))] and len(v)>=4)
print('legible glosses of the English codebreaker',len(gl),'; equal to the Venetian key',eq,f'({eq/len(gl):.1%})')
c=collections.Counter((g,v,K[g]) for g,v in gl if not(norm(v)==norm(K[g]) or norm(v)==norm(K[g])[:len(norm(v))] and len(v)>=4))
for k,v in c.most_common(14): print('   his',k[1],'| key',k[2],'|',k[0],'x',v)
tot=0
for l in open('r704_sense.tsv'):
    if l[0]=='#': continue
    a,b=l.split(); assert int(b)<=per[a],(a,b,per[a]); tot+=int(b)
print('groups inside a phrase read with sense',tot,'of',n,f'({tot/n:.1%})')
# R723
n=inkey=d=nr=0; lines=0
for l in open('r723_transcription.txt'):
    if l[0]=='#' or not l.strip(): continue
    lines+=1
    for g in l.split()[1:]:
        if g=='=' or g.startswith('{'): continue
        n+=1
        if g=='[..]': nr+=1; continue
        if '?' in g: d+=1
        if g.rstrip('?') in K: inkey+=1
print('R723: lines',lines,'groups',n,'; with a value in the Z10 key',inkey,f'({inkey/n:.1%}); doubtful readings',d,'; lost at a torn edge',nr,'; sign not on the key sheet',n-inkey-nr)
print('R723: read without doubt',inkey-d,f'({(inkey-d)/n:.1%})')
print('both sheets: groups',len(T)+n,'; with a Z10 value',len(T)+inkey,f'({(len(T)+inkey)/(len(T)+n):.1%})','; doubtful',len(doubt)+d)
print('key table entries',len(K))
