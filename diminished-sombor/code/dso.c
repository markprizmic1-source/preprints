// read graph6, compute DSO; track min per m; print minimizer degree multiset & mixed-edge profile
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
int n; unsigned adj[MAXN];
int parse(char*s){ int i=0; n=s[0]-63; s++; memset(adj,0,sizeof adj); int k=0,bit=5; 
 for(int j=1;j<n;j++)for(int i2=0;i2<j;i2++){ int c=s[k]-63; if((c>>bit)&1){adj[i2]|=1u<<j;adj[j]|=1u<<i2;} if(--bit<0){bit=5;k++;} } return n;}
int main(int argc,char**argv){ char line[256]; double best[600]; char bestg[600][64]; int cnt[600];
 for(int i=0;i<600;i++){best[i]=1e18;cnt[i]=0;}
 while(fgets(line,256,stdin)){ line[strcspn(line,"\n")]=0; parse(line); int d[MAXN],m=0;
  for(int i=0;i<n;i++){d[i]=__builtin_popcount(adj[i]);m+=d[i];} m/=2; double s=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1){ s+= sqrt((double)d[i]*d[i]+d[j]*d[j])/(d[i]+d[j]); }
  if(s<best[m]-1e-12){best[m]=s;strcpy(bestg[m],line);cnt[m]=1;} else if(fabs(s-best[m])<1e-12) cnt[m]++; }
 for(int m=0;m<600;m++) if(best[m]<1e17) printf("%d %.12f %.12f %d %s\n",m,best[m],best[m]-m/sqrt(2.0),cnt[m],bestg[m]);
}
