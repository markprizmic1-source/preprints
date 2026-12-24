import cv2,numpy as np,sys
# v3: blue-weighted luminance, DoG band-pass tuned to pen strokes, laid-line notch, mild bilateral
f,o=sys.argv[1:3]; x0,y0,x1,y1=map(int,sys.argv[3:7]); W=int(sys.argv[7]); s1=float(sys.argv[8]) if len(sys.argv)>8 else 2.0; g=float(sys.argv[9]) if len(sys.argv)>9 else 10
im=cv2.imread(f)[max(0,y0-80):y1+80,x0:x1].astype(np.float32)
ch=0.8*im[...,0]+0.2*im[...,1]
d=cv2.GaussianBlur(ch,(0,0),s1)-cv2.GaussianBlur(ch,(0,0),9)
d-=cv2.blur(np.clip(d,-5,5),(1,201))
d=cv2.GaussianBlur(d,(0,0),sigmaX=1.6,sigmaY=0.8)
u=np.clip(200+d*g,0,255).astype(np.uint8)[80:-80]
k=W/u.shape[1]; cv2.imwrite(o,cv2.resize(u,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC))
