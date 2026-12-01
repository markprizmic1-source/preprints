// Search r-regular graphs on n vertices attaining the Moore-type transmission bound W_ideal.
// usage: ./anneal r n seed iters
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MAXN 128
int n,r; int adj[MAXN][16]; int deg[MAXN];
static uint64_t rs; static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int has(int a,int b){ for(int i=0;i<deg[a];i++) if(adj[a][i]==b) return 1; return 0; }
void rem(int a,int b){ for(int i=0;i<deg[a];i++) if(adj[a][i]==b){ adj[a][i]=adj[a][--deg[a]]; return; } }
void add(int a,int b){ adj[a][deg[a]++]=b; }
long W(){ long tot=0; int dist[MAXN], q[MAXN]; for(int s=0;s<n;s++){ for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0; q[t++]=s; dist[s]=0; while(h<t){int v=q[h++]; for(int i=0;i<deg[v];i++){int w=adj[v][i]; if(dist[w]<0){dist[w]=dist[v]+1; tot+=dist[w]; q[t++]=w;}}} if(t<n) return 1L<<40; } return tot/2; }
int diam(){ int D=0; int dist[MAXN], q[MAXN]; for(int s=0;s<n;s++){ for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0; q[t++]=s; dist[s]=0; while(h<t){int v=q[h++]; for(int i=0;i<deg[v];i++){int w=adj[v][i]; if(dist[w]<0){dist[w]=dist[v]+1; if(dist[w]>D)D=dist[w]; q[t++]=w;}}} } return D; }
int girth(){ int g=1000; int dist[MAXN],par[MAXN],q[MAXN]; for(int s=0;s<n;s++){ for(int i=0;i<n;i++)dist[i]=-1; int h=0,t=0;q[t++]=s;dist[s]=0;par[s]=-1; while(h<t){int v=q[h++]; for(int i=0;i<deg[v];i++){int w=adj[v][i]; if(dist[w]<0){dist[w]=dist[v]+1;par[w]=v;q[t++]=w;} else if(w!=par[v]){int c=dist[v]+dist[w]+1; if(c<g)g=c;}}}} return g; }
long ideal(){ long M=r, tot=0; long cnt=0; int i=1; long per=0; while(cnt+M < n-1){ per+=i*M; cnt+=M; M*=(r-1); i++; } per+= (long)i*(n-1-cnt); return per*n/2; }
int main(int argc,char**argv){ r=atoi(argv[1]); n=atoi(argv[2]); rs=atoll(argv[3])*2654435761ULL+1; long iters=atol(argv[4]);
 long Wid=ideal();
 // random regular graph via pairing with retries
 for(;;){ memset(deg,0,sizeof deg); int pts[MAXN*16],np=0; for(int v=0;v<n;v++)for(int k=0;k<r;k++)pts[np++]=v; int ok=1;
  for(int i=np-1;i>0;i--){int j=rnd()%(i+1);int t=pts[i];pts[i]=pts[j];pts[j]=t;}
  for(int i=0;i<np;i+=2){int a=pts[i],b=pts[i+1]; if(a==b||has(a,b)){ok=0;break;} add(a,b);add(b,a);} if(ok && W()<(1L<<40)) break; }
 long cur=W(), best=cur; double T=2.0;
 for(long it=0; it<iters && best>Wid; it++){
  int a=rnd()%n, b=adj[a][rnd()%r], c=rnd()%n, d=adj[c][rnd()%r];
  if(a==c||a==d||b==c||b==d) continue;
  int sw=rnd()&1; int x=sw?c:d, y=sw?d:c; // new edges a-x, b-y
  if(has(a,x)||has(b,y)) continue;
  rem(a,b);rem(b,a);rem(c,d);rem(d,c); add(a,x);add(x,a);add(b,y);add(y,b);
  long nw=W();
  if(nw<=cur || exp((cur-nw)/T) > (rnd()%1000000)/1e6){ cur=nw; if(cur<best){best=cur;} }
  else { rem(a,x);rem(x,a);rem(b,y);rem(y,b); add(a,b);add(b,a);add(c,d);add(d,c); }
  T*=0.99999; if(T<0.05) T=0.05;
 }
 printf("r=%d n=%d ideal=%ld best=%ld %s diam=%d girth=%d\n",r,n,Wid,cur,cur==Wid?"IDEAL":"",diam(),girth());
 if(cur==Wid){ FILE*f=stdout; printf("EDGES"); for(int v=0;v<n;v++)for(int i=0;i<deg[v];i++)if(v<adj[v][i])printf(" %d-%d",v,adj[v][i]); printf("\n"); }
}
