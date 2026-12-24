# Recounts every number the paper gives. Usage: python3 -I check.py   (in this folder)
import re,collections,subprocess,sys
key={}
for l in open('key.tsv',encoding='utf-8'):
    if l.startswith('#'): continue
    p=l.rstrip('\n').split('\t'); key[(p[0],p[1])]=p
rows={p[1] for k,p in key.items() if k[0]=='syllable row'}; lets={p[1] for k,p in key.items() if k[0] in('letter','letter sign')}; words={p[1] for k,p in key.items() if k[0]=='word sign'}
PUN={':','.',',',';','=','==','|','|:',':|','{'}
def kind(t):
    if t.startswith('(') or t.endswith(')'): return 'struck'
    if t.endswith('*'): return 'number'
    if t in PUN: return 'punct'
    if t in lets: return 'letter'
    if t in words: return 'word'
    if re.fullmatch(r'[a-zW][1-5]',t) and t[0] in rows|{'w'}: return 'syllable'
    return 'unread'
tot=collections.Counter(); rec=None; R={}
for l in open('transcription.txt',encoding='utf-8'):
    if l.startswith('# DECODE'): rec=l.split()[2].rstrip(':'); R[rec]=collections.Counter(); R[rec+'t']=set(); continue
    if l.startswith('## '): R[rec]['pages']+=1; continue
    if l.startswith('#') or not l.strip(): continue
    p=l.split(); R[rec]['lines']+=1
    for t in p[1:]:
        d=t.endswith('?'); t=t.rstrip('?'); k=kind(t); R[rec][k]+=1; R[rec]['doubtful']+=d
        if k not in('punct','struck'): R[rec]['signs']+=1; R[rec+'t'].add(t)
out=[]
for rec in ('R2183','R2184'):
    c=R[rec]; out.append(f"{rec}: pages {c['pages']}, lines {c['lines']}, signs {c['signs']} (letters {c['letter']}, syllables {c['syllable']}, word signs {c['word']}, marked numbers {c['number']}), without a value {c['unread']}, doubtful {c['doubtful']}, sign types {len(R[rec+'t'])}, struck {c['struck']}")
    tot.update(c)
types=R['R2183t']|R['R2184t']
share=100*(tot['signs']-tot['unread'])/tot['signs']
out.append(f"both: pages {tot['pages']}, lines {tot['lines']}, signs {tot['signs']}, without a value {tot['unread']}, with a value {tot['signs']-tot['unread']} = {share:.1f}%, doubtful {tot['doubtful']}, sign types {len(types)}")
marks=sum(1 for l in open('transcription.txt') if not l.startswith('#') for t in l.split()[1:] if t.rstrip('?') in('19','20','39','40','30'))
out.append(f"end marks 19, 20, 30, 39, 40 among the signs without a value: {marks}")
out.append(f"word signs in the key: {len(words)}; new letter and syllable signs: {sum(1 for p in key.values() if p[3]=='new')}")
corr=[l for l in open('corrections.tsv') if l.strip()][1:]
out.append(f"labels corrected after the first pass: {len(corr)}; seen on the image {sum('image' in l for l in corr)}, from the sense {sum('sense' in l for l in corr)}")
for f in ('reading_R2183.txt','reading_R2184.txt'):
    body=open(f,encoding='utf-8').read().split('\n',4)[4]
    out.append(f"{f}: {len(body.split())} words, {body.count('{')} places not read, {body.count('(?)')} doubtful words")
print('\n'.join(out))
assert tot['signs']==6344 and tot['unread']==75 and tot['doubtful']==100 and tot['pages']==16, 'the numbers of the paper have changed'
