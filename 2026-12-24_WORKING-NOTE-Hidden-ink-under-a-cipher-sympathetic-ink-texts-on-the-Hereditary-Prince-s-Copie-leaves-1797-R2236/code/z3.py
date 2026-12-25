import numpy as np,cv2,sys
# z3.py page out scale y:x0:x1[:hh] ... -> net (mean of the two networks), raw blurred, raw bandpassed along slant
k,out,s=sys.argv[1:4]; s=float(s)
p=np.load(f'../out/{k}_m.npy').astype(np.float32); h,m=np.load(f'../out/{k}_h.npy').astype(np.float32)[:2]
def dn(a,f,sg,mk):
    b=cv2.GaussianBlur(a*(1-mk),(0,0),sg)/np.maximum(cv2.GaussianBlur(1-mk,(0,0),sg),.05); return b
mk=(m>.5).astype(np.float32)
b1=dn(h,1,1.3,mk)-dn(h,1,14,mk); b2=dn(h,1,2.0,mk)-dn(h,1,14,mk)
r1=np.clip(205-b1*22,0,255); r2=np.clip(205-b2*34,0,255); r1[mk>.5]=235; r2[mk>.5]=235
rows=[]; W=max(int(a.split(':')[2])-int(a.split(':')[1]) for a in sys.argv[4:])
for a in sys.argv[4:]:
    q=a.split(':'); y,x0,x1=map(int,q[:3]); hh=int(q[3]) if len(q)>3 else 24
    A=(255-np.clip(p[max(0,y-hh):y+hh,x0:x1]*1.45,0,1)*255).astype(np.uint8)
    for c in (A,r1[max(0,y-hh):y+hh,x0:x1].astype(np.uint8),r2[max(0,y-hh):y+hh,x0:x1].astype(np.uint8)):
        c=cv2.copyMakeBorder(c,0,0,0,W-c.shape[1],cv2.BORDER_CONSTANT,value=255); rows.append(cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC))
    rows.append(np.full((5,rows[-1].shape[1]),0,np.uint8))
cv2.imwrite(out,np.vstack(rows))
