#include <stdlib.h>
/* brute.c -- independent check. For each graph (g6, stdin) enumerate ALL 2^m
 * orientations (cyclic included), compute R(D) and W(D) by BFS
 * (W = sum over ordered reachable pairs of directed distance; unreachable = 0).
 * Prints: g6 m Rmin Wmin  flags: ident (Wmin==2Rmin-m), cycW (some W-minimizer cyclic)
 */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
static int n,m,eu[64],ev[64]; static uint32_t adj[16];
static void parse(const char*s){ const unsigned char*p=(const unsigned char*)s; n=*p++-63;
 for(int i=0;i<n;i++)adj[i]=0; int x=0,bit=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(!bit){x=*p++-63;bit=6;} bit--; if(x>>bit&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} }
 m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1){eu[m]=i;ev[m]=j;m++;} }
int main(){ char line[256]; long long tot=0,bad=0;
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
  long Rmin=1<<30,Wmin=1<<30; int cycW=0;
  for(uint64_t mask=0; mask<(1ULL<<m); mask++){
    uint32_t out[16]={0};
    for(int e=0;e<m;e++){ if(mask>>e&1) out[ev[e]]|=1u<<eu[e]; else out[eu[e]]|=1u<<ev[e]; }
    long R=0,W=0; int cyc=0;
    for(int s=0;s<n;s++){ uint32_t seen=1u<<s, fr=1u<<s; int d=0;
      while(fr){ uint32_t nf=0, f=fr; while(f){int x=__builtin_ctz(f); f&=f-1; nf|=out[x];}
        if(nf>>s&1) cyc=1;
        nf&=~seen; d++; seen|=nf; fr=nf; int c=__builtin_popcount(nf); R+=c; W+=(long)c*d; } }
    if(R<Rmin) Rmin=R;
    if(W<Wmin){ Wmin=W; cycW=cyc; } else if(W==Wmin && cyc) cycW=1;
  }
  tot++; int ident=(Wmin==2*Rmin-m);
  if(!ident||cycW) bad++; if(!ident||cycW||getenv("ALL")){ printf("%s m=%d Rmin=%ld Wmin=%ld ident=%d cycW=%d\n",line,m,Rmin,Wmin,ident,cycW); }
 }
 fprintf(stderr,"graphs=%lld exceptions=%lld\n",tot,bad); }
