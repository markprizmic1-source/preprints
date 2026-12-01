// r-regular, girth>=g, minimize ordered pairs at distance > D. init edge list from file (n r edges), or random.
// usage: rsearch r g D n seed iters [initfile]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MAXN 128
#define MAXR 8
int n,r,g,D; int adj[MAXN][MAXR]; int badj[MAXN][MAXR];
static uint64_t rs; static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int has(int a,int b){ for(int i=0;i<r;i++) if(adj[a][i]==b) return 1; return 0; }
void repl(int a,int old,int nw){ for(int i=0;i<r;i++) if(adj[a][i]==old){adj[a][i]=nw;return;} }
int depthlim; // (g-1)/2 : ball of radius floor((g-1)/2) must be a tree, plus odd check
int ok_local(int s){ // no cycle of length < g through s
 int dist[MAXN],par[MAXN],q[MAXN]; for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0; q[t++]=s; dist[s]=0; par[s]=-1;
 while(h<t){int v=q[h++]; for(int i=0;i<r;i++){int w=adj[v][i]; if(w==par[v]) continue; if(dist[w]>=0){ if(dist[v]+dist[w]+1<g) return 0; continue;} if(2*(dist[v]+1)>=g) continue; dist[w]=dist[v]+1; par[w]=v; q[t++]=w;}}
 return 1; }
long far(){ long f=0; int dist[MAXN],q[MAXN]; for(int s=0;s<n;s++){ for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0;q[t++]=s;dist[s]=0; while(h<t){int v=q[h++]; for(int i=0;i<r;i++){int w=adj[v][i]; if(dist[w]<0){dist[w]=dist[v]+1; if(dist[w]>D) f+=dist[w]-D; q[t++]=w;}}} if(t<n) return 1L<<30; } return f; }
int main(int argc,char**argv){ r=atoi(argv[1]); g=atoi(argv[2]); D=atoi(argv[3]); n=atoi(argv[4]); rs=atoll(argv[5])*0x9E3779B97F4A7C15ULL+11; long iters=atol(argv[6]);
 int deg[MAXN]={0};
 if(argc>7){ FILE*f=fopen(argv[7],"r"); int a,b; while(fscanf(f,"%d %d",&a,&b)==2){ adj[a][deg[a]++]=b; adj[b][deg[b]++]=a; } fclose(f);
   for(int v=0;v<n;v++) if(deg[v]!=r){fprintf(stderr,"bad degree %d\n",v); return 1;} }
 else { for(;;){ memset(deg,0,sizeof deg); int pts[MAXN*MAXR],np=0; for(int v=0;v<n;v++)for(int k=0;k<r;k++)pts[np++]=v; int ok=1;
  for(int i=np-1;i>0;i--){int j=rnd()%(i+1);int t=pts[i];pts[i]=pts[j];pts[j]=t;}
  for(int i=0;i<np;i+=2){int a=pts[i],b=pts[i+1]; if(a==b){ok=0;break;} for(int k=0;k<deg[a];k++) if(adj[a][k]==b) ok=0; if(!ok)break; adj[a][deg[a]++]=b; adj[b][deg[b]++]=a;} if(ok) break; } }
 long bad=0; for(int v=0;v<n;v++) bad+=!ok_local(v);
 for(long it=0; bad>0 && it<100000000; it++){
  int a=rnd()%n, b=adj[a][rnd()%r], c=rnd()%n, d=adj[c][rnd()%r]; if(a==c||a==d||b==c||b==d) continue;
  if(rnd()&1){int t=c;c=d;d=t;} if(has(a,c)||has(b,d)) continue;
  repl(a,b,c);repl(b,a,d);repl(c,d,a);repl(d,c,b);
  long nb=0; for(int v=0;v<n;v++) nb+=!ok_local(v);
  if(nb<=bad || (rnd()%1000)<3){ bad=nb; } else { repl(a,c,b);repl(b,d,a);repl(c,a,d);repl(d,b,c); }
 }
 if(bad){ printf("phase1 failed\n"); return 0; }
 long cur=far(), best=cur; double T=2.0; memcpy(badj,adj,sizeof adj);
 for(long it=0; it<iters && cur>0; it++){
  int a=rnd()%n, b=adj[a][rnd()%r], c=rnd()%n, d=adj[c][rnd()%r]; if(a==c||a==d||b==c||b==d) continue;
  if(rnd()&1){int t=c;c=d;d=t;} if(has(a,c)||has(b,d)) continue;
  repl(a,b,c);repl(b,a,d);repl(c,d,a);repl(d,c,b);
  if(!ok_local(a)||!ok_local(b)||!ok_local(c)||!ok_local(d)){ repl(a,c,b);repl(b,d,a);repl(c,a,d);repl(d,b,c); continue; }
  long nf=far();
  if(nf<=cur || exp((cur-nf)/T) > (rnd()%1000000)/1e6){ cur=nf; if(cur<best){best=cur; memcpy(badj,adj,sizeof adj);} }
  else { repl(a,c,b);repl(b,d,a);repl(c,a,d);repl(d,b,c); }
  T*=0.999997; if(T<0.15)T=0.15;
 }
 printf("r=%d g=%d D=%d n=%d seed=%s best=%ld final=%ld\n",r,g,D,n,argv[5],best,cur);
 if(best<=2){ printf("EDGES"); for(int v=0;v<n;v++)for(int i=0;i<r;i++)if(v<badj[v][i])printf(" %d-%d",v,badj[v][i]); printf("\n"); }
}
