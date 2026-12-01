// read graph6 (n<=16), compute m and sigma; track min sigma per m; print with M2 for dense range
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int main(int argc,char**argv){ char line[256]; long best[200]; int N=0; for(int i=0;i<200;i++) best[i]=1L<<50;
 while(fgets(line,sizeof line,stdin)){ int n=line[0]-63; N=n; int adj[32][32]; memset(adj,0,sizeof adj); int bit=0,k=1; 
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int c=line[k+bit/6]-63; int b=(c>>(5-bit%6))&1; adj[i][j]=adj[j][i]=b; bit++; }
  int d[32]={0}; int m=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adj[i][j]){d[i]++;d[j]++;m++;}
  long sg=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adj[i][j]){ long x=d[i]-d[j]; sg+=x*x; }
  if(sg<best[m]) best[m]=sg; }
 int n=N; for(int m=0;m<=n*(n-1)/2;m++){ if(best[m]>=1L<<50) continue; int r=2*m/n, s=2*m-r*n; if(2*r<n-1||s==0) continue;
   long a=(long)s*(r+2-s), b=(long)(n-s)*(r+1-n+s); long M2=a>b?a:b;
   printf("n=%d m=%d r=%d s=%d sigma_min=%ld M2=%ld %s\n",n,m,r,s,best[m],M2,best[m]==M2?"ok":"DIFF"); } }
