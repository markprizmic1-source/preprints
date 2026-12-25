import numpy as np,cv2,sys
# mid.py page out scale slope y,y,... [x0 x1] : gamma-lifted mean output in two halves at larger scale, with lightly blurred raw beneath
k,out,s,sl,ys=sys.argv[1:6]; s=float(s); sl=float(sl); ys=[int(v) for v in ys.split(',')]
p=np.load(f'../out/{k}_m.npy').astype(np.float32); h,m=np.load(f'../out/{k}_h.npy').astype(np.float32)[:2]
mk=(m>.5).astype(np.float32); f=lambda sg: cv2.GaussianBlur(h*(1-mk),(0,0),sg)/np.maximum(cv2.GaussianBlur(1-mk,(0,0),sg),.05)
r=np.clip(205-(f(1.5)-f(14))*24,0,255); r[mk>.5]=235
W=p.shape[1]; hh=21; rows=[]; segs=[(int(sys.argv[6]),int(sys.argv[7]))] if len(sys.argv)>7 else [(8,W//2+20),(W//2-20,W-6)]
for y in ys:
    for a,b in segs:
        ym=int(y+sl*((a+b)/2-W/2)); c=p[max(0,ym-hh):ym+hh,a:b]; c=np.clip(c*1.25,0,1)**0.7; d=r[max(0,ym-hh):ym+hh,a:b]
        for e in ((255-c*255).astype(np.uint8),d.astype(np.uint8)): rows.append(cv2.resize(e,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC))
    rows.append(np.full((4,rows[-1].shape[1]),0,np.uint8))
w=max(q.shape[1] for q in rows); cv2.imwrite(out,np.vstack([cv2.copyMakeBorder(q,0,0,0,w-q.shape[1],cv2.BORDER_CONSTANT,value=255) for q in rows]))
