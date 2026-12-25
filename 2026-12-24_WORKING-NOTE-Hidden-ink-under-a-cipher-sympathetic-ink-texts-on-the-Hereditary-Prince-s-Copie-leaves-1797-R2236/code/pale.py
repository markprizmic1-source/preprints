import sys,os,numpy as np,cv2,torch
from infer import *
# pale.py A B : remove from page A the pale ink of its other side B (both in hidden ink). Writes out/A_h3.npy and out/A_u.npy
torch.set_num_threads(2)
def ld(k): a=np.load(f'../out/{k}_h.npy').astype(np.float32); return a[0],a[1]
def sm(h,m,s=1.5): return cv2.GaussianBlur(np.clip(h,-6,10)*(1-m),(0,0),s)
def regwarp(hA,mA,hB,mB,verbose=''):
    H,W=hA.shape; A=sm(hA,mA); hb=hB[:,::-1]; mb=mB[:,::-1]; S=sm(hb,mb); pad=80
    def padto(x):
        P=np.zeros((H+2*pad,W+2*pad),np.float32); hh=min(x.shape[0],H+pad); ww=min(x.shape[1],W+pad); P[pad:pad+hh,pad:pad+ww]=x[:hh,:ww]; return P
    Sp=padto(S); ds=4
    Al=cv2.resize(A[60:-60,60:-60],None,fx=1/ds,fy=1/ds,interpolation=cv2.INTER_AREA); Sl=cv2.resize(Sp,None,fx=1/ds,fy=1/ds,interpolation=cv2.INTER_AREA)
    r=cv2.matchTemplate(Sl,Al,cv2.TM_CCOEFF_NORMED); _,v,_,(px,py)=cv2.minMaxLoc(r); cx,cy=px*ds-pad-60,py*ds-pad-60
    pts=[];B=200;st=90;sr=12
    for y in range(10,H-B-10,st):
        for x in range(10,W-B-10,st):
            a=A[y:y+B,x:x+B]; yy=y+pad+cy-sr; xx=x+pad+cx-sr
            if yy<0 or xx<0 or yy+B+2*sr>Sp.shape[0] or xx+B+2*sr>Sp.shape[1]: continue
            s=Sp[yy:yy+B+2*sr,xx:xx+B+2*sr]; rr=cv2.matchTemplate(s,a,cv2.TM_CCOEFF_NORMED); _,vv,_,(qx,qy)=cv2.minMaxLoc(rr)
            pts.append((x+B/2,y+B/2,qx-sr+cx,qy-sr+cy,vv,vv-np.median(rr)))
    P=np.array(pts); G=P[(P[:,5]>0.10)]
    def F(x,y,deg):
        x=(x-W/2)/W; y=(y-H/2)/H; c=[np.ones_like(x),x,y]
        if deg>1: c+=[x*x,x*y,y*y]
        return np.stack(c,-1)
    deg=2 if len(G)>=25 else 1
    for _ in range(5):
        M=F(G[:,0],G[:,1],deg); w=G[:,5]
        c1,*_=np.linalg.lstsq(M*w[:,None],G[:,2]*w,rcond=None); c2,*_=np.linalg.lstsq(M*w[:,None],G[:,3]*w,rcond=None)
        res=np.hypot(M@c1-G[:,2],M@c2-G[:,3]); k=res<max(1.5,2.5*np.median(res))
        if k.all(): break
        G=G[k]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); M=F(xx,yy,deg); mx=xx+pad+(M@c1).astype(np.float32); my=yy+pad+(M@c2).astype(np.float32)
    print(verbose,'coarse ncc %.3f shift %d,%d; blocks %d used %d; residual %.2f px'%(v,cx,cy,len(P),len(G),np.median(res)),flush=True)
    wp=lambda x: cv2.remap(padto(x),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    return wp(hb),wp(mb),wp
if __name__=='__main__':
    kA,kB=sys.argv[1:3]; hA,mA=ld(kA); hB,mB=ld(kB); Bw,mBw,wp=regwarp(hA,mA,hB,mB,kA+'<-'+kB)
    pA=np.load(f'../out/{kA}_m.npy').astype(np.float32); pBw=wp(np.load(f'../out/{kB}_m.npy').astype(np.float32)[:,::-1])
    ok=(mA<.5)&(mBw<.5)
    def iv(z,x,y):
        zc=z[ok]-z[ok].mean(); return float((zc*(y[ok]-y[ok].mean())).sum()/(zc*(x[ok]-x[ok].mean())).sum())
    aAB=float(np.clip(iv(pA,hA,Bw),.05,.45)); aBA=float(np.clip(iv(pBw,Bw,hA),.05,.45))
    print('  %s shows on %s with strength %.2f; the reverse %.2f'%(kA,kB,aAB,aBA),flush=True)
    a=(hA-aBA*Bw)/(1-aAB*aBA); a=np.where(mBw>.5,hA,a); a[mA>.5]=0
    np.save(f'../out/{kA}_h3.npy',np.stack([a,mA,aBA*Bw]).astype(np.float16))
    nets=[load_net('f.pt'),load_net('j1.pt')]; p=np.mean([run(n,a,mA) for n in nets],0); np.save(f'../out/{kA}_u.npy',p.astype(np.float16)); print('  saved',kA,'%.3f -> %.3f'%(pA.mean(),p.mean()),flush=True)
