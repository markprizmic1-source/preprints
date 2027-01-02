"""Check of George Lasry's solution on sheet 9452 (dispatch 46764, 9 October 1920).
Method, key and digit orders: ww1ciphers.com, page "Four-figure telegrams to the Polish peace delegation in Riga (1920)".
Usage: python3 check_9452_lasry.py path/to/cyphersolver/targets/kodst1920/key.tsv"""
import re,sys,random
K={}
for l in open(sys.argv[1],encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if re.fullmatch(r'\d{4}',p[0]): K[p[0]]=p[1]
s=open('sheets.txt',encoding='utf-8').read()
g=re.findall(r'(?<!\d)[\d.?]{4}(?!\d)',re.search(r'\[9452.*?\n(.*?)(?=\n\[|\Z)',s,re.S)[1])
KEY=['7579','4086','7727','6393']; ORDER='0891623547'; ADD='2587'; MAP='5476130829'
def dec(order):
    out=[]
    for i,x in enumerate(g[1:]):          # the 67xx group stands outside the cipher
        if not x.isdigit(): out.append('?'); continue
        k=KEY[(i+1)%4]
        u=''.join(MAP[(int(order[int(x[j])])-int(k[j])+int(ADD[j]))%10] for j in range(4))
        out.append(K.get(u) or '<'+u+'>')
    return out
hit=lambda t:sum(x!='?' and x[0]!='<' for x in t)
t=dec(ORDER); print('groups',len(t),'with a value in the Kod St I table',hit(t))
random.seed(1); r=[]
for _ in range(1000):
    o=list('0123456789'); random.shuffle(o); r.append(hit(dec(''.join(o))))
print('1,000 random digit orders: mean',round(sum(r)/1000,1),'highest',max(r)); print(' '.join(t))
