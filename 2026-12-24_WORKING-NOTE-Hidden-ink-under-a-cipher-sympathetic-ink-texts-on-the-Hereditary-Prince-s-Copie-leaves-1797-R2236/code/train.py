import pickle,numpy as np,torch,cv2,time,sys
from model import *
torch.set_num_threads(2); rng=np.random.default_rng(0)
cl,ns,mk=pickle.load(open('set.pkl','rb')); 
val=[k for k in range(len(cl)) if k==6]           # hold out page 345
trn=[k for k in range(len(cl)) if k not in val]
P=160
def samp(ids,k=None,fixed=False):
    h,t,amp=cl[rng.choice(ids)]
    sc=rng.uniform(.72,1.15) if not fixed else 1.0; S=int(P/sc)+4
    y=rng.integers(0,h.shape[0]-S); x=rng.integers(0,h.shape[1]-S)
    a=h[y:y+S,x:x+S].astype(np.float32); b=t[y:y+S,x:x+S].astype(np.float32)/255
    ang=rng.uniform(-2.5,2.5); shx=rng.uniform(-.12,.12)
    M=cv2.getRotationMatrix2D((S/2,S/2),ang,sc); M[0,1]+=shx; M[0,2]+=(P-S)/2-shx*S/2; M[1,2]+=(P-S)/2
    a=cv2.warpAffine(a,M,(P,P),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); b=cv2.warpAffine(b,M,(P,P),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    n=ns[rng.integers(len(ns))]; yy=rng.integers(0,n.shape[0]-P); xx=rng.integers(0,n.shape[1]-P)
    nn_=n[yy:yy+P,xx:xx+P].astype(np.float32)*rng.uniform(.8,1.25)
    # target ink amplitude after mixing (grey levels) : pale leaves ~4..11
    A=(np.exp(rng.uniform(np.log(3.2),np.log(13))) if k is None else k)
    # ink unevenness along the line
    f=cv2.resize(rng.uniform(.55,1.25,(4,6)).astype(np.float32),(P,P),interpolation=cv2.INTER_CUBIC)
    xin=a*(A/amp)*f+nn_
    if rng.random()<.06 and not fixed: xin=nn_; b=b*0
    m=np.zeros((P,P),np.float32)
    if rng.random()<.5:
        q=mk[rng.integers(len(mk))]; yy=rng.integers(0,q.shape[0]-P); xx=rng.integers(0,q.shape[1]-P); m=q[yy:yy+P,xx:xx+P].astype(np.float32); xin=xin*(1-m)
    sd=1.4826*np.median(np.abs(xin-np.median(xin)))+.3
    return np.stack([np.clip(xin/sd,-6,8),m]),b[None]
def batch(ids,n,**k):
    r=[samp(ids,**k) for _ in range(n)]; return torch.from_numpy(np.stack([a for a,_ in r])).float(),torch.from_numpy(np.stack([b for _,b in r])).float()
net=U(); print(sum(p.numel() for p in net.parameters())/1e6,'M'); net=net.to(memory_format=torch.channels_last)
T=float(sys.argv[1]) if len(sys.argv)>1 else 60
opt=torch.optim.AdamW(net.parameters(),2e-3,weight_decay=1e-3); t0=time.time(); it=0; hist=[]
vb=[batch(val,24,k=A,fixed=True) for A in (4.5,7,10)]
while True:
    el=time.time()-t0
    if el>T: break
    fr=el/T; lr=2e-3*min(1,it/100+.05)*(0.5*(1+np.cos(np.pi*fr))*0.98+0.02)
    for g in opt.param_groups: g['lr']=lr
    x,y=batch(trn,10); x=x.to(memory_format=torch.channels_last)
    p=net(x); l=F.binary_cross_entropy_with_logits(p,y)
    q=torch.sigmoid(p); dice=1-(2*(q*y).sum()+1)/((q**2).sum()+(y**2).sum()+1); L=l+.3*dice
    opt.zero_grad(set_to_none=True); L.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),1.); opt.step(); hist.append(l.item()); it+=1
    if it%150==0:
        net.eval()
        with torch.no_grad(): s=' '.join('%.4f'%F.binary_cross_entropy_with_logits(net(a),b).item() for a,b in vb)
        net.train(); print(it,'%.0fs'%el,'train %.4f'%np.mean(hist[-150:]),'val(4.5,7,10)',s,flush=True); torch.save(net.state_dict(),'net.pt')
torch.save(net.state_dict(),'net.pt'); print('done',it)
