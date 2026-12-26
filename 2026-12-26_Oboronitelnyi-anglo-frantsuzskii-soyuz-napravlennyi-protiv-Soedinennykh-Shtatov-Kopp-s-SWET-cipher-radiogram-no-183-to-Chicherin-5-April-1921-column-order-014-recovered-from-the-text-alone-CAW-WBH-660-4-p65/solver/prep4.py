from swet import *
import sys
A4="абвгдежзиклмнопрстуфхцчшщыьэюя"; idx={c:i for i,c in enumerate(A4)}
def pairtab():
    out=[]
    for i in range(100):
        v=(KEY.get('%02d'%i) or '').lower().translate(str.maketrans('ёйъ','еиь'))
        v=[idx[c] for c in v if c in idx]; out.append(','.join(map(str,v)) if v else '-1')
    return ' '.join(out)
if __name__=='__main__':
    n,L,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; shuf=int(sys.argv[4]) if len(sys.argv)>4 else -1
    op,b=load(f'tr/{n}.txt')
    if shuf>=0:
        import random; random.Random(shuf).shuffle(b)
    s=stream(b)[:L]; open(out,'w').write(s+'\n'+pairtab()+'\n')
