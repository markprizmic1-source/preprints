import numpy as np,cv2,sys
# thirds.py page out scale slope y,y,... : gamma-lifted mean output only, three overlapping segments per line
k,out,s,sl,ys=sys.argv[1:6]; s=float(s); sl=float(sl); ys=[int(v) for v in ys.split(',')]
p=np.load(f'../out/{k}_m.npy').astype(np.float32); W=p.shape[1]; hw=int(W*0.40); hh=21; rows=[]
for y in ys:
    for a in (6,(W-hw)//2,W-hw-4):
        ym=int(y+sl*(a+hw/2-W/2)); c=p[max(0,ym-hh):ym+hh,a:a+hw]; c=np.clip(c*1.3,0,1)**0.62
        rows.append(cv2.resize((255-c*255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC))
    rows.append(np.full((4,rows[-1].shape[1]),0,np.uint8))
cv2.imwrite(out,np.vstack(rows))
