// Search cubic graphs on n vertices with girth>=7 and diameter<=4 (ideal transmission).
// Moves: double-edge swaps preserving girth>=7 (rejected otherwise). Objective: number of ordered pairs at distance>=5 (weighted by d-4).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MAXN 64
int n; int adj[MAXN][3];
static uint64_t rs; static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int has(int a,int b){ return adj[a][0]==b||adj[a][1]==b||adj[a][2]==b; }
void repl(int a,int old,int nw){ for(int i=0;i<3;i++) if(adj[a][i]==old){adj[a][i]=nw;return;} }
int girth_ok_local(int s){ // no cycle of length <7 through s: BFS depth 3 must be a tree
 int dist[MAXN],par[MAXN],q[MAXN]; for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0; q[t++]=s; dist[s]=0; par[s]=-1;
 while(h<t){int v=q[h++]; if(dist[v]>=3) continue; for(int i=0;i<3;i++){int w=adj[v][i]; if(w==par[v]) continue; if(dist[w]>=0) return 0; dist[w]=dist[v]+1; par[w]=v; q[t++]=w;}}
 return 1; }
long far(){ long f=0; int dist[MAXN],q[MAXN]; for(int s=0;s<n;s++){ for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0;q[t++]=s;dist[s]=0; while(h<t){int v=q[h++]; for(int i=0;i<3;i++){int w=adj[v][i]; if(dist[w]<0){dist[w]=dist[v]+1; if(dist[w]>4) f+=dist[w]-4; q[t++]=w;}}} if(t<n) return 1L<<30; } return f; }
int girth_all(){ for(int v=0;v<n;v++) if(!girth_ok_local(v)) return 0; return 1; }
int main(int argc,char**argv){ n=atoi(argv[1]); rs=atoll(argv[2])*0x9E3779B97F4A7C15ULL+7; long iters=atol(argv[3]); double T0=argc>4?atof(argv[4]):3.0;
 // start: random cubic, then reduce short cycles greedily by swaps (objective: count of vertices failing girth + far)
 int deg[MAXN];
 for(;;){ memset(deg,0,sizeof deg); int pts[MAXN*3],np=0; for(int v=0;v<n;v++)for(int k=0;k<3;k++)pts[np++]=v; int ok=1;
  for(int i=np-1;i>0;i--){int j=rnd()%(i+1);int t=pts[i];pts[i]=pts[j];pts[j]=t;}
  for(int i=0;i<np;i+=2){int a=pts[i],b=pts[i+1]; if(a==b){ok=0;break;} for(int k=0;k<deg[a];k++) if(adj[a][k]==b) ok=0; if(!ok)break; adj[a][deg[a]++]=b; adj[b][deg[b]++]=a;} if(ok) break; }
 // phase 1: reach girth>=7 by annealing on number of bad vertices
 long bad=0; for(int v=0;v<n;v++) bad+=!girth_ok_local(v);
 for(long it=0; bad>0 && it<50000000; it++){
  int a=rnd()%n, b=adj[a][rnd()%3], c=rnd()%n, d=adj[c][rnd()%3]; if(a==c||a==d||b==c||b==d) continue;
  if(rnd()&1){int t=c;c=d;d=t;} if(has(a,c)||has(b,d)) continue;
  repl(a,b,c);repl(b,a,d);repl(c,d,a);repl(d,c,b);
  long nb=0; for(int v=0;v<n;v++) nb+=!girth_ok_local(v);
  if(nb<=bad || (rnd()%1000)<5){ bad=nb; } else { repl(a,c,b);repl(b,d,a);repl(c,a,d);repl(d,b,c); }
 }
 if(bad){ printf("n=%d phase1 failed\n",n); return 0; }
 long cur=far(), best=cur; double T=T0;
 for(long it=0; it<iters && cur>0; it++){
  int a=rnd()%n, b=adj[a][rnd()%3], c=rnd()%n, d=adj[c][rnd()%3]; if(a==c||a==d||b==c||b==d) continue;
  if(rnd()&1){int t=c;c=d;d=t;} if(has(a,c)||has(b,d)) continue;
  repl(a,b,c);repl(b,a,d);repl(c,d,a);repl(d,c,b);
  if(!girth_ok_local(a)||!girth_ok_local(b)||!girth_ok_local(c)||!girth_ok_local(d)){ repl(a,c,b);repl(b,d,a);repl(c,a,d);repl(d,b,c); continue; }
  long nf=far();
  if(nf<=cur || exp((cur-nf)/T) > (rnd()%1000000)/1e6){ cur=nf; if(cur<best)best=cur; }
  else { repl(a,c,b);repl(b,d,a);repl(c,a,d);repl(d,b,c); }
  T*=0.999995; if(T<0.1)T=0.1;
 }
 printf("n=%d seed=%s best_far=%ld final=%ld girth7=%d\n",n,argv[2],best,cur,girth_all());
 if(cur<=4){ printf("EDGES"); for(int v=0;v<n;v++)for(int i=0;i<3;i++)if(v<adj[v][i])printf(" %d-%d",v,adj[v][i]); printf("\n"); }
}
