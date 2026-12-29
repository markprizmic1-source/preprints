"""Recount for 'Guadalupe Sánchez ... two cipher letters of the Orizaba Junta, April 1923' (CEHM-Carso DCXXI.8.808.2, 9.832.1).
Key: 25 letters (no k, w; ñ counted), numbered in order from a starting number A, wrapping after 25.
A = the day of the month (days above 25: the sum of the two digits). Checks every run against readings.tsv,
then scores each letter under all 25 starting numbers with Spanish four-letter counts."""
import csv,re,math,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
AL='abcdefghijlmnñopqrstuvxyz'
def key(a): return {str((a+i-1)%25+1):c for i,c in enumerate(AL)}
def dec(k,r): return ''.join(k.get(x,'?') for w in r.split() for x in w.split('-'))
runs=[];cur=None
for l in open('transcription.txt',encoding='utf8'):
    l=l.strip()
    if l.startswith('@'): cur,kn=l[1:].split(); A=int(kn[1:]); continue
    runs.append((cur,A,l.rsplit(': ',1)[1]))
R=list(csv.DictReader(open('readings.tsv',encoding='utf8'),delimiter='\t'))
ok=sum(dec(key(A),r)==x['key_output'] and s==x['shelfmark'] for (s,A,r),x in zip(runs,R))
print(f'{len(runs)} runs; {ok} agree with readings.tsv')
Q={};N=0
for l in open('quadgrams_es.tsv'):
    a,b=l.split('\t');Q[a]=int(b);N+=int(b)
fl=math.log10(0.01/N)
def sc(t): return sum(math.log10(Q[t[i:i+4]]/N) if t[i:i+4] in Q else fl for i in range(len(t)-3))/(len(t)-3)
for s,A in (('DCXXI.8.808.2',5),('DCXXI.9.832.1',8)):
    rs=[r for x,a,r in runs if x==s]; n=sum(1 for x in R if x['shelfmark']==s); rd=sum(1 for x in R if x['shelfmark']==s and x['status'] in('read','emended'))
    scores=sorted(((sc(re.sub('[^a-zñ]','',''.join(dec(key(a),r) for r in rs))),a) for a in range(1,26)),reverse=True)
    print(f'{s}: date gives A={A}; {rd}/{n} runs read; best start A={scores[0][1]} ({scores[0][0]:.3f}), next A={scores[1][1]} ({scores[1][0]:.3f})')
