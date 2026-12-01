// For each graph: Rmin; count acyclic R-minimizers; count those with some reachable pair at distance >=3 ("long").
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n,m,eu[64],ev[64]; static set adjG[32],out[32]; static long long best; static long long nmin,nlong; static int phase;
static void parse_g6(const char*s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static void closure(set*reach){for(int s=0;s<n;s++){set seen=0,front=1u<<s;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;seen|=nx;front=nx;}reach[s]=seen&~(1u<<s);}}
static int haslong(void){ for(int s=0;s<n;s++){ set d1=out[s], d2=0; for(set f=d1;f;f&=f-1) d2|=out[__builtin_ctz(f)]; set near=d1|d2|(1u<<s); set seen=near, front=d2&~d1; 
   // anything reachable beyond near?
   set all=0, fr=out[s]; set vis=0; while(fr){ set nx=0; for(set f=fr;f;f&=f-1) nx|=out[__builtin_ctz(f)]; nx&=~vis; vis|=nx; fr=nx; } vis|=out[s];
   if(vis & ~near) return 1; } return 0; }
static void rec(int e){ set reach[32]; closure(reach); long long R=0; for(int u=0;u<n;u++)R+=__builtin_popcount(reach[u]);
 if(phase==0){ if(R>=best) return; } else { if(R>best) return; }
 if(e==m){ if(phase==0) best=R; else { nmin++; if(haslong()) nlong++; } return; }
 int a=eu[e],b=ev[e]; for(int t=0;t<2;t++){ if(e==0&&t==1)break; int s=t?b:a,d=t?a:b; if(reach[d]>>s&1) continue; out[s]|=1u<<d; rec(e+1); out[s]&=~(1u<<d);} }
int main(){ char line[512]; long long tot=0,allLong=0,someLong=0; while(fgets(line,sizeof line,stdin)){ char g6[64]; sscanf(line,"%63s",g6); parse_g6(g6);
 for(int i=0;i<n;i++)out[i]=0; best=1LL<<60; phase=0; rec(0); phase=1; nmin=nlong=0; rec(0); tot++;
 if(nlong==nmin){allLong++; printf("ALLLONG %s m=%d Rmin=%lld nmin=%lld\n",g6,m,best,nmin);} else if(nlong) someLong++; }
 printf("tot=%lld graphs_with_some_long_Rmin=%lld graphs_with_all_Rmin_long=%lld\n",tot,someLong,allLong);}
