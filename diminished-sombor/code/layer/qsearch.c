// anneal over graphs H (n vertices, k edges, max deg <= n-2) minimizing Q(H) - M2; also report exact eps/c
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n,q,s,k; int A[80][80]; int h[80];
double g(double a,double b){ if(a==b) return 0; return sqrt(a*a+b*b)/(a+b)-1/sqrt(2);}
long Q(){ long t=0; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(!A[u][v]){ long d=h[u]-h[v]; t+=d*d;} return t;}
double eps(){ double c=g(n-1-q,n-q),t=0; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(!A[u][v]) t+=g(n-1-h[u],n-1-h[v]); return t/c;}
unsigned long long rs; unsigned rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs>>11; }
int connG(){ // complement connected
 int seen[80]={0},st[80],sp=0; seen[0]=1; st[sp++]=0; int c=1; while(sp){int u=st[--sp]; for(int v=0;v<n;v++) if(v!=u && !A[u][v] && !seen[v]){seen[v]=1;c++;st[sp++]=v;}} return c==n;}
int main(int argc,char**argv){ n=atoi(argv[1]); q=atoi(argv[2]); s=atoi(argv[3]); rs=atoll(argv[4])*7919+13; long it=atol(argv[5]);
 k=(q*n-s)/2; int r=n-1-q; long M2a=(long)s*(r+2-s), M2b=(long)(n-s)*(r+1-n+s); long M2=M2a>M2b?M2a:M2b;
 // random start
 int e=0; while(e<k){ int u=rnd()%n,v=rnd()%n; if(u==v||A[u][v]) continue; if(h[u]>=n-2||h[v]>=n-2) continue; A[u][v]=A[v][u]=1; h[u]++;h[v]++; e++; }
 long cur=Q(); long best=cur; double T=3.0;
 for(long i=0;i<it;i++){ T=3.0*(1-(double)i/it)+0.01;
   // move: remove random edge, add random non-edge
   int u,v,x,y; do{u=rnd()%n;v=rnd()%n;}while(u==v||!A[u][v]);
   do{x=rnd()%n;y=rnd()%n;}while(x==y||A[x][y]);
   A[u][v]=A[v][u]=0;h[u]--;h[v]--; A[x][y]=A[y][x]=1;h[x]++;h[y]++;
   int ok = h[x]<=n-2 && h[y]<=n-2;
   long nq= ok? Q():1L<<50;
   if(ok && (nq<=cur || exp((cur-nq)/T) > (rnd()%1000000)/1e6) && connG()){ cur=nq; if(cur<best){best=cur;} }
   else { A[x][y]=A[y][x]=0;h[x]--;h[y]--; A[u][v]=A[v][u]=1;h[u]++;h[v]++; }
 }
 printf("n=%d q=%d s=%d M2=%ld bestQ=%ld %s\n",n,q,s,M2,best,best<M2?"QFAIL":"");
}
