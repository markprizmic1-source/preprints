"""Recounts every figure in the note (version 2) that can be recounted from the files in this folder. Run: python3 check.py
Signs: [..] = one unread word; ? after a word = doubtful; everything else = certain."""
import os,re,csv,random,difflib,unicodedata,collections
here=os.path.dirname(os.path.abspath(__file__)); P=lambda *a: os.path.join(here,*a)
def lines(f):
    for l in open(f,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        yield l.rstrip()
def words(f):
    for l in lines(f):
        for w in l.split()[1:]:
            if not w.startswith('[..]') and re.fullmatch(r'[—\-–.,;:!?&c]*',w) and w not in ('&','&c.'): continue   # punctuation alone
            yield w
st=lambda w:'unread' if w.startswith('[..]') else 'doubtful' if '?' in w else 'certain'
deac=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')

print('1. Words by page (transcriptions/)')
T={'A':['A1_scan264','A2_scan265','A3_scan272','A4_scan273'],'B':['B1_scan269','B2_scan270left','B3_scan270right','B4_scan271'],'C':['C1_scan089','C2_scan090','C3_scan085']}
tot=collections.Counter()
for k,fs in T.items():
    s=collections.Counter()
    for f in fs:
        c=collections.Counter(st(w) for w in words(P('transcriptions',f+'.txt'))); s+=c; n=sum(c.values()); print(f"   {f:16s} certain {c['certain']:4d}  doubtful {c['doubtful']:3d}  unread {c['unread']:3d}  total {n:4d}  read {100*c['certain']/n:4.1f}%")
    n=sum(s.values()); tot+=s; print(f"   TEXT {k}           certain {s['certain']:4d}  doubtful {s['doubtful']:3d}  unread {s['unread']:3d}  total {n:4d}  read {100*s['certain']/n:4.1f}%")
n=sum(tot.values()); print(f"   ALL              certain {tot['certain']} ({100*tot['certain']/n:.1f}%)  doubtful {tot['doubtful']} ({100*tot['doubtful']/n:.1f}%)  unread {tot['unread']} ({100*tot['unread']/n:.1f}%)  total {n}")
u=lambda f,a,b: sum(w.startswith('[..]') for l in lines(P('transcriptions',f+'.txt')) if l.split()[0].isdigit() and a<=int(l.split()[0])<=b for w in l.split())
x=[u('A1_scan264',1,5),u('A2_scan265',1,7),u('B4_scan271',1,9)]; print('   unread words in the first lines of scans 264 (1-5), 265 (1-7), 271 (1-9):',x,'=',sum(x))

print('2. First and second reading of texts A and B')
C=collections.Counter(); m=lambda w: '~' if st(w)=='unread' else re.sub(r"[?.,;:!]",'',deac(w))
for f in T['A']+T['B']:
    a,b=list(words(P('first_reading',f+'.txt'))),list(words(P('transcriptions',f+'.txt')))
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[m(w) for w in a],[m(w) for w in b],autojunk=False).get_opcodes():
        for d,i in enumerate(range(i1,i2)):
            if st(a[i])=='certain': C['now doubtful' if t=='equal' and st(b[j1+d])=='doubtful' else 'stood' if t=='equal' else 'changed']+=1
print('   certain words of the first reading:',sum(C.values()),dict(C))

print('3. Test pages against Wilhelmina\'s clear copies (tests/)')
def nz(s): return [re.sub(r'(.)\1',r'\1',x) for x in re.findall(r'[a-z0-9]+',deac(s).replace('&','et'))]   # doubled letters levelled
def reading(f,marked):
    s='\n'.join(re.sub(r'^\S+\s+','',l) if marked else l for l in lines(f)); s=re.sub(r'-(\??)\n',r'\1',s); return [(x,'?' in w) for w in s.split() if not w.startswith('[..]') for x in nz(w)]
def score(r,copy):
    a=[w for w,_ in r]; b=nz(re.sub(r'-\s*\n\s*','',open(copy,encoding='utf8').read())); o=['different']*len(a)
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        for i in range(i1,i2):
            if op=='equal': o[i]='same'
            elif len(a[i])>2 and max((difflib.SequenceMatcher(None,a[i],b[j]).ratio() for j in range(max(0,j1-2),min(len(b),j2+2))),default=0)>=.75: o[i]='spelling'
    return {q:collections.Counter(x for (w,d),x in zip(r,o) if d==q) for q in (False,True)}
tests=[('261 (17 March), faded','reading_scan261_faded.txt','copy_scan258.txt',1),('304 (2 May), faded','reading_scan304_faded.txt','copy_scan302.txt',1),('307 (6 May)','reading_scan307.txt','copy_scan309.txt',0),('289 (21 April)','reading_scan289.txt','copy_scans286-287.txt',0),('301 (29 April)','reading_scan301.txt','copy_scans297-298.txt',0)]
for name,r,c,mk in tests:
    s=score(reading(P('tests',r),mk),P('tests',c)); f=s[False]; n=sum(f.values()); d=s[True]
    print(f"   {name:22s} certain {n:3d}: same {f['same']} ({100*f['same']/n:.0f}%), other spelling {f['spelling']}, different {f['different']}"+(f" | doubtful {sum(d.values())}: same {d['same']}, other form {d['spelling']}, different {d['different']}" if mk else ''))
for r,c in (('reading_scan261_faded.txt','copy_scan302.txt'),('reading_scan261_faded.txt','copy_scans286-287.txt'),('reading_scan304_faded.txt','copy_scan258.txt'),('reading_scan304_faded.txt','copy_scans286-287.txt')):
    f=score(reading(P('tests',r),1),P('tests',c))[False]; n=sum(f.values()); print(f"   chance: {r} against {c}: {f['same']} of {n} = {100*f['same']/n:.0f}%")

print('4. The "confirmed" words of version 1 (4+ letters, spelled in full) looked for in the new reading')
G={'89':'C1_scan089','269':'B1_scan269','270 (right)':'B3_scan270right','272':'A3_scan272','264':'A1_scan264'}
def page(k): return [[re.sub(r"[^a-z]",'',deac(w)) for w in l.split()[1:] if not w.startswith('[..]')] for l in lines(P('transcriptions',G[k]+'.txt'))]
rows=list(csv.DictReader(open(P('tests','version1_confirmed_words.tsv'),encoding='utf8'),delimiter='\t')); last=collections.defaultdict(int)
for r in rows: last[r['scan']]=max(last[r['scan']],int(r['strip_line']))
random.seed(1); hit=n=ch=0; miss=[]
def best(w,L,pos): return max((difflib.SequenceMatcher(None,w,x).ratio() for i,l in enumerate(L) for x in l if abs(i-pos)<=6),default=0)
for r in rows:
    v=[re.sub(r'^[A-C]:','',x.strip()) for x in r['readings'].split('|')]; full=[x for x in v if '[' not in x]
    if not full: continue
    w=re.sub(r"[^a-z]",'',deac(max(full,key=len)))
    if len(w)<4: continue
    n+=1; pos=int(r['strip_line'])/max(1,last[r['scan']])
    L=page(r['scan']); ok=best(w,L,pos*(len(L)-1))>=.8; hit+=ok; miss+=[] if ok else [w]
    o=random.choice([k for k in G if k!=r['scan']]); L=page(o); ch+=best(w,L,pos*(len(L)-1))>=.8
print(f'   {hit} of {n} recur at about the same place (loose match); on a wrong page {ch}. Not found: {", ".join(miss)}')
