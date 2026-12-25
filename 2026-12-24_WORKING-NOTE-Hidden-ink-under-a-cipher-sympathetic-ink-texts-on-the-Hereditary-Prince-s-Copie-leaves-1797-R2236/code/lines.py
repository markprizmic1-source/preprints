import numpy as np,cv2,sys
# lines.py page tag out scale hh y1,y2,... : for each line centre, left half then right half (net only)
k,tag,out,s,hh=sys.argv[1:6]; s=float(s); hh=int(hh); ys=[int(v) for v in sys.argv[6].split(',')]
p=np.load(f'../out/{k}_{tag}.npy').astype(np.float32); W=p.shape[1]; hw=int(sys.argv[7]) if len(sys.argv)>7 else 610
slope=float(sys.argv[8]) if len(sys.argv)>8 else 0.0
rows=[]
for y in ys:
    for a in (10,W-hw-2):
        ym=int(y+slope*(a+hw/2-W/2)); c=p[max(0,ym-hh):ym+hh,a:a+hw]
        if c.shape[0]<2*hh: c=np.vstack([c,np.zeros((2*hh-c.shape[0],c.shape[1]),np.float32)])
        c=(255-np.clip(c*1.45,0,1)*255).astype(np.uint8); rows.append(cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC))
    rows.append(np.full((3,rows[-1].shape[1]),0,np.uint8))
cv2.imwrite(out,np.vstack(rows)); print(rows[0].shape,len(rows))
