from infer import *
import torch,sys; torch.set_num_threads(2)
n=sys.argv[1]; Y=lum(f'{R}img/s{n}.jpg'); H,W=Y.shape; print(Y.shape)
if W>3000: Y=Y[:,int(W*float(sys.argv[2])):int(W*float(sys.argv[3]))]
else: Y=Y[:,int(W*.02):int(W*.985)]
nets=[load_net('f.pt'),load_net('j1.pt')]
def go(h,m): return np.mean([run(k,h,m) for k in nets],0)
def ratio(h,m,p):
    s=(p>.6)&(m<.5); b=(p<.05)&(m<.5); return h[s].mean()-h[b].mean(), h[b].std()
m=darkmask(Y); h,mm=prepY(Y,m); p=go(h,mm); d,n0=ratio(h,mm,p); print('as scanned: ink depth %.2f noise %.2f ratio %.2f'%(d,n0,d/n0))
np.save(f'../out/{n}_h.npy',np.stack([h,mm]).astype(np.float16)); np.save(f'../out/{n}_m.npy',p.astype(np.float16)); t='_m'
if d/n0>1.95:
    B=lum(f'{R}bl/30.jpg'); hb,_=prepY(B,darkmask(B,thr=34,dil=3)); a0=int(hb.shape[0]*.05); hb=hb[a0:,int(hb.shape[1]*.05):int(hb.shape[1]*.95)]; hb=np.tile(np.vstack([hb,hb[::-1]]),(1,3))[:h.shape[0],:h.shape[1]]; hb=np.clip(hb,-25,25)
    k=np.sqrt(max(0,(d/1.89)**2-n0**2))/hb.std(); hd=h+k*hb*(mm<.5); q=go(hd,mm); b=(p<.05)&(mm<.5); s=(p>.6)&(mm<.5); print('faded: noise %.2f ratio %.2f'%(hd[b].std(),(hd[s].mean()-hd[b].mean())/hd[b].std()))
    np.save(f'../out/{n}d_h.npy',np.stack([hd,mm]).astype(np.float16)); np.save(f'../out/{n}d_m.npy',q.astype(np.float16)); t='d_m'; p=q
best=None
for sl in np.arange(-0.012,0.0121,0.003):
    M=np.float32([[1,0,0],[-sl,1,sl*p.shape[1]/2]]); q=cv2.warpAffine(p.astype(np.float32),M,(p.shape[1],p.shape[0])); r=cv2.GaussianBlur(q[:,60:-60].mean(1)[:,None],(0,0),4)[:,0]; v=r.std()
    if best is None or v>best[0]: best=(v,sl,r)
v,sl,r=best; pk=[i for i in range(8,len(r)-8) if r[i]==r[i-8:i+9].max() and r[i]>r.mean()*0.8]; print(p.shape,'slope',round(sl,4),pk)
c=(255-np.clip(p*1.3,0,1)*255).astype(np.uint8); v=cv2.resize(c,None,fx=0.8,fy=0.8,interpolation=cv2.INTER_AREA)
for y in range(0,p.shape[0],50): cv2.putText(v,str(y),(0,int(y*0.8)+5),0,0.4,0,1)
cv2.imwrite('/tmp/oT.png',v)
