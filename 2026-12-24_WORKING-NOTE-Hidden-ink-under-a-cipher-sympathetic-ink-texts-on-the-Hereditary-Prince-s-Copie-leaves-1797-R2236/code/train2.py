import pickle,numpy as np,torch,cv2,time,sys
from model import *
torch.set_num_threads(2); rng=np.random.default_rng(1)
cl,ns,nu,mk,names=pickle.load(open('set2.pkl','rb'))
val=[k for k,n in enumerate(names) if n==345]; trn=[k for k in range(len(cl)) if k not in val]
P=160
def crop(a,S):
    y=rng.integers(0,max(1,a.shape[0]-S)); x=rng.integers(0,max(1,a.shape[1]-S)); return y,x
def samp(ids,A=None,fixed=False,kind=None):
    h,t,amp=cl[rng.choice(ids)]
    sc=1.0 if fixed else rng.uniform(.74,1.15); S=int(P/sc)+4
    y,x=crop(h,S); a=h[y:y+S,x:x+S].astype(np.float32); b=t[y:y+S,x:x+S].astype(np.float32)/255
    ang=0 if fixed else rng.uniform(-2.5,2.5); shx=0 if fixed else rng.uniform(-.12,.12)
    M=cv2.getRotationMatrix2D((S/2,S/2),ang,sc); M[0,1]+=shx; M[0,2]+=(P-S)/2-shx*S/2; M[1,2]+=(P-S)/2
    a=cv2.warpAffine(a,M,(P,P),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); b=cv2.warpAffine(b,M,(P,P),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    m=np.zeros((P,P),np.float32); kind=kind or ('num' if rng.random()<.45 else 'blank')
    if kind=='num':
        q,qm=nu[rng.integers(len(nu))]; s2=1.0 if fixed else rng.uniform(.9,1.5); S2=int(P/s2)+2; yy,xx=crop(q,S2)
        nn_=cv2.resize(q[yy:yy+S2,xx:xx+S2].astype(np.float32),(P,P),interpolation=cv2.INTER_LINEAR)*1.25
        m=(cv2.resize(qm[yy:yy+S2,xx:xx+S2].astype(np.float32),(P,P),interpolation=cv2.INTER_LINEAR)>.3).astype(np.float32)
    else:
        n=ns[rng.integers(len(ns))]; yy,xx=crop(n,P); nn_=n[yy:yy+P,xx:xx+P].astype(np.float32)
        if rng.random()<.2:
            q=mk[rng.integers(len(mk))]; yy,xx=crop(q,P); m=q[yy:yy+P,xx:xx+P].astype(np.float32)
    nn_=nn_*rng.uniform(.8,1.25)
    A=np.exp(rng.uniform(np.log(3.0),np.log(13))) if A is None else A
    f=cv2.resize(rng.uniform(.5,1.3,(4,6)).astype(np.float32),(P,P),interpolation=cv2.INTER_CUBIC)
    xin=a*(A/amp)*f+nn_
    if not fixed and rng.random()<.07: xin=nn_.copy(); b=b*0
    xin=xin*(1-m)
    sd=max(1.5,np.abs(xin).mean()*1.2533+.3)
    return np.stack([np.clip(xin/sd,-6,8),m]),b[None]
def batch(ids,n,**k):
    r=[samp(ids,**k) for _ in range(n)]; return torch.from_numpy(np.stack([a for a,_ in r])).float(),torch.from_numpy(np.stack([b for _,b in r])).float()
net=U(); net.load_state_dict(torch.load('a2.pt')); net=net.to(memory_format=torch.channels_last)
T=float(sys.argv[1]); opt=torch.optim.AdamW(net.parameters(),2e-3,weight_decay=1e-3); t0=time.time(); it=0; hist=[]
vb=[batch(val,24,A=A,fixed=True,kind=k) for A,k in ((4.5,'blank'),(7,'blank'),(7,'num'))]
ema={k:v.clone() for k,v in net.state_dict().items()}
while True:
    el=time.time()-t0
    if el>T: break
    fr=el/T; lr=1.8e-3*min(1,it/80+.05)*(0.5*(1+np.cos(np.pi*fr))*0.98+0.02)
    for g in opt.param_groups: g['lr']=lr
    x,y=batch(trn,10); x=x.to(memory_format=torch.channels_last)
    p=net(x); l=F.binary_cross_entropy_with_logits(p,y); q=torch.sigmoid(p); dice=1-(2*(q*y).sum()+1)/((q**2).sum()+(y**2).sum()+1); L=l+.3*dice
    opt.zero_grad(set_to_none=True); L.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),1.); opt.step(); hist.append(l.item()); it+=1
    with torch.no_grad():
        for k,v in net.state_dict().items():
            if v.dtype.is_floating_point: ema[k].mul_(.995).add_(v,alpha=.005)
            else: ema[k]=v.clone()
    if it%200==0:
        bk={k:v.clone() for k,v in net.state_dict().items()}; net.load_state_dict(ema); net.eval()
        with torch.no_grad(): s=' '.join('%.4f'%F.binary_cross_entropy_with_logits(net(a),b).item() for a,b in vb)
        torch.save(net.state_dict(),'b.pt'); net.load_state_dict(bk); net.train()
        print(it,'%.0fs'%el,'train %.4f'%np.mean(hist[-200:]),'val(4.5b,7b,7num)',s,flush=True)
net.load_state_dict(ema); torch.save(net.state_dict(),'b.pt'); print('done',it,flush=True)
