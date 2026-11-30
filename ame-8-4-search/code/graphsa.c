// Simulated annealing over 16-qubit graph states (= all qubit-pair stabilizer states up to local ops on ququarts).
// excess = sum over 35 balanced pair-cuts of (2^(8-rank_F2(Gamma[S,Sc])) - 1); AME iff 0.
// Also Z4 graph states on 8 ququarts: excess = sum (256/|image of Gamma[S,Sc] over Z4| - 1).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
static int cuts[35][4], nc=0;
static uint32_t adj[16];
static uint64_t rs=88172645463325252ULL;
static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int rank8(uint8_t *rows){ int r=0; for(int c=0;c<8;c++){ int p=-1; for(int i=r;i<8;i++) if(rows[i]>>c&1){p=i;break;} if(p<0) continue; uint8_t t=rows[p]; rows[p]=rows[r]; rows[r]=t; for(int i=0;i<8;i++) if(i!=r && (rows[i]>>c&1)) rows[i]^=rows[r]; r++; } return r; }
static int cutex(int k){ int S[8],Sc[8],a=0,b=0; int in[8]={0}; for(int j=0;j<4;j++) in[cuts[k][j]]=1;
  for(int p=0;p<8;p++){ if(in[p]){S[a++]=2*p;S[a++]=2*p+1;} else {Sc[b++]=2*p;Sc[b++]=2*p+1;} }
  uint8_t rows[8]; for(int i=0;i<8;i++){ uint8_t r=0; for(int j=0;j<8;j++) if(adj[S[i]]>>Sc[j]&1) r|=1<<j; rows[i]=r; }
  return (1<<(8-rank8(rows)))-1; }
static int excess(){ int e=0; for(int k=0;k<35;k++) e+=cutex(k); return e; }
int main(int argc,char**argv){ double budget=atof(argv[1]); rs^=(uint64_t)atoi(argv[2])*0x9E3779B97F4A7C15ULL;
  for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++){cuts[nc][0]=0;cuts[nc][1]=a;cuts[nc][2]=b;cuts[nc][3]=c;nc++;}
  int best=1<<30; long restarts=0; int hist[300]={0}; clock_t t0=clock();
  while((double)(clock()-t0)/CLOCKS_PER_SEC<budget){ restarts++;
    for(int i=0;i<16;i++) adj[i]=0;
    for(int i=0;i<16;i++)for(int j=i+1;j<16;j++) if(rnd()&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}
    int e=excess(); double T0=3.0; long iters=atol(argv[3]);
    for(long it=0;it<iters;it++){ int i=rnd()%16, j=rnd()%16; if(i==j) continue;
      adj[i]^=1u<<j; adj[j]^=1u<<i; int e2=excess(); double T=T0*(1.0-(double)it/iters)+0.01;
      if(e2<=e || (double)(rnd()%1000000)/1e6 < exp(-(e2-e)/T)) e=e2; else {adj[i]^=1u<<j; adj[j]^=1u<<i;}
      if(e<best){ best=e; printf("[%.0fs] restart %ld best excess %d\n",(double)(clock()-t0)/CLOCKS_PER_SEC,restarts,best); fflush(stdout);
        if(best==0){ printf("AME graph found!\n"); for(int a=0;a<16;a++) printf("%04x ",adj[a]); printf("\n"); return 0;} }
    }
    if(e<300) hist[e]++;
  }
  printf("restarts %ld; final-excess histogram:",restarts); for(int i=0;i<300;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\nbest %d\n",best); }
