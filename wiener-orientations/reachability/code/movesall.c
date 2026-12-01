// For each p2-min orientation with Lambda>0: does some single arc reversal or vertex source/sink flip give p2'=pi and Lambda'<Lambda ?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n,m,eu[64],ev[64]; static set adjG[32],out[32],in_[32];
static void parse_g6(const char*s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static int p2(void){ int c=0; for(int s=0;s<n;s++){ set d2=0; for(set f=out[s];f;f&=f-1) d2|=out[__builtin_ctz(f)]; d2&=~out[s]; d2&=~(1u<<s); c+=__builtin_popcount(d2);} return c; }
static int Lam(void){ int L=0; for(int s=0;s<n;s++){ set d1=out[s],d2=0; for(set f=d1;f;f&=f-1) d2|=out[__builtin_ctz(f)]; set d3=0; for(set f=d2;f;f&=f-1) d3|=out[__builtin_ctz(f)]; L+=__builtin_popcount(d3 & ~(d1|d2|(1u<<s))); } return L; }
static void setmask(long long mask){ for(int i=0;i<n;i++){out[i]=0;in_[i]=0;} for(int e=0;e<m;e++){int a=eu[e],b=ev[e]; if(mask>>e&1){int t=a;a=b;b=t;} out[a]|=1u<<b; in_[b]|=1u<<a;} }
static long long tomask(void){ long long mk=0; for(int e=0;e<m;e++) if(out[ev[e]]>>eu[e]&1) mk|=1LL<<e; return mk; }
int main(){ char line[512]; long long tot=0,stuck=0,checked=0;
 while(fgets(line,sizeof line,stdin)){ char g6[64]; sscanf(line,"%63s",g6); parse_g6(g6); tot++;
  long long N=1LL<<m; int pi=1<<30; for(long long mk=0;mk<N;mk+=1){ if(mk>>(m-1)&1) break; setmask(mk); int P=p2(); if(P<pi)pi=P; }
  for(long long mk=0;mk<N;mk++){ setmask(mk); int P0=p2(); int L=Lam(); if(!L) continue; checked++;
   int ok=0;
   for(int e=0;e<m&&!ok;e++){ setmask(mk^(1LL<<e)); {int P1=p2(); if(P1<P0 || (P1==P0 && Lam()<L)) ok=1;} }
   for(int v=0;v<n&&!ok;v++) for(int t=0;t<2&&!ok;t++){ setmask(mk); long long mk2=mk; for(int e=0;e<m;e++){ if(eu[e]!=v&&ev[e]!=v) continue; int w=eu[e]==v?ev[e]:eu[e]; int vOut=(out[v]>>w)&1; if((t==0 && !vOut)||(t==1 && vOut)) mk2^=1LL<<e; } setmask(mk2); {int P1=p2(); if(P1<P0 || (P1==P0 && Lam()<L)) ok=1;} }
   if(!ok){ stuck++; if(stuck<20) printf("STUCK %s mask=%lld p2=%d L=%d\n",g6,mk,P0,L); }
  } }
 printf("tot=%lld checked=%lld stuck=%lld\n",tot,checked,stuck);}
