# Independent check of every graph in ../data: regularity, girth, diameter, Wiener index vs the Moore-type bound W*.
import glob, os, networkx as nx
def Wstar(r,n):
    M=r; cnt=0; i=1; per=0
    while cnt+M < n-1: per+=i*M; cnt+=M; M*=(r-1); i+=1
    per+=i*(n-1-cnt); return per*n//2
here=os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(here,'..','data','*.g6'))):
    G=nx.read_graph6(f); n=G.number_of_nodes(); degs=set(dict(G.degree()).values()); r=max(degs)
    W=int(nx.wiener_index(G))
    print(f"{os.path.basename(f):28s} n={n:2d} r={r} regular={len(degs)==1} girth={nx.girth(G)} diam={nx.diameter(G)} W={W} W*={Wstar(r,n)} excess={W-Wstar(r,n)}")
