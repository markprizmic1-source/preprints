#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
static int cuts[35][4],nc=0; static int G[8][8];
static uint64_t rs=88172645463325252ULL; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int cutex(int k){ int S[4],Sc[4],a=0,b=0,in[8]={0}; for(int j=0;j<4;j++) in[cuts[k][j]]=1;
  for(int p=0;p<8;p++){ if(in[p]) S[a++]=p; else Sc[b++]=p; }
  unsigned char seen[256]={0}; int cnt=0;
  for(int y=0;y<256;y++){ int v=0; for(int i=0;i<4;i++){ int s=0; for(int j=0;j<4;j++) s+=G[S[i]][Sc[j]]*((y>>(2*j))&3); v|=(s&3)<<(2*i);} if(!seen[v]){seen[v]=1;cnt++;} }
  return 256/cnt-1; }
static int excess(){int e=0; for(int k=0;k<35;k++) e+=cutex(k); return e;}
int main(int argc,char**argv){ double budget=atof(argv[1]); rs^=(uint64_t)atoi(argv[2])*0x9E3779B97F4A7C15ULL;
  for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++){cuts[nc][0]=0;cuts[nc][1]=a;cuts[nc][2]=b;cuts[nc][3]=c;nc++;}
  int best=1<<30; long restarts=0; int hist[600]={0}; clock_t t0=clock();
  while((double)(clock()-t0)/CLOCKS_PER_SEC<budget){ restarts++;
    for(int i=0;i<8;i++){G[i][i]=0; for(int j=i+1;j<8;j++){G[i][j]=G[j][i]=rnd()%4;}}
    int e=excess(); long iters=60000; double T0=3;
    for(long it=0;it<iters;it++){ int i=rnd()%8,j=rnd()%8; if(i==j) continue; int old=G[i][j]; int nw=(old+1+rnd()%3)%4; G[i][j]=G[j][i]=nw;
      int e2=excess(); double T=T0*(1.0-(double)it/iters)+0.01;
      if(e2<=e || (double)(rnd()%1000000)/1e6<exp(-(e2-e)/T)) e=e2; else G[i][j]=G[j][i]=old;
      if(e<best){best=e; printf("[%.0fs] restart %ld best %d\n",(double)(clock()-t0)/CLOCKS_PER_SEC,restarts,best); fflush(stdout);} }
    if(e<600) hist[e]++; }
  printf("Z4 restarts %ld hist:",restarts); for(int i=0;i<600;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\nbest %d\n",best); }
