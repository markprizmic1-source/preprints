import re,sys
O="abcflqrkehmgpijdvznsotux"
def d(s):
    o=''
    for t in s.split():
        n=int(t); o+= ' ' if n<=7 else {8:',',9:'.',10:'?'}[n] if n<=10 else O[(586-n)//24] if n<=586 else '['+t+'=a?]'
    return re.sub(' +',' ',o).strip()
if __name__=='__main__':
    tot=0
    for l in open(sys.argv[1]):
        if l[0]!='#': k,v=l.strip().split('|'); tot+=len(v.split()); print(k,':',d(v))
    print(tot,'groups')
