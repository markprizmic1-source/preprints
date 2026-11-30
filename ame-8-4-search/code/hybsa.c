// Hybrid stabilizer graph states for 8 ququarts: party p has local group Z4 (t=1) or Z2^2 (t=0).
// Pair parameters: Z4-Z4: b in Z4; Z2^2-Z2^2: 2x2 binary matrix (4 bits); Z4-Z2^2: c in Z2^2 (2 bits).
// Cut excess = 256/|image| - 1, image of the bicharacter map from S^c to characters of S.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
static int cuts[35][4],nc=0; static int t[8]; static int par[8][8]; // par[p][q] meaning depends on types; for Z2-Z2 stored as M (bits m00,m01,m10,m11) for p->q
static uint64_t rs=88172645463325252ULL; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
// contribution of y_q (0..3) to character of party p
static inline int contrib(int p,int q,int y){
  if(t[p]==1&&t[q]==1) return (par[p<q?p:q][p<q?q:p]*y)&3;                         // Z4 exponent
  if(t[p]==0&&t[q]==0){ int M=par[p][q]; // vector over Z2^2: M y, bits: y=(y0,y1)
     int y0=y&1,y1=y>>1; int r0=((M&1)&y0)^(((M>>1)&1)&y1); int r1=(((M>>2)&1)&y0)^(((M>>3)&1)&y1); return r0|(r1<<1);}
  if(t[p]==1&&t[q]==0){ int c=par[p][q]; int d=((c&1)&(y&1))^(((c>>1)&1)&((y>>1)&1)); return (2*d)&3; }   // Z4 party p gets 2*(c.y)
  /* t[p]==0, t[q]==1 */ { int c=par[q][p]; int x=y&1; return x? c:0; }               // Z2^2 party p gets c*(y mod 2)
}
static int cutex(int k){ int S[4],Sc[4],a=0,b=0,in[8]={0}; for(int j=0;j<4;j++) in[cuts[k][j]]=1;
  for(int p=0;p<8;p++){ if(in[p]) S[a++]=p; else Sc[b++]=p; }
  unsigned char seen[256]={0}; int cnt=0;
  for(int y=0;y<256;y++){ int v=0; for(int i=0;i<4;i++){ int p=S[i], acc=0;
      for(int j=0;j<4;j++){ int yq=(y>>(2*j))&3; int c=contrib(p,Sc[j],yq); if(t[p]==1) acc=(acc+c)&3; else acc^=c; }
      v|=acc<<(2*i);} if(!seen[v]){seen[v]=1;cnt++;} }
  return 256/cnt-1; }
static int excess(){int e=0; for(int k=0;k<35;k++) e+=cutex(k); return e;}
static void randpar(int p,int q){ // p<q
  if(t[p]==1&&t[q]==1) par[p][q]=rnd()%4;
  else if(t[p]==0&&t[q]==0){ par[p][q]=rnd()%16; // M_pq; M_qp = transpose
     int M=par[p][q]; par[q][p]=(M&1)|(((M>>2)&1)<<1)|(((M>>1)&1)<<2)|(M&8); }
  else if(t[p]==1) par[p][q]=rnd()%4; else par[q][p]=rnd()%4; }
int main(int argc,char**argv){ double budget=atof(argv[1]); rs^=(uint64_t)atoi(argv[2])*0x9E3779B97F4A7C15ULL; int nz4=atoi(argv[3]); long iters=atol(argv[4]);
  for(int a=1;a<8;a++)for(int b=a+1;b<8;b++)for(int c=b+1;c<8;c++){cuts[nc][0]=0;cuts[nc][1]=a;cuts[nc][2]=b;cuts[nc][3]=c;nc++;}
  for(int p=0;p<8;p++) t[p]=(p<nz4);
  int best=1<<30; long restarts=0; int hist[600]={0}; clock_t t0=clock();
  while((double)(clock()-t0)/CLOCKS_PER_SEC<budget){ restarts++;
    for(int p=0;p<8;p++)for(int q=p+1;q<8;q++) randpar(p,q);
    int e=excess(); double T0=3;
    for(long it=0;it<iters;it++){ int p=rnd()%8,q=rnd()%8; if(p==q) continue; if(p>q){int s=p;p=q;q=s;}
      int sv1=par[p][q],sv2=par[q][p]; randpar(p,q); int e2=excess(); double T=T0*(1.0-(double)it/iters)+0.01;
      if(e2<=e || (double)(rnd()%1000000)/1e6<exp(-(e2-e)/T)) e=e2; else {par[p][q]=sv1;par[q][p]=sv2;}
      if(e<best){best=e; printf("[%.0fs] nz4=%d restart %ld best %d\n",(double)(clock()-t0)/CLOCKS_PER_SEC,nz4,restarts,best); fflush(stdout);
        if(best==0){printf("HYBRID AME FOUND\n"); for(int a=0;a<8;a++){for(int b=0;b<8;b++) printf("%d ",par[a][b]); printf("\n");} return 0;} } }
    if(e<600) hist[e]++; }
  printf("nz4=%d restarts %ld hist:",nz4,restarts); for(int i=0;i<600;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\nbest %d\n",best); }
