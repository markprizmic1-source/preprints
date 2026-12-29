# scores a reading of letter 236 against the 1863 print. usage: score_clip.py reading [show]
import re,sys,difflib,collections
def T(s):
    s=re.sub(r'\[struck\]|\[p\d+\]|\(Q\)','',s);s=s.replace('God-given','God given').replace('be-','be').replace('semi-','semi ')
    o=[]
    for w in s.replace('\n',' ').split():
        b=re.sub(r"[^\w']",'',w).lower()
        if b or '?' in w:o.append((b or '?','U' if not b else 'T' if '?' in w else 'F'))
    return o
C=T(open('clipping_1863.txt').read().split('\n',1)[1]);S=open(sys.argv[1],encoding='utf-8').read()
a=re.search(r'(And |In )?in answer to \w+ second letter|In answer to',S,re.I);b=re.search(r'true to God and the [Rr]ight',S)
R=T(S[a.start():b.end()]);n=[x[0] for x in R]
i=n.index('in');R=R[i:];n=n[i:]
# sentence on General Howard is not in the print
h=n.index('read');e=n.index('patriot') if 'patriot' in n else 0;R=R[:h]+R[e+1:];n=[x[0] for x in R]
c=[x[0] for x in C];m=collections.Counter();D=[]
for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,n,c,autojunk=False).get_opcodes():
    if t=='equal':
        for x in R[i1:i2]:m[x[1]+'ok']+=1
    else:
        for x in R[i1:i2]:m[x[1]+'no']+=1
        D.append((' '.join(w+('?' if g=='T' else '') for w,g in R[i1:i2]),' '.join(c[j1:j2])))
print(sys.argv[1],'read',len(R),'print',len(C),dict(m),'same %.1f%% of read'%(100*sum(v for k,v in m.items() if k.endswith('ok'))/len(R)),'firm same %.1f%%'%(100*m['Fok']/(m['Fok']+m['Fno'])))
if len(sys.argv)>2:
    for d in D:print('   %-40s | %s'%d)
