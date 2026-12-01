// anneal over connected graphs (n,m) minimizing eps=DSO-m/sqrt2; report eps/c vs M2 (c=g(r,r+1))
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n,m,A[80][80],d[80];
double g(double a,double b){ double k=fabs(b-a)/(a+b); double t=k*k; return (t/(1+sqrt(1+t)))/sqrt(2);}
unsigned long long rs; unsigned rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }
double eps(){ double t=0; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(A[u][v]) t+=g(d[u],d[v]); return t;}
int conn(){ int seen[80]={0},st[80],sp=0,c=1; seen[0]=1; st[sp++]=0; while(sp){int u=st[--sp]; for(int v=0;v<n;v++) if(A[u][v]&&!seen[v]){seen[v]=1;c++;st[sp++]=v;}} return c==n;}
int main(int argc,char**argv){ n=atoi(argv[1]); int q=atoi(argv[2]); int s=atoi(argv[3]); rs=atoll(argv[4])*7919+1; long it=atol(argv[5]);
 int r=n-1-q; if(((long)r*n+s)%2){printf("parity\n");return 0;} m=(r*n+s)/2;
 double c=g(r,r+1); long M2a=(long)s*(r+2-s), M2b=(long)(n-s)*(r+1-n+s); long M2=M2a>M2b?M2a:M2b;
 // start: complete graph minus random edges
 for(int u=0;u<n;u++) for(int v=0;v<n;v++) A[u][v]=(u!=v);
 int e=n*(n-1)/2; while(e>m){int u=rnd()%n,v=rnd()%n; if(u!=v&&A[u][v]){A[u][v]=A[v][u]=0;e--;}}
 for(int u=0;u<n;u++){d[u]=0;for(int v=0;v<n;v++)d[u]+=A[u][v];}
 if(!conn()){printf("disconnected start\n");return 0;}
 double cur=eps(), best=cur; double T=0.01*c*M2+1e-9;
 for(long i=0;i<it;i++){ double TT=T*(1-(double)i/it)+1e-12;
   int u,v,x,y; do{u=rnd()%n;v=rnd()%n;}while(u==v||!A[u][v]); do{x=rnd()%n;y=rnd()%n;}while(x==y||A[x][y]);
   A[u][v]=A[v][u]=0;d[u]--;d[v]--;A[x][y]=A[y][x]=1;d[x]++;d[y]++;
   double nw=eps();
   if((nw<=cur || exp((cur-nw)/TT) > (rnd()%1000000)/1e6) && conn()){ cur=nw; if(cur<best)best=cur; }
   else { A[x][y]=A[y][x]=0;d[x]--;d[y]--;A[u][v]=A[v][u]=1;d[u]++;d[v]++; }
 }
 printf("n=%d q=%d s=%d M2=%ld best_eps/c=%.6f %s\n",n,q,s,M2,best/c, best/c<M2-1e-6?"BELOW":"");
}
