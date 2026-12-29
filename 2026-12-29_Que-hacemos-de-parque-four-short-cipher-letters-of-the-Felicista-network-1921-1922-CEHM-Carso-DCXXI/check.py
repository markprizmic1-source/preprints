"""Recount for four short cipher letters of the Felicista network, 1921-1922 (CEHM-Carso DCXXI).
Keys: key_felicista1922.tsv (CypherSolver targets/felicista1922, C. Vander Galien) and key_E.tsv (Clave E, targets/servin1923)."""
import csv,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def load(f,ci,vi): return {l.split('\t')[ci]:l.rstrip('\n').split('\t')[vi] for l in open(f,encoding='utf8') if l[0].isdigit()}
K={'felic':load('key_felicista1922.tsv',0,1),'E':load('key_E.tsv',0,1)}
runs=[];cur=None
for l in open('transcription.txt',encoding='utf8'):
    l=l.strip()
    if not l: continue
    if l.startswith('@'): cur,kn=l[1:].split(); continue
    runs.append((cur,kn,l.rsplit(': ',1)[1]))
R=list(csv.DictReader(open('readings.tsv',encoding='utf8'),delimiter='\t'))
ok=0
for (s,kn,r),x in zip(runs,R):
    sep='-' if kn=='E' else '.'
    o=''.join(K[kn].get(t,f'<{t}>') for w in r.split() for t in w.split(sep))
    ok+= (o==x['key_output'] and s==x['shelfmark'])
print(f'{len(runs)} runs; {ok} agree with readings.tsv')
from collections import Counter,OrderedDict
C=OrderedDict()
for x in R: C.setdefault(x['shelfmark'],Counter())[x['status']]+=1
for s,c in C.items(): print(s,dict(c))
