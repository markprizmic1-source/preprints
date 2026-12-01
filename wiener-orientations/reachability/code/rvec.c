// For each acyclic orientation D with a bad pair (u,z) d=3 via u->x->y->z: which canonical moves strictly decrease R?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n,m,eu[64],ev[64]; static set adjG[32],out[32],in_[32];
static void parse_g6(const char*s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static void build(long long mk){ for(int i=0;i<n;i++){out[i]=0;in_[i]=0;} for(int e=0;e<m;e++){int a=eu[e],b=ev[e]; if(mk>>e&1){int t=a;a=b;b=t;} out[a]|=1u<<b; in_[b]|=1u<<a;} }
static int Rcount(set*reach){ int R=0; for(int s=0;s<n;s++){set seen=0,front=1u<<s;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;seen|=nx;front=nx;} if(reach)reach[s]=seen; if(seen>>s&1) return -1; R+=__builtin_popcount(seen);} return R; }
static long long cur; 
static long long flipmask(long long mk,int v,int toSource){ build(mk); long long r=mk; for(int e=0;e<m;e++){ if(eu[e]!=v&&ev[e]!=v) continue; int w=eu[e]==v?ev[e]:eu[e]; int vOut=(out[v]>>w)&1; if(toSource && !vOut) r^=1LL<<e; if(!toSource && vOut) r^=1LL<<e; } return r; }
static int edgeidx(int a,int b){ for(int e=0;e<m;e++) if((eu[e]==a&&ev[e]==b)||(eu[e]==b&&ev[e]==a)) return e; return -1; }
int main(){ char line[512]; long long cnt[16]={0}, inst=0, none=0;
 while(fgets(line,sizeof line,stdin)){ char g6[64]; sscanf(line,"%63s",g6); parse_g6(g6);
  for(long long mk=0;mk<(1LL<<m);mk++){ build(mk); set reach[32]; int R=Rcount(reach); if(R<0) continue;
   // find bad paths
   for(int u=0;u<n;u++){ set d1=out[u],d2=0; for(set f=d1;f;f&=f-1) d2|=out[__builtin_ctz(f)]; d2&=~d1;
    for(set fx=d1;fx;fx&=fx-1){int x=__builtin_ctz(fx); for(set fy=out[x];fy;fy&=fy-1){int y=__builtin_ctz(fy); for(set fz=out[y];fz;fz&=fz-1){int z=__builtin_ctz(fz);
      if((d1|d2)>>z&1) continue; // not bad
      inst++; int any=0; long long cand[7]; cand[0]=flipmask(mk,x,1); cand[1]=flipmask(mk,x,0); cand[2]=flipmask(mk,y,1); cand[3]=flipmask(mk,y,0); cand[4]=mk^(1LL<<edgeidx(x,y)); cand[5]=flipmask(mk,u,0); cand[6]=flipmask(mk,z,1);
      printf("V"); for(int c=0;c<7;c++){ build(cand[c]); int R2=Rcount(0); printf(" %d", R2<0?999:R2-R); if(R2>=0 && R2<R){cnt[c]++; any=1;} } printf("\n");
      if(!any){ none++; if(none<10) printf("NONE %s mk=%lld u%d x%d y%d z%d R=%d\n",g6,mk,u,x,y,z,R); }
      build(mk);
    }}}}
  }}
 printf("instances=%lld none=%lld | xsrc %lld xsink %lld ysrc %lld ysink %lld revxy %lld usink %lld zsrc %lld\n",inst,none,cnt[0],cnt[1],cnt[2],cnt[3],cnt[4],cnt[5],cnt[6]);}
