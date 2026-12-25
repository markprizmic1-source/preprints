import cv2,numpy as np
R='../'
CLEAN=[209,279,317,326,329,334,345,354,361]
CLEAN2=[319]          # spread
NOISE=[216,311,313,375,292,196,351]
def lum(f): return cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2YCrCb)[...,0].astype(np.float32)
def prepY(Y,mask=None,s=22):
    """flattened darkness at half resolution (ink positive), dark-ink-aware"""
    if mask is None: mask=np.zeros(Y.shape,np.uint8)
    w=(mask==0).astype(np.float32)
    num=cv2.GaussianBlur(Y*w,(0,0),s); den=np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3)
    d=(num/den-Y); d[mask>0]=0
    d=d-cv2.blur(np.clip(d,-4,4),(1,401))
    d[mask>0]=0
    h=cv2.resize(d,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    m=(cv2.resize(mask.astype(np.float32),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)>0.25).astype(np.float32)
    return h,m
def darkmask(Y,thr=26,dil=5,low=13):
    """hysteresis: grow from strong dark cores to their faint edges, so no halo of the numbers is left"""
    bg=cv2.GaussianBlur(cv2.medianBlur(np.clip(Y,0,255).astype(np.uint8),61).astype(np.float32),(0,0),12)
    d=bg-Y; st=(d>low).astype(np.uint8)
    n,lab,s,_=cv2.connectedComponentsWithStats(st,connectivity=8)
    core=np.bincount(lab[(d>thr)],minlength=n); keep=((core>=6)&(s[:,cv2.CC_STAT_AREA]>14)).astype(np.uint8); keep[0]=0
    return cv2.dilate(keep[lab],np.ones((dil,dil),np.uint8))
def target(h):
    v=cv2.GaussianBlur(h,(0,0),0.75)
    med=np.median(v); amp=np.percentile(v,98.5)-med
    t=np.clip((v-med-0.22*amp)/(0.45*amp),0,1)
    b=(t>0.35).astype(np.uint8); n,lab,s,_=cv2.connectedComponentsWithStats(b,connectivity=8)
    keep=np.zeros(n,np.float32); keep[1:]=(s[1:,cv2.CC_STAT_AREA]>=14)
    return t*cv2.dilate(keep[lab],np.ones((3,3),np.uint8)), amp
