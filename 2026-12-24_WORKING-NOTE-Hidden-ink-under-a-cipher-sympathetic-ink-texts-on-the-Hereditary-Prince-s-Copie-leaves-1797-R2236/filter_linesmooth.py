import cv2,numpy as np,sys
# v5: mask dark ink, band-pass, then smooth ALONG the writing line (sigmaX>sigmaY), 0.8x scale
f,o=sys.argv[1:3]; x0,y0,x1,y1=map(int,sys.argv[3:7]); W=int(sys.argv[7]); g=float(sys.argv[8]) if len(sys.argv)>8 else 14
im=cv2.imread(f)[max(0,y0-80):y1+80,x0:x1]
L=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
bg=cv2.GaussianBlur(cv2.medianBlur(L.astype(np.uint8),41).astype(np.float32),(0,0),10)
strong=cv2.dilate(((bg-L)>28).astype(np.uint8),np.ones((7,7),np.uint8))
im2=cv2.inpaint(im,strong*255,5,cv2.INPAINT_TELEA).astype(np.float32)
ch=0.8*im2[...,0]+0.2*im2[...,1]
d=cv2.GaussianBlur(ch,(0,0),2.4)-cv2.GaussianBlur(ch,(0,0),10)
d-=cv2.blur(np.clip(d,-5,5),(1,201))
d=cv2.GaussianBlur(d,(0,0),sigmaX=2.6,sigmaY=1.0)
u=np.clip(205+d*g,0,255).astype(np.uint8); u[strong>0]=235
u=u[80:-80]; k=W/u.shape[1]
cv2.imwrite(o,cv2.resize(u,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
