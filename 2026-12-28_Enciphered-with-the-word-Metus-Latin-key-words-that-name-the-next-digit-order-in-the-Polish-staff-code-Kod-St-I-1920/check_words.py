"""Counts and tests for changes.tsv. python3 check_words.py"""
import csv,random,collections,itertools
R=[r for r in csv.DictReader([l for l in open('changes.tsv',encoding='utf-8') if l[0]!='#'],delimiter='\t',quoting=csv.QUOTE_NONE)]
ALL=R; U=[r for r in R if r['status']=='u']; NEW=[r for r in R if r['source']=='later batches' and r['status']!='u']
FIRST=[r for r in R if r['source']!='later batches']
for name,R in (('FIRST TABLE',FIRST),('ALL',[r for r in ALL if r['status']!='u'])):
  M=[r for r in R if r['status']!='-']; O=[r for r in R if r['status']=='-']
  print('=====',name)
  print('changes of order:',len(R),'| at a repeated-digit group:',len(M),'| at another group:',len(O),[r['telegram']+' '+r['group'] for r in O])
  print('word status at repeated-digit groups:',dict(collections.Counter(r['status'] for r in M)))
  g=collections.defaultdict(list)
  for r in M: g[r['next_order']].append(r)
  print('distinct next orders:',len(g),'| used more than once:',sum(len(v)>1 for v in g.values()))
  for o,v in g.items():
      if len(v)>1: print('  ',o,[(r['telegram'],r['word'],r['word_units']) for r in v])
  F=[r for r in M if r['status']=='F']; w=collections.defaultdict(set)
  for r in F: w[r['word']].add(r['next_order'])
  print('full words:',len(F),'readings,',len(w),'different words; words with more than one order:',[k for k,v in w.items() if len(v)>1])
  def pairs(lab): return sum(lab[i]==lab[j] and F[i]['next_order']==F[j]['next_order'] for i,j in itertools.combinations(range(len(F)),2))
  same=sum(F[i]['next_order']==F[j]['next_order'] for i,j in itertools.combinations(range(len(F)),2)); L=[r['word'] for r in F]; ob=pairs(L)
  print(f'pairs of full words before the same order: {same}; same word in {ob}')
  rnd=random.Random(1920); c=collections.Counter()
  for _ in range(100000):
      x=L[:]; rnd.shuffle(x); c[pairs(x)]+=1
  print('shuffled words, 100,000 runs, number of agreeing pairs:',dict(sorted(c.items())))

print('key word but no repeated-digit group:',[(r['telegram'],r['word'],r['next_order']) for r in U])
print('===== TEST: later batches against the first table')
first=collections.defaultdict(set)
for r in FIRST:
    if r['status'] in 'FP': first[r['next_order']].add(r['word'])
print('later changes:',len(NEW)); hit=[r for r in NEW if r['next_order'] in first]
for r in hit: print('  ',r['telegram'],r['next_order'],'table:',first[r['next_order']],'found:',r['word'])
fw={w:r['next_order'] for r in FIRST if r['status']=='F' for w in [r['word']]}
print('later words already in the table with another order:',[r['word'] for r in NEW if r['word'] in fw and fw[r['word']]!=r['next_order']])

# Which words rest on the published key alone? KODST=/path/to/cyphersolver/targets/kodst1920 (optional)
import os
if os.environ.get('KODST'):
    K={r['unit']:r for r in csv.DictReader([l for l in open(os.environ['KODST']+'/key.tsv',encoding='utf-8') if l[0]!='#'],delimiter='\t',quoting=csv.QUOTE_NONE)}
    def grades(r): return {(K[u]['grade'] if u in K and K[u]['value'] else '-') for u in r['word_units'].split()}
    ab=[r for r in F if grades(r)<={'A','B'}]; abc=[r for r in F if grades(r)<={'A','B','C'} and r not in ab]
    print('full words with every unit graded A/B in the published key:',len(ab),[r['word'] for r in ab])
    print('full words needing grade C values too:',len(abc),[r['word'] for r in abc])
    print('full words needing a value of ours:',[r['word'] for r in F if r not in ab and r not in abc])
    G=collections.defaultdict(list)
    for r in ab: G[r['next_order']].append(r['telegram']+' '+r['word'])
    print('orders used twice with both words in published A/B values:',{k:v for k,v in G.items() if len(v)>1})
    ks=[]
    for d in ('kodst1920','kodst1920b'):
        ks+=[r for r in csv.DictReader([l for l in open(os.path.join(os.environ['KODST'],'..',d,'sheet_keys.tsv'),encoding='utf-8') if l[0]!='#'],delimiter='\t',quoting=csv.QUOTE_NONE)]
    first={}
    for r in ks:
        t=next(v for v in r.values() if v and len(v)==10 and v.isdigit() and len(set(v))==10); s=[v for v in r.values()][1]
        if s=='1' or r['doc'] not in first: first.setdefault(r['doc'],t)
    fo=set(first.values()); print('telegrams in the two targets:',len(first),'| different first orders:',len(fo),'| next orders of the list that are also a first order:',len(set(g)&fo),'of',len(g))
