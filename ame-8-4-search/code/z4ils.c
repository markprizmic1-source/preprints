#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
static int S_[35][4],Sc_[35][4],nc=0; static int G[8][8];
static uint64_t rs=88172645463325252ULL; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int cutex(int k){ unsigned char seen[256]={0}; int cnt=0;
  for(int y=0;y<256;y++){int v=0; for(int i=0;i<4;i++){int s=0; for(int j=0;j<4;j++) s+=G[S_[k][i]][Sc_[k][j]]*((y>>(2*j))&3); v|=(s&3)<<(2*i);} if(!seen[v]){seen[v]=1;cnt++;}}
  return 256/cnt-1;}
static int excess(){int e=0; for(int k=0;k<35;k++) e+=cutex(k); return e;}
int main(int argc,char**argv){ double budget=atof(argv[1]); rs^=(uint64_t)atoi(argv[2])*0x9E3779B97F4A7C15ULL;
  for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++){int in[8]={0};in[0]=in[a]=in[b]=in[c]=1;int x=0,y=0;for(int p=0;p<8;p++){if(in[p])S_[nc][x++]=p;else Sc_[nc][y++]=p;}nc++;}
  for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){G[i][j]=G[j][i]=rnd()%4;}
  int e=excess(),best=e,BG[8][8]; for(int i=0;i<8;i++)for(int j=0;j<8;j++)BG[i][j]=G[i][j];
  clock_t t0=clock(); long kicks=0; int hist[200]={0};
  while((double)(clock()-t0)/CLOCKS_PER_SEC<budget){
    int improved=1;
    while(improved){ improved=0;
      for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)for(int v=0;v<4;v++){ if(v==G[i][j]) continue; int old=G[i][j]; G[i][j]=G[j][i]=v; int e2=excess();
          if(e2<e){e=e2;improved=1;} else if(e2==e && (rnd()&3)==0){} else {G[i][j]=G[j][i]=old;} } }
    if(e<200) hist[e]++;
    if(e<best){best=e; for(int i=0;i<8;i++)for(int j=0;j<8;j++)BG[i][j]=G[i][j]; printf("[%.0fs] kicks %ld best %d\n",(double)(clock()-t0)/CLOCKS_PER_SEC,kicks,best); fflush(stdout);}
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)G[i][j]=BG[i][j];
    int k=1+rnd()%4; for(int s=0;s<k;s++){int i=rnd()%8,j=rnd()%8; if(i!=j){int v=rnd()%4; G[i][j]=G[j][i]=v;}}
    e=excess(); kicks++;
    if(kicks%3000==0){ for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){G[i][j]=G[j][i]=rnd()%4;} e=excess(); }
  }
  printf("Z4 kicks %ld best %d hist:",kicks,best); for(int i=0;i<200;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\n");}
