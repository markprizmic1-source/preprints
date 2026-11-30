// Iterated local search over 16-qubit graphs (qubit-pair stabilizer states up to local ops).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
static int cuts[35][8][2],nc=0; static uint32_t adj[16];
static uint64_t rs=88172645463325252ULL; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int rank8(uint8_t*r){int k=0;for(int c=0;c<8;c++){int p=-1;for(int i=k;i<8;i++)if(r[i]>>c&1){p=i;break;}if(p<0)continue;uint8_t t=r[p];r[p]=r[k];r[k]=t;for(int i=0;i<8;i++)if(i!=k&&(r[i]>>c&1))r[i]^=r[k];k++;}return k;}
static int S_[35][8],Sc_[35][8];
static int excess(){int e=0; for(int k=0;k<35;k++){uint8_t rows[8]; for(int i=0;i<8;i++){uint8_t r=0; uint32_t a=adj[S_[k][i]]; for(int j=0;j<8;j++) if(a>>Sc_[k][j]&1) r|=1<<j; rows[i]=r;} e+=(1<<(8-rank8(rows)))-1;} return e;}
int main(int argc,char**argv){ double budget=atof(argv[1]); rs^=(uint64_t)atoi(argv[2])*0x9E3779B97F4A7C15ULL;
  for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++){int in[8]={0};in[0]=in[a]=in[b]=in[c]=1;int x=0,y=0;for(int p=0;p<8;p++){if(in[p]){S_[nc][x++]=2*p;S_[nc][x++]=2*p+1;}else{Sc_[nc][y++]=2*p;Sc_[nc][y++]=2*p+1;}}nc++;}
  for(int i=0;i<16;i++)adj[i]=0; for(int i=0;i<16;i++)for(int j=i+1;j<16;j++)if(rnd()&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}
  int e=excess(), best=e; uint32_t bestadj[16]; for(int i=0;i<16;i++)bestadj[i]=adj[i];
  clock_t t0=clock(); long kicks=0; int hist[64]={0};
  while((double)(clock()-t0)/CLOCKS_PER_SEC<budget){
    // local search: first-improvement over all 120 edge flips (allow sideways moves with small prob)
    int improved=1, sideways=0;
    while(improved){ improved=0;
      int order[120],m=0; for(int i=0;i<16;i++)for(int j=i+1;j<16;j++) order[m++]=i*16+j;
      for(int t=m-1;t>0;t--){int s=rnd()%(t+1);int z=order[t];order[t]=order[s];order[s]=z;}
      for(int t=0;t<m;t++){int i=order[t]/16,j=order[t]%16; adj[i]^=1u<<j;adj[j]^=1u<<i; int e2=excess();
        if(e2<e || (e2==e && sideways<200 && (rnd()&3)==0)){ if(e2==e) sideways++; else sideways=0; e=e2; improved=(e2<e+1); if(e2<best) break; }
        else {adj[i]^=1u<<j;adj[j]^=1u<<i;} }
      if(e<best){best=e; for(int i=0;i<16;i++)bestadj[i]=adj[i]; printf("[%.0fs] kicks %ld best %d\n",(double)(clock()-t0)/CLOCKS_PER_SEC,kicks,best); fflush(stdout);
        if(best<=3){ printf("ADJ"); for(int a=0;a<16;a++) printf(" %04x",adj[a]); printf("\n"); fflush(stdout); if(best==0) return 0; } }
      if(sideways>=200) break; }
    if(e<64) hist[e]++;
    // kick: from best, flip k random edges
    for(int i=0;i<16;i++)adj[i]=bestadj[i]; int k=2+rnd()%6; for(int s=0;s<k;s++){int i=rnd()%16,j=rnd()%16; if(i!=j){adj[i]^=1u<<j;adj[j]^=1u<<i;}}
    e=excess(); kicks++;
    if(kicks%20000==0){ // occasional full restart
      for(int i=0;i<16;i++)adj[i]=0; for(int i=0;i<16;i++)for(int j=i+1;j<16;j++)if(rnd()&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} e=excess(); }
  }
  printf("kicks %ld best %d; local-opt histogram:",kicks,best); for(int i=0;i<64;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\n");
}
