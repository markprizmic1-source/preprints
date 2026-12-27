"""Recounts every number in the two papers on Kopp/Eiduk SALAMBO radiograms nos. 694, 696 and 717 (9-10 Dec 1920).
Usage: python3 -I check.py /path/to/cyphersolver-clone   (needs numpy; about 2 minutes)
The clone supplies (1) the Russian Wikipedia corpus used for the letter model
(targets/stomoniakov1921/ru_wiki_corpus.txt.gz) and (2) the key-10 order of CypherSolver's
Kopp no. 772 (targets/kopp1920/supplement-771-772/data/772.key), which is used here for no. 694."""
import sys,os,gzip,json,random,statistics as st,numpy as np
CS=sys.argv[1] if len(sys.argv)>1 else '../cyphersolver'
HERE=os.path.dirname(os.path.abspath(__file__))
P=lambda f:os.path.join(HERE,f)
# ---- letter model: Russian Wikipedia only, transliterated as in the telegrams, r merged with v ----
TR=dict(zip('абвгдеёжзийклмнопрстуфхцъыьэіѣѳ',['a','b','v','g','d','e','e','j','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','','y','q','e','i','e','f']));TR.update({'ч':'ch','ш':'sh','щ':'sc','ю':'iu','я':'ia'})
def build_lm():
    rng=random.Random(1);t=gzip.open(os.path.join(CS,'targets/stomoniakov1921/ru_wiki_corpus.txt.gz'),'rt').read().lower();o=[]
    for ch in t:
        if ch in TR:o.append(TR[ch])
        elif ch in '.,' and rng.random()<.25:o.append('x')
    s=''.join(o).replace('r','v')
    a=np.frombuffer(s.encode(),dtype=np.uint8).astype(int)-97
    c4=np.zeros((26,)*4);np.add.at(c4,(a[:-3],a[1:-2],a[2:-1],a[3:]),1)
    p1=c4.sum((0,1,2))+1;p1/=p1.sum()
    p4=c4+.02*c4.sum()*np.einsum('i,j,k,l->ijkl',p1,p1,p1,p1);p4/=p4.sum()
    for j in range(4):
        sh=[1]*4;sh[j]=26;p4=.9*p4+.1*p4.sum(j,keepdims=True)*p1.reshape(sh)
    p3=p4.sum(0);p2=p3.sum(0);q=p2.sum(0);l1=np.log(q);T=np.zeros((27,)*4)
    T[:26,:26,:26,:26]=np.log(p4/p4.sum(3,keepdims=True))-l1
    T[26,:26,:26,:26]=np.log(p3/p3.sum(2,keepdims=True))-l1
    T[:,26,:26,:26]=np.log(p2/p2.sum(1,keepdims=True))-l1
    return T.astype(np.float32),len(s)
LM,NLETT=build_lm()
if "--write-lm" in sys.argv: LM.tofile(P("lm_clean.bin")); print("lm_clean.bin written"); sys.exit()
def score(s):
    a=np.array([26,26,26]+[26 if c=='?' else ord(c)-97 for c in s.replace('r','v')]);return float(LM[a[:-3],a[1:-2],a[2:-1],a[3:]].mean())
# ---- SALAMBO frame: plain text written in rows of W; column order[k] is sent k-th; the first N mod W columns are one longer ----
def grid(ct,o):
    W=len(o);N=len(ct);q,r=divmod(N,W);b=['?']*N;p=0
    for c in o:
        for row in range(q+(c<r)): b[row*W+c]=ct[p];p+=1
    return ''.join(b)
AMB=[set('nu'),set('gq'),set('rz'),set('rv'),set('ec')]
def amb(a,b): return a==b or any(a in s and b in s for s in AMB)
def tape(f,L): s=''.join(open(P(f)).read().split()); return s+'?'*max(0,L-len(s)),len(s)
k68=json.load(open(P('key68.json')))['plain_column_in_sending_order']
rank=[int(x) for x in open(os.path.join(CS,'targets/kopp1920/supplement-771-772/data/772.key')).read().replace(',',' ').split()]
k10=[rank.index(i) for i in range(len(rank))]
assert k10==json.load(open(P('key10.json')))['plain_column_in_sending_order'],'key 10 differs from CypherSolver 772.key'
print(f'letter model: {NLETT} letters of Russian Wikipedia (CypherSolver stomoniakov1921 corpus)')
print('key 10 = inverse of CypherSolver kopp1920 772.key: OK')
rows=[]
for no,f,o,L,r in [('694','694_transcription.txt',k10,484,'694_reading.txt'),('717','717_transcription.txt',k68,752,'717_reading.txt'),('696','696_transcription.txt',k68,226,'696_reading.txt')]:
    s,nrec=tape(f,L);g=grid(s,o);words=open(P(r)).read().split()
    assert sum(map(len,words))==len(g),(no,sum(map(len,words)),len(g))
    C={'exact':0,'lookalike':0,'corrected':0,'unread':0};p=0;keep=tot=0
    for w in words:
        sl=g[p:p+len(w)];p+=len(w)
        for a,b in zip(sl,w):
            if a!='?' and w not in('x','xx'): tot+=1;keep+=amb(a,b)
        if w in('x','xx'): continue
        k='unread' if set(w)<={'?'} else 'exact' if sl==w else 'lookalike' if all(amb(a,b) for a,b in zip(sl,w)) else 'corrected'
        C[k]+=1;rows.append((no,w,sl,k))
    n=sum(C.values());e,a,c,u=C['exact'],C['lookalike'],C['corrected'],C['unread']
    print(f"\nno. {no}: {len(s)} cells ({nrec} received), width {len(o)}; {n} words: exact {e} ({100*e/n:.1f}%), "
          f"exact+look-alike {e+a} ({100*(e+a)/n:.1f}%), +corrected {e+a+c} ({100*(e+a+c)/n:.1f}%), unread {u}; "
          f"received letters in words kept (look-alikes counted as kept): {keep}/{tot} ({100*keep/tot:.1f}%)")
    real=score(g);rr=random.Random(1);sh=[]
    for _ in range(1000):
        q=o[:];rr.shuffle(q);sh.append(score(grid(s,q)))
    m,sd=st.mean(sh),st.stdev(sh)
    print(f"   score {real:.3f}; 1000 random orders: mean {m:.3f} sd {sd:.3f} best {max(sh):.3f}; z {(real-m)/sd:.1f}; {sum(x>=real for x in sh)}/1000 reach it")
    rl=list(s);rr=random.Random(2);ls=[]
    for _ in range(1000):
        rr.shuffle(rl);ls.append(score(grid(''.join(rl),o)))
    print(f"   1000 letter-shuffled tapes, same order: mean {st.mean(ls):.3f} best {max(ls):.3f}; z {(real-st.mean(ls))/st.stdev(ls):.1f}")
with open(P('words.tsv'),'w') as fo:
    fo.write('message\treading\tletters_from_key\tclass\n')
    for r in rows: fo.write('\t'.join(r)+'\n')
print('\nwords.tsv written')
