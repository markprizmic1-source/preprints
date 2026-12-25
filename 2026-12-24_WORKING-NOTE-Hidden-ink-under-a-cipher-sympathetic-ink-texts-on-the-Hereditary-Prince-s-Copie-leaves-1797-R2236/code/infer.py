import sys; sys.path.insert(0,'.')
from data import *; from model import *
import torch,numpy as np,cv2
PAGES={ # name:(id,x0,x1,mask)
 '89':(177591,2290,4500,True),'90':(177592,60,2240,False),'264':(177766,40,2280,True),'265':(177767,40,2260,False),
 '269':(177771,40,2260,True),'270L':(177772,40,2230,True),'270R':(177772,2270,4500,False),'271':(177773,60,2240,False),
 '272':(177774,40,2260,True),'273':(177775,40,2240,False),'85':(177587,40,2230,False),'301':(177803,40,2250,False),'289':(177791,40,2230,False)}
def load_net(p='net.pt'):
    n=U(); n.load_state_dict(torch.load('./'+p)); n.eval(); return n
def page(name):
    i,x0,x1,mk=PAGES[name]; Y=lum(f'{R}img/{i}.jpg')[:,x0:x1]
    m=darkmask(Y) if mk else np.zeros(Y.shape,np.uint8)
    # specks and creases also masked lightly on unmasked pages: very dark small blobs
    if not mk:
        m=darkmask(Y,thr=34,dil=3)
    h,mm=prepY(Y,m); return h,mm
def run(net,h,m,tta=True):
    sd=cv2.blur((np.abs(h)*1.0),(161,161))*1.2533+.3; sd=np.maximum(sd,1.5)
    x=np.stack([np.clip(h/sd,-6,8),m]).astype(np.float32); H,W=h.shape; ph=(16-H%16)%16; pw=(16-W%16)%16
    out=np.zeros((H,W),np.float32); k=0
    with torch.no_grad():
        for dy,dx in ([(0,0),(3,5),(6,2),(1,7)] if tta else [(0,0)]):
            X=np.pad(x,((0,0),(dy,ph+16-dy),(dx,pw+16-dx)),mode='reflect'); X=X[:,:(X.shape[1]//16)*16,:(X.shape[2]//16)*16]
            p=torch.sigmoid(net(torch.from_numpy(X[None])))[0,0].numpy(); out+=p[dy:dy+H,dx:dx+W]; k+=1
    return out/k
