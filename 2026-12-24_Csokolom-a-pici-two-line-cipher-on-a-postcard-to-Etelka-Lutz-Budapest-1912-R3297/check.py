"""Recounts the signs and applies both proposed keys."""
rows=[l.rstrip('\n').split('\t') for l in open('key.tsv',encoding='utf-8')][1:]
T=[l.split() for l in open('transcription.txt',encoding='utf-8') if l.strip() and l[0]!='#']
for name,k in (('A',1),('B',2)):
    key={r[0]:r[k] for r in rows}
    print(name,' / '.join(''.join(' ' if s=='|' else key.get(s,s) for s in l) for l in T))
S=[s for l in T for s in l if s not in '|,.']
v=[s for s in S if s in 'oia']; c=[s for s in S if s not in 'oia']
print(len(S),'signs:',len(v),'vowels in clear,',len(c),'consonant signs;',len(set(c)),'different if 5b is its own sign,',len({x.replace('5b','5') for x in c}),'if it is a 5')
