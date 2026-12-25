import sys; sys.path.insert(0,'.')
from data import *
import pickle
cl=[];ns=[];nu=[];mk=[]; names=[]
single=[209,279,317,326,329,334,345,354,361,33,38,93,184,188,369]; spread=[319,322,344,353]
def add(n,y):
    h,_=prepY(y); t,amp=target(h); cl.append((h.astype(np.float16),(t*255).astype(np.uint8),amp)); names.append(n); print('clean',n,h.shape,'amp %.1f frac %.3f'%(amp,(t>.5).mean()))
for n in single:
    Y=lum(f'{R}tr/{n}.jpg'); H,W=Y.shape; add(n,Y[int(H*.05):int(H*.95),int(W*.07):int(W*.93)])
Y=lum(f'{R}tr/328.jpg'); H,W=Y.shape; add(328,Y[int(H*.40):int(H*.95),int(W*.07):int(W*.93)])
for n in spread:
    Y=lum(f'{R}tr/{n}.jpg'); H,W=Y.shape
    for a,b in ((0.04,0.47),(0.53,0.96)): add(n,Y[int(H*.05):int(H*.95),int(W*a):int(W*b)])
for n in NOISE:
    Y=lum(f'{R}bl/{n}.jpg'); H,W=Y.shape; h,_=prepY(Y[int(H*.05):int(H*.95),int(W*.07):int(W*.93)]); ns.append(h.astype(np.float16))
for i,(y0,y1,x0,x1) in {177775:(1400,2650,120,2180),177773:(1420,2650,120,2150)}.items():
    h,_=prepY(lum(f'{R}img/{i}.jpg')[y0:y1,x0:x1]); ns.append(h.astype(np.float16))
for n,parts in {80:((.54,.96),),81:((.04,.47),(.54,.96)),82:((.04,.47),(.54,.96)),87:((.54,.96),),88:((.04,.47),(.54,.96))}.items():
    Y=lum(f'{R}nu/{n}.jpg'); H,W=Y.shape
    for a,b in parts:
        y=Y[int(H*.05):int(H*.95),int(W*a):int(W*b)]; m=darkmask(y); h,mh=prepY(y,m); nu.append((h.astype(np.float16),mh.astype(np.uint8))); print('num',n,h.shape,'mask %.3f'%mh.mean())
for i,(x0,x1) in {177766:(100,2200),177774:(100,2180),177771:(100,2180),177591:(2380,4430)}.items():
    y=lum(f'{R}img/{i}.jpg')[150:2650,x0:x1]; m=darkmask(y); _,mh=prepY(y,m); mk.append(mh.astype(np.uint8))
pickle.dump((cl,ns,nu,mk,names),open('set2.pkl','wb'))
v=[]
for n in (38,93,188,344,353,369,322,328):
    k=names.index(n); t=cl[k][1]; v.append(255-t[260:380,60:860])
cv2.imwrite('/tmp/t2.png',np.vstack(v))
