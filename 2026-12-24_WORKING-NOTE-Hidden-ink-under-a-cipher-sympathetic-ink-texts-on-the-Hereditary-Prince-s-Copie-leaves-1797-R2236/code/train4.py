import pickle,numpy as np,torch,cv2,time,sys
from model import *
torch.set_num_threads(2); rng=np.random.default_rng(3)
S=pickle.load(open('syn.pkl','rb')); V=pickle.load(open('synval.pkl','rb')); P=160
def norm(h,m):
    sd=max(1.5,float(np.abs(h).mean())*1.2533+.3); return np.stack([np.clip(h/sd,-6,8),m])
def one(pool,r):
    h,m,t=pool[r.integers(len(pool))]; y=r.integers(0,h.shape[0]-P); x=r.integers(0,h.shape[1]-P)
    a=h[y:y+P,x:x+P].astype(np.float32); mm=m[y:y+P,x:x+P].astype(np.float32); b=t[y:y+P,x:x+P].astype(np.float32)/255
    a=a*r.uniform(.8,1.25); return norm(a*(1-mm),mm),b[None]
def batch(pool,n,r):
    q=[one(pool,r) for _ in range(n)]; return torch.from_numpy(np.stack([a for a,_ in q])).float(),torch.from_numpy(np.stack([b for _,b in q])).float()
net=U(); net.load_state_dict(torch.load('f.pt')); net=net.to(memory_format=torch.channels_last)
vr=np.random.default_rng(7); vb=[batch(V,24,vr) for _ in range(3)]
def val(n):
    n.eval()
    with torch.no_grad(): v=np.mean([F.binary_cross_entropy_with_logits(n(a),b).item() for a,b in vb])
    n.train(); return v
print('val before (old network on realistic pages) %.4f'%val(net),flush=True)
T=float(sys.argv[1]); opt=torch.optim.AdamW(net.parameters(),1.2e-3,weight_decay=1e-3); t0=time.time(); it=0; hist=[]; ema={k:v.clone() for k,v in net.state_dict().items()}
while True:
    el=time.time()-t0
    if el>T: break
    fr=el/T; lr=1.3e-3*min(1,it/60+.05)*(0.5*(1+np.cos(np.pi*fr))*0.98+0.02)
    for g in opt.param_groups: g['lr']=lr
    x,y=batch(S,10,rng); x=x.to(memory_format=torch.channels_last); p=net(x); l=F.binary_cross_entropy_with_logits(p,y)
    q=torch.sigmoid(p); dice=1-(2*(q*y).sum()+1)/((q**2).sum()+(y**2).sum()+1); L=l+.3*dice
    opt.zero_grad(set_to_none=True); L.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),1.); opt.step(); hist.append(l.item()); it+=1
    with torch.no_grad():
        for k,v in net.state_dict().items():
            if v.dtype.is_floating_point: ema[k].mul_(.995).add_(v,alpha=.005)
            else: ema[k]=v.clone()
    if it%300==0:
        bk={k:v.clone() for k,v in net.state_dict().items()}; net.load_state_dict(ema); s=val(net); torch.save(net.state_dict(),'j.pt'); net.load_state_dict(bk); net.train()
        print(it,'%.0fs'%el,'train %.4f'%np.mean(hist[-300:]),'val %.4f'%s,flush=True)
net.load_state_dict(ema); torch.save(net.state_dict(),'j.pt'); print('done',it,'val %.4f'%val(net),flush=True)
