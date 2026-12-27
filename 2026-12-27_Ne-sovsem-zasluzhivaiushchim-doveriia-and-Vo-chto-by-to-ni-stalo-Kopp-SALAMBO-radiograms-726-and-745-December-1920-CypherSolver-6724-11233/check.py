"""Recount every number in the paper on CypherSolver catalogue 6724 (no. 726) and 11233 (no. 745).
Usage: python3 check.py [path/to/cyphersolver clone]   (the clone is needed only to build the letter model)
"""
import json,sys,os,random,collections,subprocess
import numpy as np
K=json.load(open('keys.json'))
def opts_for(m):
    k=K[m];A=open(k['A']).read().split();B=open(k['B']).read().split()
    assert len(A)==len(B),(m,len(A),len(B))
    sup={(a,b,c):d for a,b,c,d in k['sheet_supports']}
    # line/group ids from A file lines
    ids=[]
    for li,line in enumerate(open(k['A']).read().strip().split('\n'),1):
        for gi,g in enumerate(line.split(),1): ids.append((li,gi))
    O=[];differ=0;dis=0
    for (li,gi),a,b in zip(ids,A,B):
        if len(a)!=len(b): b=a;differ+=1
        for j,(x,y) in enumerate(zip(a,b),1):
            s={x,y}-{'?'} or {'?'}
            if x!=y: dis+=1
            if (li,gi,j) in sup: s=s|{sup[(li,gi,j)]}
            O.append(s)
    for p,l in sorted(k['lost_groups'],reverse=True): O[p:p]=[{'?'}]*l
    assert len(O)==k['cells'],(m,len(O))
    return O,A,differ,dis
def grid(seq,w,order):
    n=len(seq);R,e=divmod(n,w);g=[None]*n;p=0
    for c in order:
        for i in range(R+(c<e)): g[c+i*w]=seq[p];p+=1
    return g
L=None
def model(cs):
    global L
    if not os.path.exists('ru.bin'):
        subprocess.run([sys.executable,os.path.abspath('build_model.py'),os.path.abspath('ru.bin'),'NONE'],cwd=cs,check=True)
    L=np.fromfile('ru.bin',dtype='f4')
def score(t):
    a=[ord(c)-97 if 'a'<=c<='z' else -1 for c in t];s=0.0
    for i in range(len(a)-3):
        q=a[i:i+4]
        if min(q)<0: continue
        s+=L[((q[0]*26+q[1])*26+q[2])*26+q[3]]
    return s/len(t)
def count(m,G):
    k=K[m];p=0;C=collections.Counter();rows=[]
    for t in open(k['tokens']).read().split():
        if t.startswith('#'):
            n=int(t[1:]);seg=G[p:p+n];st='U';rd='?'
        else:
            n=len(t);seg=G[p:p+n];assert len(seg)==n
            st='M' if t=='x' else ('L' if all(t[i] in seg[i] for i in range(n)) else 'R');rd=t
        rows.append((st,''.join(min(s) if len(s)==1 else '['+''.join(sorted(s))+']' for s in seg),rd));C[st]+=1;p+=n
    assert p==len(G)
    with open(f'words_{m}.tsv','w') as f:
        f.write('status\treceived\treading\n')
        for r in rows: f.write('\t'.join(r)+'\n')
    return C,rows
cs=sys.argv[1] if len(sys.argv)>1 else os.environ.get('CYPHERSOLVER','')
if cs or os.path.exists('ru.bin'): model(cs)
random.seed(1920)
for m in ['726','745']:
    k=K[m];O,A,differ,dis=opts_for(m)
    G=grid(O,k['width'],k['order_zero_based'])
    nA=sum(len(a) for a in A)
    print(f"== no. {m} (catalogue {k['catalogue']}): {len(A)} groups, {nA} letters transcribed + {sum(l for _,l in k['lost_groups'])} lost = {k['cells']} cells, width {k['width']}")
    print(f"   transcriptions A/B disagree at {dis} letters; groups of unequal length (A kept): {differ}")
    C,rows=count(m,G)
    t=C['L']+C['R']+C['U']
    print(f"   words {t}: as received {C['L']} ({C['L']/t:.1%}), corrected {C['R']}, unread {C['U']}; read incl. corrected {(C['L']+C['R'])/t:.1%}")
    print(f"   letters in unread stretches: {sum(int(x[1:]) for x in open(k['tokens']).read().split() if x.startswith('#'))}")
    if L is not None:
        seqA=[min(s) for s in O]
        real=score(''.join(grid(seqA,k['width'],k['order_zero_based'])))
        ro=[score(''.join(grid(seqA,k['width'],random.sample(range(k['width']),k['width'])))) for _ in range(1000)]
        let=[c for c in seqA];sh=[]
        for _ in range(1000):
            random.shuffle(let);sh.append(score(''.join(grid(let,k['width'],k['order_zero_based']))))
        print(f"   score {real:.3f}; 1000 random orders: mean {np.mean(ro):.3f} sd {np.std(ro):.3f} max {max(ro):.3f} (z={(real-np.mean(ro))/np.std(ro):.1f}, {sum(x>=real for x in ro)}/1000 reach it); 1000 shuffled texts max {max(sh):.3f}")
    with open(f'decryption_{m}.txt','w') as f:
        d=''.join(min(s) if len(s)==1 else '['+''.join(sorted(s))+']' for s in G); f.write(d+'\n')
