"""Recounts every number in the paper on catalogue 12712 (standard library only).
Reads transcription.txt and key.json; writes decryption.txt and reading.tsv."""
import json,random
t=''.join(c for c in open('transcription.txt').read() if c.isalpha())
k=json.load(open('key.json'));o=k['plain_column_for_each_wire_block_zero_based'];w=k['width']
assert len(t)==k['letters']==260 and sorted(o)==list(range(w))
inv=[0]*w
for i,x in enumerate(o):inv[x]=i
assert inv==k['wire_block_for_each_plain_column_zero_based']
g=['']*260;p=0
for c in o:
    for r in range(c,260,w):g[r]=t[p];p+=1
raw=''.join(g)
words="dlia Lezawy x firma x Geid x predlagaet uniwersalqnye triery klassa piatq marki dwe s wentiliaciei luchshego ispolnenia tridcatq shestq tysiach dwesti awstro kron fob x Stetin x bez upakowki okolo tysiaczi trierow raznyh razmerow mojet dostawitq kratkosroczno stop telegrafiruite sroczno washe reshenie".split()
full=''.join(words).lower();assert len(full)==260,len(full)
print('raw   ',raw);print('read  ',full)
d=[i for i in range(260) if raw[i]!=full[i]];print('letters as received that agree with the reading:',260-len(d),'of 260')
i=ex=0;bad=[]
for x in words:
    if x=='x':i+=1;continue
    r=raw[i:i+len(x)];i+=len(x)
    if r==x.lower():ex+=1
    else:bad.append((r,x))
n=sum(x!='x' for x in words);print('words',n,'exact as received',ex,'corrected',len(bad));print(bad)

# Control. A fixed list of 20 common Russian three-letter strings in this transliteration, chosen before looking at the text.
BIG="sto pre pro ost ogo ova eni tel ast tor ani nos raz eto nie ego ere sti kot tsi".split()
def hits(s): return sum(s[i:i+3] in BIG for i in range(len(s)-2))
real=hits(raw)
rnd=random.Random(1921);better=0;vals=[]
for _ in range(2000):
    o2=list(range(w));rnd.shuffle(o2);g2=['']*260;p=0
    for c in o2:
        for r in range(c,260,w):g2[r]=t[p];p+=1
    v=hits(''.join(g2));vals.append(v);better+=v>=real
m=sum(vals)/len(vals);sd=(sum((v-m)**2 for v in vals)/len(vals))**.5
print(f'control: common three-letter strings, key {real}; 2000 random width-21 orders mean {m:.1f}, sd {sd:.1f}, max {max(vals)}, as good or better {better}')

# Write the grid and the word table.
open('decryption.txt','w').write('\n'.join(raw[i:i+w] for i in range(0,260,w))+'\n')
rows=['reading\treceived\tstatus'];i=0
for x in words:
    if x=='x': rows.append('x\t'+raw[i]+'\tM');i+=1;continue
    r=raw[i:i+len(x)];i+=len(x);rows.append(f"{x}\t{r}\t{'L' if r==x.lower() else 'R'}")
open('reading.tsv','w').write('\n'.join(rows)+'\n')
