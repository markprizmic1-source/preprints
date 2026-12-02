// count labelled multisets of 8 elements (zero/point/line subspaces of PG(3,2)) with <=3 per hyperplane and spanning F2^4
#include <stdio.h>
#include <stdlib.h>
int NE,NH,mask[64],nv[64],vec[64][3];
int cnt[16]; long long total=0; int chosen[8];
static int rankof(int k){int basis[4],nb=0;for(int a=0;a<k;a++){int e=chosen[a];for(int b=0;b<nv[e];b++){int v=vec[e][b];for(int c=0;c<nb;c++){int x=v^basis[c];if(x<v)v=x;}if(v){basis[nb++]=v;}}}return nb;}
static void dfs(int start,int k){
  if(k==8){ if(rankof(8)==4) total++; return; }
  for(int e=start;e<NE;e++){
    int m=mask[e],ok=1;
    for(int h=0;h<NH;h++) if(((m>>h)&1) && cnt[h]>=3){ok=0;break;}
    if(!ok) continue;
    for(int h=0;h<NH;h++) if((m>>h)&1) cnt[h]++;
    chosen[k]=e; dfs(e,k+1);
    for(int h=0;h<NH;h++) if((m>>h)&1) cnt[h]--;
  }
}
int main(){FILE*f=fopen("m4elems.txt","r");fscanf(f,"%d %d",&NE,&NH);
 for(int i=0;i<NE;i++){fscanf(f,"%d %d %d %d %d",&mask[i],&nv[i],&vec[i][0],&vec[i][1],&vec[i][2]);}
 dfs(0,0); printf("labelled valid multisets: %lld\n",total); return 0;}
