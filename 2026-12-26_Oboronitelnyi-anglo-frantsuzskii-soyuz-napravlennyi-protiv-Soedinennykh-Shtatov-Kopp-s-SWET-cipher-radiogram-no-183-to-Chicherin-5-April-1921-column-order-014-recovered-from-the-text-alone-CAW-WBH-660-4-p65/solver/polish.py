import subprocess,sys
def scores(ctf,orders):
    inp='\n'.join(','.join(map(str,o)) for o in orders)+'\n'
    out=subprocess.run(['./sa4',ctf,'0','0','0','0','0'],input=inp,capture_output=True,text=True,env={'BATCH':'1'}).stdout.split()
    return list(map(float,out))
def to_order(useq,W):
    o=[None]*W
    for k,(a,b) in enumerate(useq): o[a]=2*k; o[b]=2*k+1
    return o
def polish(ctf,useq,W,nL):
    cur=useq[:]; cs=scores(ctf,[to_order(cur,W)])[0]
    while True:
        cands=[]
        n=len(cur)
        for i in range(n):
            for j in range(i+1,n+1):
                seg=cur[i:j]; rest=cur[:i]+cur[j:]
                for k in range(len(rest)+1):
                    if k==i: continue
                    c=rest[:k]+seg+rest[k:]
                    if all(c[q] in cur[:nL] for q in range(nL)): cands.append(c)
                # flip unit internal order
        for i in range(n):
            c=cur[:]; c[i]=(c[i][1],c[i][0]); cands.append(c)
        sc=scores(ctf,[to_order(c,W) for c in cands])
        b=max(range(len(sc)),key=lambda t:sc[t])
        if sc[b]<=cs+1e-6: return cs,cur
        cs,cur=sc[b],cands[b]
