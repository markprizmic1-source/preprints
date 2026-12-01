// Rmin = min over orientations of #reachable ordered pairs (u!=v); only acyclic needed.
// Prints g6 n m Wmin? no: reads lines "g6 ... Wmin=X" and checks Wmin == 2*Rmin - m.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n,m,eu[64],ev[64]; static set adjG[32],out[32]; static long long best;
static void parse_g6(const char*s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static void closure(set*reach){for(int s=0;s<n;s++){set seen=0,front=1u<<s;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;seen|=nx;front=nx;}reach[s]=seen&~(1u<<s);}}
static long long cntAll;
static void rec(int e){ set reach[32]; closure(reach); long long R=0; for(int u=0;u<n;u++)R+=__builtin_popcount(reach[u]);
 long long lb = R;
 if(lb>=best) return; if(e==m){ best=R; return; }
 int a=eu[e],b=ev[e]; for(int t=0;t<2;t++){ if(e==0&&t==1)break; int s=t?b:a,d=t?a:b; if(reach[d]>>s&1) continue; out[s]|=1u<<d; rec(e+1); out[s]&=~(1u<<d);} }
int main(){ char line[512]; long long tot=0,bad=0; while(fgets(line,sizeof line,stdin)){ char g6[64]; long long Wmin=-1; sscanf(line,"%63s",g6); char*p=strstr(line,"Wmin="); if(p) Wmin=atoll(p+5);
 parse_g6(g6); for(int i=0;i<n;i++)out[i]=0; best=1LL<<60; rec(0); tot++;
 if(Wmin!=2*best-m){ bad++; printf("FAIL %s m=%d Wmin=%lld Rmin=%lld 2R-m=%lld\n",g6,m,Wmin,best,2*best-m);} }
 printf("tot=%lld fail=%lld\n",tot,bad);}
