import sys
from polish import scores
def cpol(ctf,order,fixed=()):
    W=len(order); seq=[None]*W
    for s,c in enumerate(order): seq[c]=s      # seq[col]=slot
    def to_o(sq):
        o=[None]*W
        for c,s in enumerate(sq): o[s]=c
        return o
    cur=seq[:]; cs=scores(ctf,[to_o(cur)])[0]
    mov=[k for k in range(W) if k not in fixed]
    while True:
        cands=[]
        for i in mov:
            for j in mov:
                if j<=i: continue
                c=cur[:]; c[i],c[j]=c[j],c[i]; cands.append(c)
        lo,hi=min(mov),max(mov)+1
        for i in range(lo,hi):
            for j in range(i+1,min(hi,i+8)+1):
                seg=cur[i:j]; rest=cur[lo:i]+cur[j:hi]
                for k in range(len(rest)+1):
                    if k==i-lo: continue
                    c=cur[:lo]+rest[:k]+seg+rest[k:]+cur[hi:]; cands.append(c)
        sc=scores(ctf,[to_o(c) for c in cands]); b=max(range(len(sc)),key=lambda t:sc[t])
        if sc[b]<=cs+1e-6: return cs,to_o(cur)
        cs,cur=sc[b],cands[b]; print('%.4f'%cs,flush=True,file=sys.stderr)
if __name__=='__main__':
    ctf=sys.argv[1]; o=list(map(int,sys.argv[2].split(','))); fx=tuple(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else ()
    s,o=cpol(ctf,o,fx); print('%.4f'%s, ','.join(map(str,o)))
