"""R113: reading checked figure by figure against Lasry's S6 key (extended by CypherSolver alessandrino1568)."""
import re
K={'4':'al','8':'bc','7':'dr','6':'en','3':'fg','2':'im','5':'os','9':'pz','1':'ut'}
P={c:d for d,v in K.items() for c in v}; P['v']='1'
RAW="""5 4 1 7 4 0 7 0 9 0 1 7 6 0 2 0 9 0 2 5 0 6 5 2 2 6 4 2 0 2 6 4 4 0 2 2 4 0 9 7 6 8 6 7 6 6 1 6
8 2 5 6 0 7 5 6 0 6 7 6 4 6 7 5 0 7 2 0 1 5 4 6 7 5 0 2 4 0 2 4 7 2 0 9 5 6 0 5 4 6 1 4 0 8 7 5
8 6 0 5 0 2 0 9 7 5 9 5 7 4 2 0 4 0 3 0 1 0 2 6 0 6 5 2 6 0 7 2 0 1 0 1 0 6 6 4 0 4 1 5 3 5
7 6 4 0 5 2 3 6 5 7 0 3 2 5 4 6 4 6 7 7 6 4 0 7 5 7 2 4 0 9 5 1 7 4 0 9 7 5 9 5 6 6 7 6
A 8 0 2 4 0 8 4 5 1 6 4 4 6 5 0 7 2 0 4 0 4 0 3 7 0 8 3 7 8 3 9"""
s=RAW.replace(' ','').replace('\n','')
# word -> how it is written: letters, or a code in {}
W="""oltra {7090=quelle} tre {2090=che} io nominai in la mia precedente cioe don ernando di toledo il mar{209=che}se santa croce
{502=per} proporli a {3010=Re} in nome di {1010=N.S.} nel luogo del signor gioan andrea doria potra proponere {A8=ancora} il castelano di {4040=Milano}""".split()
i=0; out=[]
for w in W:
    txt=''
    for part in re.findall(r'\{[^}]*\}|[a-z]',w):
        while True:
            if part[0]=='{':
                code,val=part[1:-1].split('=')
                if s.startswith(code,i): i+=len(code); txt+=val; break
            elif s[i]==P[part]: i+=1; txt+=part; break
            if s[i]=='0': i+=1; continue          # null
            raise SystemExit(f'MISMATCH at {i} ({s[i:i+8]}) for {w}')
    out.append(txt)
print(' '.join(out)); print(len(W),'words; figures used',i,'of',len(s),'; left at the end:',s[i:])
