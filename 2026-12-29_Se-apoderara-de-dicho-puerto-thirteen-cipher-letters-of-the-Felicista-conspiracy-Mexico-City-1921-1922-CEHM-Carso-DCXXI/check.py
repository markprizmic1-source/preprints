"""Recount for 'Thirteen cipher letters of the Felicista conspiracy' (CEHM-Carso DCXXI).
Reads transcription.txt and the three key files, decodes every run, compares the output with
readings.tsv, counts runs and words by status, and tests the Mina key against shuffled keys.
Spanish four-letter counts: quadgrams_es.tsv (from the Quijote, accents removed)."""
import csv,re,math,random,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def key(n):
    return {l.split('\t')[0]:l.split('\t')[1] for l in open(f'key_{n}.tsv',encoding='utf8') if not l.startswith('#')}
K={n:key(n) for n in ('mina','E','lozano')}
def dec(k,run):
    return ' '.join(''.join(k.get(x,x if (x.isalpha() and x.islower()) or x=='&' else f'<{x}>') for x in w.split('-') if x) for w in re.split(r'[ /]+',run))
runs=[];cur=kn=None
for l in open('transcription.txt',encoding='utf8'):
    l=l.strip()
    if l.startswith('@'): cur,kn=l[1:].split(); continue
    if not l or l[0]=='#': continue
    runs.append((cur,kn,l.rsplit(': ',1)[1]))
R=list(csv.DictReader(open('readings.tsv',encoding='utf8'),delimiter='\t'))
assert len(R)==len(runs),(len(R),len(runs))
bad=0
for (s,kn,run),r in zip(runs,R):
    out=dec(K[kn],run)
    if s!=r['shelfmark'] or out!=r['key_output'] or run!=r['cipher']: bad+=1; print('MISMATCH',s,run,out,r['key_output'])
print(f'{len(runs)} runs decoded; {len(runs)-bad} agree with readings.tsv')
by=collections.OrderedDict()
for r in R:
    c=by.setdefault(r['shelfmark'],collections.Counter()); c['runs']+=1; c[r['status']]+=1; c['words']+=len(r['reading'].split())
    if r['status']=='read': c['words_read']+=len(r['reading'].split())
T=collections.Counter()
print('shelfmark\truns\tread\temended\thole\tshare_read_or_emended')
for s,c in by.items():
    T.update(c); print(f"{s}\t{c['runs']}\t{c['read']}\t{c['emended']}\t{c['hole']}\t{(c['read']+c['emended'])/c['runs']:.3f}")
print(f"TOTAL\t{T['runs']}\t{T['read']}\t{T['emended']}\t{T['hole']}\t{(T['read']+T['emended'])/T['runs']:.3f}  words in readings: {T['words']}")
Q={};N=0
for l in open('quadgrams_es.tsv'):
    a,b=l.split('\t'); Q[a]=int(b); N+=int(b)
floor=math.log10(0.01/N)
def score(k,rs):
    t=re.sub('[^a-zñ]','',''.join(dec(k,x) for x in rs))
    return sum(math.log10(Q[t[i:i+4]]/N) if t[i:i+4] in Q else floor for i in range(len(t)-3))/max(1,len(t)-3)
mr=[run for s,kn,run in runs if kn=='mina']
real=score(K['mina'],mr)
random.seed(1); signs=list(K['mina']); vals=[K['mina'][s] for s in signs]; sc=[]
for _ in range(1000):
    random.shuffle(vals); sc.append(score(dict(zip(signs,vals)),mr))
print(f'Mina key on {len(mr)} runs: score {real:.3f}; 1000 shuffled keys: best {max(sc):.3f}, mean {sum(sc)/len(sc):.3f}; {sum(x>=real for x in sc)} reach it')
