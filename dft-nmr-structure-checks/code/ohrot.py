# Diagnostic: average over the three staggered C7-OH rotamers of the dominant conformer (PBE/6-31G*), paralemnanoid B
import json, sys, numpy as np, warnings; warnings.filterwarnings('ignore')
from pipe import gfn2_opt, shieldings
J=json.load(open('job_val3.json')); name=J['name']; out={}
def rot(X, a, b, idx, ang):
    k=(X[b]-X[a]); k/=np.linalg.norm(k); v=X[idx]-X[b]
    v=v*np.cos(ang)+np.cross(k,v)*np.sin(ang)+k*np.dot(k,v)*(1-np.cos(ang)); Y=X.copy(); Y[idx]=X[b]+v; return Y
for lab in sys.argv[1:]:
    r=json.load(open(f'runs/{name}/{lab}.json')); Z=r['Z']; X=np.array(r['confs'][0]['xyz']).reshape(-1,3)
    O=[i for i,z in enumerate(Z) if z==8]; H=[i for i,z in enumerate(Z) if z==1]
    h,o=[(h,o) for h in H for o in O if np.linalg.norm(X[h]-X[o])<1.1][0]
    c=[i for i,z in enumerate(Z) if z==6 and np.linalg.norm(X[i]-X[o])<1.6][0]
    res=[]
    for ang in (2*np.pi/3, 4*np.pi/3):
        Y=rot(X,c,o,h,ang); y,e=gfn2_opt(Z,Y)
        y=np.array(y).reshape(-1,3); s=shieldings(Z,y)
        dih_moved=np.degrees(np.arccos(np.clip(np.dot((y[h]-y[o])/np.linalg.norm(y[h]-y[o]),(X[h]-X[o])/np.linalg.norm(X[h]-X[o])),-1,1)))
        res.append({'e_gfn2':float(e),'xyz':y.tolist(),'sigma':[float(t) for t in s],'oh_angle_from_c0':float(dih_moved)})
        print(lab, 'rotamer', round(np.degrees(ang)), 'dE(GFN2) kcal/mol %.2f'%((e-r['confs'][0]['e_gfn2'])*627.509), 'OH moved %.0f deg'%dih_moved, flush=True)
    out[lab]=res
    json.dump(out, open(f'runs/ohrot_val3_{lab}.json','w'))
