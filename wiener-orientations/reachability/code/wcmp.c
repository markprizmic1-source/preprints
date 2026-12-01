// For each graph: Wmin over all orientations (B&B, from orient2 logic), W3 = min W over 3-colouring orientations (S->M->T, S->T).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n, m, eu[64], ev[64]; static set adjG[32]; static set out[32]; static set allowed[32];
static long long best;
static void parse_g6(const char *s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;} if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static void closure(set*reach){for(int s=0;s<n;s++){set seen=0,front=1u<<s;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;seen|=nx;front=nx;}reach[s]=seen&~(1u<<s);}}
static long long fullW(void){long long W=0;for(int s=0;s<n;s++){set seen=1u<<s,front=seen;int d=0;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;if(!nx)break;d++;W+=(long long)d*__builtin_popcount(nx);seen|=nx;front=nx;}}return W;}
static long long cyc_best; static int want_cyclic_eq; static long long Wtarget; static int foundcyc;
static int is_acyclic(void){set reach[32];closure(reach);for(int u=0;u<n;u++)if(reach[u]>>u&1)return 0; for(int u=0;u<n;u++) for(set f=reach[u];f;f&=f-1){int v=__builtin_ctz(f); if(reach[v]>>u&1) return 0;} return 1;}
static void rec(int e){ set reach[32]; closure(reach); long long lb=m; for(int u=0;u<n;u++) lb+=2LL*__builtin_popcount(reach[u]&~allowed[u]);
 if(want_cyclic_eq){ if(lb>Wtarget||foundcyc) return; } else if(lb>=best) return;
 if(e==m){ long long W=fullW(); if(want_cyclic_eq){ if(W==Wtarget && !is_acyclic()) foundcyc=1; } else if(W<best) best=W; return; }
 int a=eu[e],b=ev[e]; for(int t=0;t<2;t++){ if(e==0&&t==1)break; int s=t?b:a,d=t?a:b; out[s]|=1u<<d; allowed[d]&=~(1u<<s); rec(e+1); out[s]&=~(1u<<d); allowed[d]|=1u<<s; }}
static int col[32]; static long long best3;
static void rec3(int v){ if(v==n){ for(int i=0;i<n;i++)out[i]=0; for(int e=0;e<m;e++){int a=eu[e],b=ev[e]; if(col[a]<col[b])out[a]|=1u<<b; else out[b]|=1u<<a;} long long W=fullW(); if(W<best3)best3=W; return;}
 for(int c=0;c<3;c++){ int ok=1; for(set f=adjG[v]&((1u<<v)-1);f;f&=f-1) if(col[__builtin_ctz(f)]==c){ok=0;break;} if(ok){col[v]=c;rec3(v+1);} } }
int main(int argc,char**argv){ char line[256]; while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0])continue; parse_g6(line);
 for(int i=0;i<n;i++){out[i]=0;allowed[i]=adjG[i];} best=1LL<<60; want_cyclic_eq=0; rec(0); long long Wmin=best;
 best3=1LL<<60; rec3(0);
 for(int i=0;i<n;i++){out[i]=0;allowed[i]=adjG[i];} want_cyclic_eq=1; Wtarget=Wmin; foundcyc=0; rec(0);
 printf("%s n=%d m=%d Wmin=%lld W3=%lld cyclicOpt=%d\n",line,n,m,Wmin,best3>=(1LL<<60)?-1:best3,foundcyc); }}
