import re,collections
tr=[l.rstrip('\n').split('\t') for l in open('transcription.txt') if not l.startswith('#')]
toks=[(lab,t) for lab,b in tr for t in re.findall(r'<[^>]*>|\S+',b) if not t.startswith('<') and t not in (';',',')]
st=[l.rstrip('\n').split('\t') for l in open('status.tsv') if not l.startswith('#')]
assert [(a,b) for a,b,*_ in st]==toks, 'status file does not match transcription'
c=collections.Counter(s[2] for s in st); n=len(st)
for k in 'RPU': print(k, c[k], f'{100*c[k]/n:.1f}%')
print('groups',n,'read or probable',c['R']+c['P'],f"{100*(c['R']+c['P'])/n:.1f}%")
