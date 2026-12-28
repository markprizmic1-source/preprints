"""check.py for catalogue 12703 + 12704 (OCTIABR, Nikolaev to Moscow, 13 Nov 1921).
Rebuilds the decryption from transcription_12703_A.txt and key_12703.tsv, recounts the
reading in reading_12703_A.txt, and runs the two controls. Needs ru29.bin (built by lm29.py
from the CypherSolver Russian readings) only for the controls.
Strip, alphabet and markers 83..38: Tarrucks, CypherSolver issue #4516 (catalogue 12236)."""
import re,sys,random,collections,array,statistics
A29='абвгдежзиклмнопрстуфхцчшщюяыь'
def key(fn='key_12703.tsv'):
    strip=None; SH={}
    for ln in open(fn,encoding='utf-8'):
        if ln.startswith('#'): continue
        p=ln.rstrip('\n').split('\t')
        if p[0]=='strip': strip=[int(x) for x in p[1].split()]
        elif p[0].isdigit(): SH[int(p[0])]=int(p[1])
    return strip,SH
def tokens(fn='transcription_12703_C.txt'):
    lines={};order=[]
    for ln in open(fn,encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        t,rest=ln.split(None,1); lines[t]=rest.split(); order.append(t)
    out=[]
    def emit(t):
        for x in lines[t]:
            if x=='APPENDIX':
                for a in [o for o in order if o[0]=='X']: emit(a)
            else: out.append(x)
    for t in order:
        if t[0] in 'LP': emit(t)
    return out
def decrypt(toks,strip,SH):
    sidx={v:i for i,v in enumerate(strip)}; cur=None; out=[]; n_letters=n_mark=0
    for t in toks:
        if re.fullmatch(r'\d{6}',t):
            for i in (0,2,4):
                x=int(t[i:i+2])
                if x in sidx:
                    out.append(A29[(sidx[x]+cur)%29] if cur is not None else '?'); n_letters+=1
                else:
                    cur=SH.get(x); out.append('/'); n_mark+=1
        else: out.append({'STOP':' . ','COMMA':' , ','PARENTHESIS':' () '}.get(t,' # '))
    return ''.join(out),n_letters,n_mark
if __name__=='__main__':
    strip,SH=key(); toks=tokens()
    groups=[t for t in toks if re.fullmatch(r'\d{6}',t)]
    txt,nl,nm=decrypt(toks,strip,SH)
    print('groups',len(groups),'pairs',3*len(groups),'letter pairs',nl,'marker pairs',nm)
    open('decryption_12703.txt','w',encoding='utf-8').write(txt)
    c=collections.Counter(l.split()[0] for l in open('reading_12703_D.txt',encoding='utf-8') if l.strip() and not l.startswith('#'))
    print('words: exact %d holes %d total %d share %.1f%%'%(c['E'],c['H'],c['E']+c['H'],100*c['E']/(c['E']+c['H'])))

def controls(toks,strip,SH,model='ru29.bin',n=200,seed=1):
    tab=array.array('f'); tab.frombytes(open(model,'rb').read()); A=29
    def score(toks,strip):
        sidx={v:i for i,v in enumerate(strip)}; cur=None; ctx=[]; t=0; k=0
        for x in toks:
            if not re.fullmatch(r'\d{6}',x): ctx=[]; continue
            for i in (0,2,4):
                p=int(x[i:i+2])
                if p in sidx:
                    if cur is None: ctx=[]; continue
                    ctx.append((sidx[p]+cur)%29); k+=1
                    if len(ctx)>=4: t+=tab[((ctx[-4]*A+ctx[-3])*A+ctx[-2])*A+ctx[-1]]
                else: cur=SH.get(p)
        return t/k
    real=score(toks,strip); rnd=random.Random(seed)
    c1=[]
    for _ in range(n):
        s=strip[:]; rnd.shuffle(s); c1.append(score(toks,s))
    # shuffled ciphertext: keep the marker pattern, shuffle the letter numbers
    sset=set(strip); letters=[x[i:i+2] for x in toks if re.fullmatch(r'\d{6}',x) for i in (0,2,4) if int(x[i:i+2]) in sset]
    c2=[]
    for _ in range(n):
        L=letters[:]; rnd.shuffle(L); it=iter(L); t2=[]
        for x in toks:
            if re.fullmatch(r'\d{6}',x):
                t2.append(''.join((next(it) if int(x[i:i+2]) in sset else x[i:i+2]) for i in (0,2,4)))
            else: t2.append(x)
        c2.append(score(t2,strip))
    print('control: real %.2f | random strips mean %.2f max %.2f | shuffled text mean %.2f max %.2f'%(real,statistics.mean(c1),max(c1),statistics.mean(c2),max(c2)))
if __name__=='__main__' and '--controls' in sys.argv:
    strip,SH=key(); controls(tokens(),strip,SH)
