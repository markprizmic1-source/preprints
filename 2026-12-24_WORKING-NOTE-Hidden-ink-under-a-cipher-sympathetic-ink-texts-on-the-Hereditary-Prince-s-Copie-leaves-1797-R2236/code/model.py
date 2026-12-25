import torch,torch.nn as nn,torch.nn.functional as F
class B(nn.Module):
    def __init__(s,i,o):
        super().__init__(); s.a=nn.Conv2d(i,o,3,padding=1,bias=False); s.n=nn.BatchNorm2d(o); s.b=nn.Conv2d(o,o,3,padding=1,bias=False); s.m=nn.BatchNorm2d(o)
        s.r=nn.Conv2d(i,o,1) if i!=o else nn.Identity()
    def forward(s,x): return F.relu(s.m(s.b(F.relu(s.n(s.a(x)),True)))+s.r(x),True)
class U(nn.Module):
    """space-to-depth stem so the net runs at quarter resolution of the scan without losing detail"""
    def __init__(s,c=(36,64,96),inp=2):
        super().__init__(); s.i=nn.Conv2d(inp*4,c[0],3,padding=1)
        s.e=nn.ModuleList([B(c[0],c[0])]+[B(c[k],c[k+1]) for k in range(len(c)-1)])
        s.mid=B(c[-1],c[-1])
        s.d=nn.ModuleList([B(c[k+1]+c[k],c[k]) for k in range(len(c)-1)][::-1])
        s.f=B(c[0],c[0]); s.o=nn.Conv2d(c[0],4,1)
    def forward(s,x):
        x=F.relu(s.i(F.pixel_unshuffle(x,2))); sk=[]
        for k,e in enumerate(s.e):
            if k: x=F.max_pool2d(x,2)
            x=e(x); sk.append(x)
        x=s.mid(x)
        for k,d in enumerate(s.d):
            x=F.interpolate(x,scale_factor=2,mode='nearest'); x=d(torch.cat([x,sk[-2-k]],1))
        return F.pixel_shuffle(s.o(s.f(x)),2)
