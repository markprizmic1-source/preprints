import json,glob,re,unicodedata,collections,math,sys,csv,html
YEAR=sys.argv[1] if len(sys.argv)>1 else '1900'
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if 'a'<=c<='z' or c in " \n.,;:!?'-0123456789")
R={}
for f in glob.glob('out/*.jsonl'):
    for l in open(f):
        r=json.loads(l);R[r['id']]=r
HEAD=re.compile(r"petite\s+corr?espondance",re.I)
END=re.compile(r"\n[^\n]{0,12}(BOURSE|HALLES|MARCH[EÉ]S?|RENSEIGNEMENTS|COURS |OFFICIERS|Programme|SPECTACLES|TH[EÉ]ATRES|ALIMENTAIRES|OFFRES|DEMANDES|MARIAGES|FONDS |LOCATIONS|DIVERS\b|AVIS DIVERS|COMMERCE|INSTITUTIONS|CAPITAUX|ANNONCES|Valeurs|Le G[eé]rant)")
def col(t):
    best=None
    for m in HEAD.finditer(t):
        if not m.group(0)[:7].isupper() and 'Divers' in t[m.end():m.end()+12]: continue
        seg=t[m.end():m.end()+14000]; e=END.search(seg,200); seg=seg[:e.start()] if e else seg[:9000]
        ab=len(re.findall(r'\b[a-zà-ü]{1,4}\.',seg))
        if best is None or ab>best[0]: best=(ab,m.end(),seg)
    return best and best[1:]
tri=collections.Counter();bi=collections.Counter();voc=collections.Counter()
for k,r in enumerate(R.values()):
    if k%4: continue
    s=fold(r['text'][5000:90000])
    for w in re.findall('[a-z]+',s):
        voc[w]+=1; x='^^'+w+'$'
        for i in range(2,len(x)): tri[x[i-2:i+1]]+=1;bi[x[i-2:i]]+=1
def sc(w):
    x='^^'+w+'$';return sum(math.log((tri[x[i-2:i+1]]+.5)/(bi[x[i-2:i]]+14)) for i in range(2,len(x)))
def bad(w):
    if voc[w]>=8: return -2.0-0.5*len(w)
    return -sc(w)-2.75*(len(w)+1)
