import sys; sys.path.insert(0,'.')
from infer import *
import numpy as np,cv2
# pairs: page -> (file of other side, x0,x1 on that file)
OTHER={'265':('177766.jpg',0,None),'273':('177774.jpg',0,None),'90':('177591.jpg',2270,4541),'270L':('177771.jpg',0,None),'269':('177772.jpg',0,2262),'85':('s84.jpg',0,None),
       '264':('177767.jpg',0,None),'272':('177775.jpg',0,None),'89':('177592.jpg',0,None)}
def inkmap(Y,low=9):
    bg=cv2.GaussianBlur(cv2.medianBlur(np.clip(Y,0,255).astype(np.uint8),61).astype(np.float32),(0,0),12)
    d=np.clip(bg-Y,0,90); m=darkmask(Y); 
    big=cv2.dilate(m,np.ones((3,3),np.uint8)); d=d*(big>0)
    return cv2.resize(d,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def ncc(a,b):
    a=a-a.mean(); b=b-b.mean(); return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-6))
def register(name,verbose=True):
    h,m=page(name); f,x0,x1=OTHER[name]; YB=lum(f'{R}img/{f}')[:,x0:x1][:, ::-1]; S=inkmap(YB.copy()); S=cv2.GaussianBlur(S,(0,0),1.0)
    H,W=h.shape; A=np.clip(cv2.GaussianBlur(h,(0,0),1.2),-10,12)*(1-m); pad=70
    Sp=np.zeros((H+2*pad,W+2*pad),np.float32); hh=min(S.shape[0],H+pad); ww=min(S.shape[1],W+pad); Sp[pad:pad+hh,pad:pad+ww]=S[:hh,:ww]
    # coarse: match the central part of S against A
    ds=4; Al=cv2.resize(A,None,fx=1/ds,fy=1/ds,interpolation=cv2.INTER_AREA); Sl=cv2.resize(Sp,None,fx=1/ds,fy=1/ds,interpolation=cv2.INTER_AREA)
    r=cv2.matchTemplate(Sl.astype(np.float32),Al.astype(np.float32),cv2.TM_CCOEFF_NORMED); _,v,_,(px,py)=cv2.minMaxLoc(r); cx,cy=px*ds-pad,py*ds-pad
    pts=[];B=170;st=110;sr=14
    for y in range(20,H-B-20,st):
        for x in range(20,W-B-10,st):
            a=A[y:y+B,x:x+B]; yy=y+pad+cy-sr; xx=x+pad+cx-sr
            if yy<0 or xx<0 or yy+B+2*sr>Sp.shape[0] or xx+B+2*sr>Sp.shape[1]: continue
            s=Sp[yy:yy+B+2*sr,xx:xx+B+2*sr]
            if s.max()<8 or s.mean()<.25: continue
            rr=cv2.matchTemplate(s.astype(np.float32),a.astype(np.float32),cv2.TM_CCOEFF_NORMED); _,vv,_,(qx,qy)=cv2.minMaxLoc(rr)
            med=np.median(rr); pts.append((x+B/2,y+B/2,qx-sr+cx,qy-sr+cy,vv,vv-med))
    P=np.array(pts)
    good=P[P[:,4]>0.13] if len(P) else P
    if verbose: print(name,'coarse ncc %.3f shift %d,%d'%(v,cx,cy),'blocks',len(P),'good',len(good),'median ncc %.2f'%(np.median(P[:,4]) if len(P) else 0))
    return h,m,Sp,pad,good,(cx,cy)
def warp(Sp,pad,good,H,W,deg=2):
    def F(x,y):
        x=(x-W/2)/W; y=(y-H/2)/H; c=[np.ones_like(x),x,y]
        if deg>1: c+=[x*x,x*y,y*y]
        if deg>2: c+=[x**3,x*x*y,x*y*y,y**3]
        return np.stack(c,-1)
    G=good.copy(); 
    for _ in range(4):
        M=F(G[:,0],G[:,1]); w=G[:,4]; 
        cx,*_=np.linalg.lstsq(M*w[:,None],G[:,2]*w,rcond=None); cy,*_=np.linalg.lstsq(M*w[:,None],G[:,3]*w,rcond=None)
        r=np.hypot(M@cx-G[:,2],M@cy-G[:,3]); k=r<max(2.0,2.5*np.median(r))
        if k.all(): break
        G=G[k]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); M=F(xx,yy); dx=(M@cx).astype(np.float32); dy=(M@cy).astype(np.float32)
    return cv2.remap(Sp.astype(np.float32),xx+pad+dx,yy+pad+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT),np.median(r),len(G)
if __name__=='__main__':
    for k in sys.argv[1].split(','):
        h,m,Sp,pad,good,c=register(k)
        if len(good)<6: print('  too few'); continue
        T,res,n=warp(Sp,pad,good,*h.shape,deg=2 if len(good)<30 else 3); A=np.clip(h,-14,16)*(1-m)
        reg=(T>4)&(m<.5); nearby=(T<1)&(m<.5)
        # local amplitude: robust regression h ~ a*T in overlapping windows
        num=cv2.GaussianBlur(A*T*(m<.5),(0,0),40); den=cv2.GaussianBlur(T*T*(m<.5),(0,0),40)+3
        a=np.clip(num/den,0,.8); h2=h-a*T; h2[m>.5]=0
        print('  fit residual %.2f px, used %d; mean darkness under show-through before %.2f after %.2f; elsewhere %.2f; median a %.3f; ncc %.3f'%(res,n,A[reg].mean(),h2[reg].mean(),A[nearby].mean(),np.median(a[reg]),ncc(cv2.GaussianBlur(A,(0,0),1.0)[reg|nearby],T[reg|nearby])))
        np.save(f'../out/{k}_h2.npy',np.stack([h2,m,a*T]).astype(np.float16))
