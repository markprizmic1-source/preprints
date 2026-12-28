import gzip,numpy as np
T='/root/w/cs/targets/'
ru='абвгдежзиклмнопрстуфхцчшщыьэюя'
raw=np.frombuffer(gzip.decompress(open(T+'swet1921/dvp.u32.gz','rb').read()),dtype='<u4')
def lm(raw,n):
    h=raw[:n].astype(np.int64);start=n;p=(h+50/n)/(h.sum()+50);P=p
    for j,w in ((2,50),(3,25),(4,12)):
        old=h;h=raw[start:start+n**j].astype(np.int64);start+=len(h)
        P=(h+w*np.tile(P,n))/np.repeat(old+w,n)
    return p,np.log(P).reshape(n,n,n,n)
def mk(alpha,raw,key,cont,out,fold):
    n=len(alpha);p,L4=lm(raw,n)
    G=np.zeros((n+1,)*4,np.float32)
    L3=np.log((np.exp(L4)*p[:,None,None,None]).sum(0));L2=np.log((np.exp(L3)*p[:,None,None]).sum(0))
    G[:n,:n,:n,:n]=L4;G[n,:n,:n,:n]=L3;G[:,n,:n,:n]=L2;G[:,:,n,:n]=np.log(p)
    KC=np.full((100,4),-1,np.int32)
    for i in range(100): KC[i,0]=-9
    for ln in open(key,encoding='utf8'):
        q=ln.rstrip('\n').split('\t')
        if q[0]=='pair' or len(q)<2 or not q[0].isdigit(): continue
        t=fold(q[1]);i=int(q[0]);t=[alpha.index(c) for c in t if c in alpha]
        if t: KC[i,:]=-1;KC[i,:len(t)]=t[:4]
    c=np.ones(100)*2
    for ln in list(open(cont))[1:]:
        a,b,k=ln.split('\t');c[int(a)]+=int(k)
    u=np.log(c/c.sum()*100).astype(np.float32)
    pu=np.zeros(100,np.float32);lp=np.log(p)
    for i in range(100): pu[i]=sum(lp[x] for x in KC[i] if x>=0)
    with open(out,'wb') as f:
        np.array([n],np.int32).tofile(f);KC.tofile(f);u.tofile(f);pu.tofile(f);G.tofile(f)
    print(out,n,(KC[:,0]==-9).sum(),u.min(),u.max())
mk(ru,raw,T+'swet1921/key.tsv',T+'swet1921/contacts.tsv','ru.bin',lambda s:s.lower().replace('ё','е').replace('й','и').replace('ъ','ь'))
