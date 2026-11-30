import numpy as np, random, sys, time
from pstab import *
n=8; nq=16; rng=random.Random(int(sys.argv[1])); budget=float(sys.argv[2])
cuts=[[0,3,1,4],[0,3,2,6],[0,3,5,7]]
sup=[]
for c in cuts: sup.append(c); sup.append([p for p in range(8) if p not in c])
def rand_on(pairs):
    x=z=0
    for p in pairs:
        c=rng.randrange(1,16); x|=(c&3)<<(2*p); z|=(c>>2)<<(2*p)
    return pack(x,z,nq)
def elems(gens):
    els=span_elements(gens)
    ex=np.array([unpack(e,nq)[0] for e in els],dtype=np.uint64); ez=np.array([unpack(e,nq)[1] for e in els],dtype=np.uint64)
    return ex,ez
best=0; t0=time.time(); tries=0; hist={}
while time.time()-t0<budget:
    tries+=1
    gens=[]; ok=True
    for s in sup:
        for _ in range(200):
            g=rand_on(s)
            if all(sp(g,h,nq)==0 for h in gens): gens.append(g); break
        else: ok=False; break
    if not ok: continue
    ex,ez=elems(gens); w=pweight(ex,ez,n)
    # allowed: identity, the 6 planted elements (weight 4); everything else must be weight>=5
    if (w[1:]<4).any() or np.sum(w==4)!=6: continue
    # check independence (6 generators -> 64 elements distinct)
    if len(set(zip(ex.tolist(),ez.tolist())))!=64: continue
    t=0
    while len(gens)<16 and t<4000:
        t+=1; g=rng.getrandbits(32)
        if any(sp(g,s,nq) for s in gens): continue
        gx,gz=unpack(g,nq); cx=ex^np.uint64(gx); cz=ez^np.uint64(gz)
        if (pweight(cx,cz,n)<5).any(): continue
        gens.append(g); ex=np.concatenate([ex,cx]); ez=np.concatenate([ez,cz])
    hist[len(gens)]=hist.get(len(gens),0)+1
    if len(gens)>best: best=len(gens); print(f"[{time.time()-t0:.0f}s] reached r={best}",flush=True)
    if len(gens)==16: print("FOUND type-II stabilizer state with defect 3"); break
print('tries',tries,'r hist',sorted(hist.items()))
