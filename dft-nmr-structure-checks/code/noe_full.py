import json, numpy as np
from pipe import boltz_sigma
def karplus(phi): c = np.cos(np.radians(phi)); return 7.76*c*c - 1.10*c + 1.40
def dih(X,a,b,c,d):
    b0=X[a]-X[b]; b1=X[c]-X[b]; b2=X[d]-X[c]; b1=b1/np.linalg.norm(b1); v=b0-b0@b1*b1; w=b2-b2@b1*b1
    return np.degrees(np.arctan2(np.cross(b1,v)@w, v@w))
sets=[('phaeoH_bicLE','bicLE_A_4R_5R_10R','A (low E)',[2,3]),('phaeoH_bicLE','bicLE_B_4S_5R_10R','B (low E)',[2,3]),
      ('phaeocaulineH','bic431_4R_5S_10R','strained 4R',None),('phaeocaulineH','bic431_4S_5S_10R','strained 4S (= published)',None)]
for name,lab,tag,swap in sets:
    r=json.load(open(f'runs/{name}/{lab}.json')); _,w=boltz_sigma(r); Z,maps,hp=r['Z'],r['maps'],r['hparent']
    # in the low-energy jobs (skeleton-0 labels) C2/C3 labels are swapped relative to the authors' numbering
    c2,c3=(3,2) if swap else (2,3)
    idx={mp:i for i,mp in enumerate(maps) if mp}
    H=lambda c:[i for i in range(len(Z)) if Z[i]==1 and hp[i]==c]
    acc={}
    for c,wt in zip(r['confs'],w):
        X=np.array(c['xyz']); dd=lambda A,B:min(np.linalg.norm(X[a]-X[b]) for a in A for b in B)
        for k,h3 in enumerate(sorted(H(c3))):
            J=sorted(karplus(dih(X,h3,idx[c3],idx[c2],h2)) for h2 in H(c2))
            vals=[dd(H(14),[h3])]+[dd([h3],[h9]) for h9 in H(9)]+J
            acc.setdefault(f'H3_{k}',np.zeros(len(vals))); acc[f'H3_{k}']+=wt*np.array(vals)
        v6=[dd(H(14),[h6]) for h6 in H(6)]; acc.setdefault('Me14-H6',np.zeros(2)); acc['Me14-H6']+=wt*np.array(v6)
        acc.setdefault('Me14-H5',np.zeros(1)); acc['Me14-H5']+=wt*np.array([dd(H(14),H(5))])
        acc.setdefault('tor',np.zeros(1)); acc['tor']+=wt*np.array([abs(dih(X,idx[14],idx[4],idx[5],H(5)[0]))])
    print(f'== {tag}')
    for k in ('H3_0','H3_1'): a=acc[k]; print(f'   {k}: d(Me14)={a[0]:.2f}  d(H9 a/b)={a[1]:.2f}/{a[2]:.2f}  J(H3,H2)={a[3]:.1f},{a[4]:.1f} Hz')
    print(f"   Me14-H6: {acc['Me14-H6'][0]:.2f}/{acc['Me14-H6'][1]:.2f}  Me14-H5: {acc['Me14-H5'][0]:.2f}  |C14-C4-C5-H5| {acc['tor'][0]:.0f} deg")
