"""Decode E.txt and F.txt with signs.tsv and codes.tsv alone; compare with the printed reading (reading_E.txt, reading_F.txt). Run in this folder."""
import re,difflib,unicodedata
sg={l.split('\t')[0]:l.split('\t')[1] for l in open('signs.tsv',encoding='utf8') if l.strip() and l[:2]!='# '}
cd={l.split('\t')[0]:l.split('\t')[1] for l in open('codes.tsv',encoding='utf8') if l.strip() and l[0]!='#'}
def dec(line):
    o='';n=c=0
    for t in re.findall(r'\[[^\]]*\]|.',line):
        if t in ' -!?': continue
        if t[0]=='[': v=cd[t[1:-1]];c+=1;o+='' if v=='?' else v
        else: o+=sg[t];n+=1
    return o,n,c
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('v','u').replace('j','i')
    return re.sub('[^a-z]','',s)
T=[0]*5
for f in 'EF':
    d='';n=c=0
    for l in open(f+'.txt',encoding='utf8'):
        if l[:2]=='# ': continue
        o,a,b=dec(l.rstrip('\n'));d+=norm(o);n+=a;c+=b
    r=open(f'reading_{f}.txt',encoding='utf8').read(); r=norm(re.sub(r'\[[^\]]*\]','',r))
    m=sum(x.size for x in difflib.SequenceMatcher(None,d,r,autojunk=False).get_matching_blocks())
    print(f'letter {f}: {n} letter signs, {c} code words; decoded {len(d)} letters; reading {len(r)}; agree {m} = {100*m/len(d):.1f}% of decoded')
    for i,x in enumerate((n,c,len(d),len(r),m)): T[i]+=x
print(f'both: {T[0]} letter signs + {T[1]} code words = {T[0]+T[1]}; {T[4]} of {T[2]} decoded letters agree with the reading = {100*T[4]/T[2]:.1f}%')
