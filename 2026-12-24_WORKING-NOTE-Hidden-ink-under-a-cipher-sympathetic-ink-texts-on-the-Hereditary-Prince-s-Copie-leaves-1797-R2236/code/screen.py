# Screen every "blank" back page: network output as scanned and mirrored. Own-side writing reads the right way round; show-through reads mirrored.
from infer import *
import glob,re
import torch; torch.set_num_threads(2)
net=load_net('f.pt'); ns=sorted(int(re.sub(r'\D','',f.split('/')[-1])) for f in glob.glob(R+'bl/*.jpg'))
def lineiness(p):
    r=cv2.GaussianBlur(p[:,40:-40].mean(1)[:,None],(0,0),3)[:,0]; return r.std()/max(r.mean(),1e-4)
for n in ns:
    Y=lum(f'{R}bl/{n}.jpg'); H,W=Y.shape
    if W>3000: Y=Y[:,int(W*.03):int(W*.48)]
    out=[]
    for flip in (0,1):
        y=Y[:,::-1].copy() if flip else Y
        m=darkmask(y,thr=34,dil=3); h,mm=prepY(y,m); p=run(net,h,mm,tta=False)
        a,b=p.shape; q=p[int(a*.05):int(a*.95),int(b*.06):int(b*.94)]; np.save(f'../out/scr{n}_{flip}.npy',q.astype(np.float16)); out.append(((q>.5).mean(),(q>.85).mean(),lineiness(q)))
    print('%3d  as scanned: strokes %.4f strong %.4f lines %.2f | mirrored: strokes %.4f strong %.4f lines %.2f %s'%(n,*out[0],*out[1],'  <== own side' if out[0][1]>2*out[1][1] and out[0][1]>.004 else ('  (show-through)' if out[1][1]>2*out[0][1] and out[1][1]>.004 else '')),flush=True)
