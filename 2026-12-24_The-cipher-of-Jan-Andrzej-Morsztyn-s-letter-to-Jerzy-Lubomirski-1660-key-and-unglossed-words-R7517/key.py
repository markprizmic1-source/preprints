import re
A="a ą b c d e ę f g h i k l m n o p q r s t u w x y z".split()
assert len(A)==26
plain={}
for s in (22,48,74):
    for i,c in enumerate(A): plain[s+i]=c
for n in range(22): plain[n]=''          # nulls
V="aeiou"
def ser(d,start,cons):
    for i,v in enumerate(V): d[start+i]=cons+v
dots={}
ser(dots,3,'b'); ser(dots,20,'c'); ser(dots,30,'d'); ser(dots,39,'k'); ser(dots,44,'kr'); ser(dots,52,'l'); ser(dots,57,'m'); ser(dots,68,'n'); ser(dots,79,'p'); ser(dots,89,'prz'); ser(dots,95,'r')
bar={}
ser(bar,6,'s'); ser(bar,19,'t'); ser(bar,36,'w'); ser(bar,48,'z'); bar[16]='sobie'
ring={25:'KRÓLOWA'}
def val(t):
    m=re.match(r'(\d\d)(["o-]?)$',t); n=int(m[1]); k=m[2]
    d={'':plain,'"':dots,'-':bar,'o':ring}[k]
    return d.get(n)
