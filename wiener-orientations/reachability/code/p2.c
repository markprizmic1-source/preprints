// For each graph: pi = min p2 over ALL orientations (brute force 2^(m-1)); among p2-minimal, check: (a) min c among them, are all c-min ones short? (b) any short p2-min exist?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n,m,eu[64],ev[64]; static set adjG[32],out[32],in_[32];
static void parse_g6(const char*s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static int p2(void){ int c=0; for(int s=0;s<n;s++){ set d2=0; for(set f=out[s];f;f&=f-1) d2|=out[__builtin_ctz(f)]; d2&=~out[s]; d2&=~(1u<<s); c+=__builtin_popcount(d2);} return c; }
static int cc(void){ int c=0; for(int v=0;v<n;v++) c+=__builtin_popcount(out[v])*__builtin_popcount(in_[v]); return c; }
static int isshort(void){ for(int s=0;s<n;s++){ set d1=out[s],d2=0; for(set f=d1;f;f&=f-1) d2|=out[__builtin_ctz(f)]; set d3=0; for(set f=d2;f;f&=f-1) d3|=out[__builtin_ctz(f)]; if(d3 & ~(d1|d2|(1u<<s))) return 0; } return 1; }
static int acyc(void){ // Kahn
 set rem=(1u<<n)-1; while(rem){ int found=0; for(set f=rem;f;f&=f-1){int v=__builtin_ctz(f); if(!(in_[v]&rem)){rem&=~(1u<<v);found=1;}} if(!found) return 0;} return 1; }
int main(int argc,char**argv){ char line[512]; long long tot=0,noShort=0,cminNotShort=0,cyclicShortMin=0;
 while(fgets(line,sizeof line,stdin)){ char g6[64]; sscanf(line,"%63s",g6); parse_g6(g6); tot++;
  int best=1<<30, bestc=1<<30; int anyShort=0; long long N=1LL<<(m-1);
  for(int pass=0;pass<2;pass++){
   for(long long mask=0;mask<N;mask++){ for(int i=0;i<n;i++){out[i]=0;in_[i]=0;}
    for(int e=0;e<m;e++){int a=eu[e],b=ev[e]; if(mask>>e&1){int t=a;a=b;b=t;} out[a]|=1u<<b; in_[b]|=1u<<a;}
    int P=p2(); if(pass==0){ if(P<best)best=P; continue; }
    if(P!=best) continue; int c=cc(); int sh=isshort();
    if(sh) anyShort=1; if(c<bestc) bestc=c; }
  }
  // third pass: among p2-min with c==bestc, all short?
  int allshort=1; for(long long mask=0;mask<N;mask++){ for(int i=0;i<n;i++){out[i]=0;in_[i]=0;}
    for(int e=0;e<m;e++){int a=eu[e],b=ev[e]; if(mask>>e&1){int t=a;a=b;b=t;} out[a]|=1u<<b; in_[b]|=1u<<a;}
    if(p2()!=best||cc()!=bestc) continue; if(!isshort()) allshort=0; }
  if(!anyShort){noShort++; printf("NOSHORT %s pi=%d\n",g6,best);} if(!allshort){cminNotShort++; printf("CMIN_NOT_SHORT %s pi=%d c=%d\n",g6,best,bestc);}
 }
 printf("tot=%lld noShort=%lld cminNotShort=%lld\n",tot,noShort,cminNotShort);}
