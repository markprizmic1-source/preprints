"""Compare the first transcription (E.txt, F_v1.txt) with the blind second one (B.txt), letter value by letter value."""
import re,difflib
V={'S/':'a','8/':'g','X\\':'a','ff-':'a','40':'b','m_':'b','f~':'b','ny':'c','ooo':'c','an':'d','g':'d','#p':'d','13':'e','17':'e','=':'e','///':'f','1c':'f','5L':'f','o':'g','16':'h','c(':'h','Y':'i','uq':'i','phi/':'i','tri':'l','oo-':'l','w_':'l','12':'m','xoo':'m','SS':'m','10':'n','r':'n','3':'n','HH':'o','th':'o','o+':'o','H2':'p','7':'p','o=':'p','4t':'q','6':'q','sq.':'q','o^+':'r','sq':'r','phi@':'r','mo':'s','n,':'s','a-':'s','m,':'s',':.':'t','oo':'t','sl':'t','X':'u','T':'u','+=':'u','p|':'x','-o':'y','q=':'y','14=':'z','3z':'z'}
C={'200':'je','201':'il','203':'luy','204':'les','205':'la','206':'le','208':'de','209':'du','210':'des','211':'que','212':'qui','213':"quil",'214':'quelque','216':'quel','217':'pour','218':'par','219':'plus','220':'comme','221':'ce','230':'vous','45':'anglois','55':'roy','59':'prince','100':'royaume','dd':'elizabeth','4X':'Jroydescosse','viij':'escosse','vij':'angleterre'}
unk={}
def dec(toks):
    o=[]
    for t in toks:
        q=t.rstrip('?')
        if q.startswith('{') or q=='[clear]' : o.append(('|' if q=='[clear]' else '*',t)); continue
        if q in V:o.append((V[q],t))
        elif q in C:o.append((C[q],t))
        else: unk[q]=unk.get(q,0)+1;o.append(('#',t))
    return o
L={}
for l in open('B.txt',encoding='utf8'):
    m=re.match(r'(P\d) (\d+): ?(.*)',l.strip())
    if m: L[m[1],int(m[2])]=re.findall(r'\{[^}]*\}\??|\S+',m[3])
M=''
sg={l.split('\t')[0]:l.split('\t')[1] for l in open(M+'signs.tsv',encoding='utf8') if l.strip() and l[:2]!='# '}
cd={l.split('\t')[0]:l.split('\t')[1] for l in open(M+'codes.tsv',encoding='utf8') if l.strip() and l[0]!='#'}
cv={'[216]':'quel','[eliz]':'elizabeth','[esc]':'J','[XX]':'uu'}
def mine(f):
    o=[]
    for l in open(M+f,encoding='utf8'):
        if l[:2]=='# ':continue
        for t in re.findall(r'\[[^\]]*\]|.',l.rstrip('\n')):
            if t in ' -!':continue
            if t[0]=='[':
                v=cd[t[1:-1]].lower().replace("'",""); v=cv.get(t,v); o.append('['+v+']')
            else:o.append(sg.get(t,'?'))
    return o
def blind(ps):
    o=[]
    for (p,n),v in L.items():
        if p in ps:
            for a,t in dec(v):
                if t.rstrip('?')=='[clear]':continue
                if a=='Jroydescosse':a='J'
                if t.rstrip('?') in ('dd',) or re.match(r'\d{3}|45|55|59',t):a='['+a+']'
                if a=='*' : a='?'
                o.append(a)
    return o
A=mine('E.txt');B=blind(['P1','P2','P3'])
# worked example lines are not blind: cut mine before 'sseportdu'
s=''.join(x if len(x)==1 else '#' for x in A); i=s.index('sseportdu'); A=A[i:]
T=[0,0,0,0]
for n,X,Y in (('E',A,B),('F',mine('F_v1.txt'),blind(['P4','P5','P6']))):
    sm=difflib.SequenceMatcher(None,X,Y,autojunk=False);eq=q=su=ins=0
    for t,a,b,c,d in sm.get_opcodes():
        if t=='equal': eq+=b-a;continue
        x=[i for i in X[a:b] if i not in('?','[?]')];y=[i for i in Y[c:d] if '?' not in i]
        if x and y: su+=max(len(x),len(y))
        elif x or y:
            if x and len(Y[c:d]): q+=len(x)
            else: ins+=len(x)+len(y)
    for i,x in enumerate((eq,su,ins,q)): T[i]+=x
    print(n,'blind signs',len(Y),'equal',eq,'different value',su,'blind undetermined',q,'only in one',ins,'%.1f'%(100*eq/(eq+su+ins)))

print('both: same %d, different %d, only in one %d, not made out in B %d; agreement %.1f%%'%(*T,100*T[0]/sum(T[:3])))
