import sys,os; sys.path.insert(0,'.')
from infer import *
torch.set_num_threads(int(sys.argv[3]) if len(sys.argv)>3 else 2)
net=load_net(sys.argv[1]); tag=sys.argv[1][:-3]
SH=[(0,0),(3,5),(6,2),(1,7),(8,3),(5,9)]
def run6(h,m):
    sd=np.maximum(cv2.blur(np.abs(h),(161,161))*1.2533+.3,1.5)
    x=np.stack([np.clip(h/sd,-6,8),m]).astype(np.float32); H,W=h.shape; ph=(16-H%16)%16; pw=(16-W%16)%16; out=np.zeros((H,W),np.float32)
    with torch.no_grad():
        for dy,dx in SH:
            X=np.pad(x,((0,0),(dy,ph+16-dy),(dx,pw+16-dx)),mode='reflect'); X=X[:,:(X.shape[1]//16)*16,:(X.shape[2]//16)*16]
            out+=torch.sigmoid(net(torch.from_numpy(X[None])))[0,0].numpy()[dy:dy+H,dx:dx+W]
    return out/len(SH)
for k in sys.argv[2].split(','):
    f=f'../out/{k}_h2.npy'
    if os.path.exists(f): a=np.load(f).astype(np.float32); h,m=a[0],a[1]
    else: h,m=page(k)
    np.save(f'../out/{k}_h.npy',np.stack([h,m]).astype(np.float16)); p=run6(h,m); np.save(f'../out/{k}_{tag}.npy',p.astype(np.float16)); print(k,'%.3f'%p.mean(),'cleaned' if os.path.exists(f) else '',flush=True)
