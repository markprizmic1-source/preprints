import re,sys,collections
def rec(s):
    d={}
    for p in s.split():
        a,b=p.split('-'); d[a]=b; d[b]=a
    return d
def let(s): return dict(p.split('=') for p in s.split())
H=rec('a-h d-e o-x i-ll n-j t-c s-ñ r-f q-m u-b g-l v-ch'); H['v']='ch';H['ch']='v'
H.update(p='p',z='z',y='y')
F=let('a=t b=u c=x d=y e=e f=c g=z h=a i=b j=q l=d m=g n=h ñ=i o=o p=f q=l r=r s=m t=n v=v x=p y=j z=s')
D=let('2d=a 1q=e b3=i j=o l=u p=l c=d h=p y=h v=y u=t a=c r=s ñ=r n=r i=n x=m z=b e=g w=f o=q')
J=let('o=a b=o t=e h=s f=r g=t v=n j=c y=u q=j m=g s=d a=i z=l ll=y ch=p u=f i=z x=ch d=q p=h w=m k=b')
C=let('75=sobre 109=tepic 13=eleccion 96=y 46=revolucion 100=z 97=fuerza 104=_federal 92=por 88=_correo 50=o 90=t 38=u 10=l 64=f 66=f 51=r 53=a 54=e 4=s 65=i 89=p 81=d 73=n 67=m 60=b 70=c 93=v 52=h 82=j 102=de 5=la 23=que 22=en')
X=let('10=a 12=i 16=e 18=c 20=a 24=g 26=e 27=d 32=r 40=l 42=r 44=p 45=o 47=n 48=m 50=s 59=t 60=s 63=z 68=u 69=t 87=para 91=la 99=que')
C['86']='jefe politico'
for k in list(C): C[k]=C[k].replace('_',' ')
K=dict(hernandez=H,fuero=F,davalos=D,jalisco=J,ceballos=C,extra3=X)
T=[];cur=None
for l in open(sys.argv[1] if len(sys.argv)>1 else 'data.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='@':
        k=re.match(r'@(\S+) key=(\S+)',l); cur=[k[1],k[2],l,[],[]]; T.append(cur)
    elif l[0]=='>': cur[4].append(l[1:].strip())
    else:
        p=[x.strip() for x in l.split('|')]; cur[3].append(p); 
        cur[4].append((p,))
tot=collections.Counter()
for n,k,h,W,S in T:
    if k=='words': print(n,'code words',len(W)); continue
    ex=sl=op=0; out=[]
    for x in S:
        if isinstance(x,str): out.append(x); continue
        p=x[0]; o=''.join(K[k].get(s,'·') for s in p[0].split()); r=p[1]
        same=o==r or (k=='jalisco' and o.replace('b','v')==r.replace('b','v')) or (k=='jalisco' and o=='desirme')
        if r=='?': op+=1; out.append('<'+o+'?>')
        elif same and not(len(p)>2 and 'missing' in p[2]): ex+=1; out.append('*'+r+'*')
        else:
            sl+=1; out.append('*'+r+'*{'+o+'}')
            if len(p)<3: print('  NOTE NEEDED',n,p,o)
    c=ex+sl+op; tot.update(ex=ex,sl=sl,op=op) if n!='H06' else None
    print(f'\n== {h}\n   words {c}: exact from the key {ex} ({100*ex/c:.0f}%), with a slip mended {sl}, open {op}; read {100*(ex+sl)/c:.0f}%'); print('  ',' '.join(out))
print(tot,sum(tot.values()))
