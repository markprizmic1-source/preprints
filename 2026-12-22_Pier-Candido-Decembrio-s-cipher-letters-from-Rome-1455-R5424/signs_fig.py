# schematic drawings (own work, not images of the document)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Arc
fig,axs=plt.subplots(1,7,figsize=(7.2,1.35))
K=dict(color='black',lw=2.0,solid_capstyle='round',solid_joinstyle='round')
def circ(ax,x,y,r,**k): t=np.linspace(0,2*np.pi,60); ax.plot(x+r*np.cos(t),y+r*np.sin(t),**K)
lab=['stroke right\n= c','stroke left\n= h','4-shaped\n= b','plain cross\n= no value','one bar\n= l','two bars\n= m','open v\n= x (10)']
for a in axs: a.set_xlim(-1.3,1.3); a.set_ylim(-1.3,1.25); a.set_aspect('equal'); a.axis('off')
a=axs[0]; circ(a,-0.35,-0.1,0.38); a.plot([-0.35,0.95],[0.28,0.34],**K)
a=axs[1]; circ(a,0.35,-0.1,0.38); a.plot([0.35,-0.95],[0.28,0.34],**K)
a=axs[2]; a.plot([0.1,0.1],[0.85,-1.0],**K); a.plot([-0.75,0.9],[0.0,0.0],**K); t=np.linspace(0,np.pi/2,20); a.plot([-0.75,-0.55,-0.2,0.1],[0.0,0.35,0.5,0.42],**K)
a=axs[3]; a.plot([0,0],[0.75,-0.75],**K); a.plot([-0.75,0.75],[0,0],**K)
for i,n in ((4,1),(5,2)):
    a=axs[i]; a.plot([-0.1,-0.1],[0.8,-1.1],**K); th=np.linspace(np.pi/2,-np.pi/2,30); a.plot(-0.1+0.5*np.cos(th),0.45+0.33*np.sin(th),**K)
    for y in ([-0.62] if n==1 else [-0.42,-0.78]): a.plot([-0.7,0.55],[y-0.04,y+0.03],**K)
a=axs[6]; a.plot([-0.5,-0.3,0.0,0.3,0.5],[0.45,-0.2,-0.45,-0.2,0.45],**K)
for a,l in zip(axs,lab): a.text(0,-1.75,l,ha='center',va='top',fontsize=8,family='DejaVu Serif')
plt.subplots_adjust(left=0.01,right=0.99,top=0.99,bottom=0.30,wspace=0.05)
fig.savefig('signs.pdf'); fig.savefig('signs.png',dpi=160)
