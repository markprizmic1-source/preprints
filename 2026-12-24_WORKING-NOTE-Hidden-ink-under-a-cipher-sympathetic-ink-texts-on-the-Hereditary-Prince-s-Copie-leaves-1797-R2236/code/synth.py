import sys,io,pickle,time; sys.path.insert(0,'.')
from data import *
from PIL import Image
rng=np.random.default_rng(5); cv2.setNumThreads(2)
QT=Image.open(R+'img/177772.jpg').quantization[0]; QT=list(QT)
SC=2.0
def smooth(H,W,lo,hi,n=(6,5)): return cv2.resize(rng.uniform(lo,hi,n).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
# ---- ink layers at full resolution
src=[]
single=[209,279,317,326,329,334,354,361,33,38,93,184,188,369]; spread=[319,322,344,353]
def ink(y):
    bg=cv2.GaussianBlur(y,(0,0),22); bg=bg+np.maximum(0,cv2.GaussianBlur(np.maximum(bg-y,0),(0,0),22))
    d=bg-y; h,_=prepY(y); t,amp=target(h); T=cv2.resize(t,(y.shape[1],y.shape[0]),interpolation=cv2.INTER_LINEAR)
    soft=np.clip(cv2.GaussianBlur((T>.08).astype(np.float32),(0,0),1.6)*1.5,0,1); k=np.clip(d,0,60)*soft
    return (k/amp).astype(np.float32),t.astype(np.float32)
for n in single:
    Y=lum(f'{R}tr/{n}.jpg'); H,W=Y.shape; src.append(ink(Y[int(H*.05):int(H*.95),int(W*.07):int(W*.93)]))
Y=lum(f'{R}tr/328.jpg'); H,W=Y.shape; src.append(ink(Y[int(H*.40):int(H*.95),int(W*.07):int(W*.93)]))
for n in spread:
    Y=lum(f'{R}tr/{n}.jpg'); H,W=Y.shape
    for a,b in ((0.04,0.47),(0.53,0.96)): src.append(ink(Y[int(H*.05):int(H*.95),int(W*a):int(W*b)]))
print('ink sources',len(src),flush=True)
# ---- backgrounds (raw luminance)
bgs=[]
for n in NOISE+[200,219,227,325,332,349,359]:
    Y=lum(f'{R}bl/{n}.jpg'); H,W=Y.shape
    if W>3000: continue
    y0=int(H*.05)//8*8; x0=int(W*.07)//8*8; bgs.append(('blank',Y[y0:y0+2480,x0:x0+1960]))
for i,(y0,y1,x0,x1) in {177775:(1400,2648,120,2176),177773:(1424,2648,120,2152)}.items():
    y=lum(f'{R}img/{i}.jpg')[y0:y1,x0:x1]; bgs+= [('blank',y)]*2
for n,parts in {80:(.54,),81:(.04,.54),82:(.04,.54),87:(.54,),88:(.04,.54)}.items():
    Y=lum(f'{R}nu/{n}.jpg'); H,W=Y.shape
    for a in parts: x0=int(W*a)//8*8; y0=int(H*.05)//8*8; bgs.append(('num',Y[y0:y0+2480,x0:x0+1880]))
print('backgrounds',len(bgs),flush=True)
def jpg(y):
    b=io.BytesIO(); Image.fromarray(np.clip(np.round(y),0,255).astype(np.uint8)).save(b,'JPEG',qtables=[QT],progressive=False); b.seek(0); return np.asarray(Image.open(b)).astype(np.float32)
def make():
    kind,B=bgs[rng.integers(len(bgs))]; H,W=B.shape; I,t=src[rng.integers(len(src))]
    sc=rng.uniform(.78,1.12); ang=rng.uniform(-1.6,1.6); sh=rng.uniform(-.10,.10)
    h0,w0=I.shape; M=cv2.getRotationMatrix2D((w0/2,h0/2),ang,sc); M[0,1]+=sh; M[0,2]+=W/2-w0/2-sh*h0/2+rng.uniform(-60,60); M[1,2]+=H/2-h0/2+rng.uniform(-60,60)
    J=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LINEAR); Mh=M.copy(); Mh[:,2]=(M[:,2]+M[:,0]*.5+M[:,1]*.5-.5)/2
    tt=cv2.warpAffine(t,Mh,(W//2,H//2),flags=cv2.INTER_LINEAR)
    sg=rng.uniform(1.2,3.4); bl=cv2.GaussianBlur(J,(0,0),sg); w=np.clip(smooth(H,W,-.5,1.3),0,1); J=J*(1-w)+bl*w*1.15
    A=np.exp(rng.uniform(np.log(3.),np.log(12))); a=np.clip(smooth(H,W,.35,1.35,(9,7)),.2,1.5)*A
    y=B+rng.normal(0,1.6,B.shape).astype(np.float32)-J*a
    y=jpg(y); m=darkmask(y) if kind=='num' else np.zeros(y.shape,np.uint8)
    if kind=='num': y=y
    h,mh=prepY(y,m); return h.astype(np.float16),mh.astype(np.uint8),(np.clip(tt,0,1)*255).astype(np.uint8)
t0=time.time(); out=[]; N=int(sys.argv[1])
if len(sys.argv)>2:
    Y=lum(f'{R}tr/345.jpg'); H,W=Y.shape; src[:]=[ink(Y[int(H*.05):int(H*.95),int(W*.07):int(W*.93)])]; rng=np.random.default_rng(99)
for k in range(N):
    out.append(make())
    if k==4: print('per page %.1fs'%((time.time()-t0)/5),flush=True)
pickle.dump(out,open(sys.argv[2] if len(sys.argv)>2 else 'syn.pkl','wb')); print('made',len(out),'%.0fs'%(time.time()-t0),flush=True)
h,m,t=out[1]; v=np.clip(200-cv2.GaussianBlur(h.astype(np.float32),(0,0),.9)*14,0,255); cv2.imwrite('/tmp/syn.png',np.vstack([v[300:480,60:960],255-t[300:480,60:960]]).astype(np.uint8))
