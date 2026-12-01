// For each graph: Wmin (B&B over all orientations) and Rmin (B&B over acyclic); report if Wmin != 2Rmin-m. Also count cyclic-optimal? (skip for speed)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n,m,eu[64],ev[64]; static set adjG[32],out[32],allowed[32]; static long long best;
static void parse_g6(const char*s){const unsigned char*p=(const unsigned char*)s;n=*p++-63;m=0;for(int i=0;i<n;i++)adjG[i]=0;int k=6,x=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;adjG[i]|=1u<<j;adjG[j]|=1u<<i;}k++;}}
static void closure(set*reach){for(int s=0;s<n;s++){set seen=0,front=1u<<s;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;seen|=nx;front=nx;}reach[s]=seen&~(1u<<s);}}
static long long fullW(void){long long W=0;for(int s=0;s<n;s++){set seen=1u<<s,front=seen;int d=0;while(front){set nx=0;for(set f=front;f;f&=f-1)nx|=out[__builtin_ctz(f)];nx&=~seen;if(!nx)break;d++;W+=(long long)d*__builtin_popcount(nx);seen|=nx;front=nx;}}return W;}
static void recW(int e){ set reach[32]; closure(reach); long long lb=m; for(int u=0;u<n;u++) lb+=2LL*__builtin_popcount(reach[u]&~allowed[u]); if(lb>=best) return;
 if(e==m){ long long W=fullW(); if(W<best) best=W; return; }
 int a=eu[e],b=ev[e]; for(int t=0;t<2;t++){ if(e==0&&t==1)break; int s=t?b:a,d=t?a:b; out[s]|=1u<<d; allowed[d]&=~(1u<<s); recW(e+1); out[s]&=~(1u<<d); allowed[d]|=1u<<s; }}
static void recR(int e){ set reach[32]; closure(reach); long long R=0; for(int u=0;u<n;u++)R+=__builtin_popcount(reach[u]); if(R>=best) return; if(e==m){best=R;return;}
 int a=eu[e],b=ev[e]; for(int t=0;t<2;t++){ if(e==0&&t==1)break; int s=t?b:a,d=t?a:b; if(reach[d]>>s&1) continue; out[s]|=1u<<d; recR(e+1); out[s]&=~(1u<<d);} }
static void reorder(void){int order[64],used[64]={0},k=0,vis[32]={0},q[32],qh=0,qt=0;q[qt++]=0;vis[0]=1;while(qh<qt){int v=q[qh++];for(int e=0;e<m;e++)if(!used[e]&&(eu[e]==v||ev[e]==v)){used[e]=1;order[k++]=e;int w=eu[e]==v?ev[e]:eu[e];if(!vis[w]){vis[w]=1;q[qt++]=w;}}}int a[64],b[64];for(int i=0;i<m;i++){a[i]=eu[order[i]];b[i]=ev[order[i]];}memcpy(eu,a,sizeof(int)*m);memcpy(ev,b,sizeof(int)*m);}
int main(){ char line[256]; long long tot=0,fail=0; while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0])continue; parse_g6(line); reorder(); tot++;
 // Rmin first, then W search with initial bound 2Rmin-m+1 (if Wmin==2Rmin-m, found quickly)
 for(int i=0;i<n;i++)out[i]=0; best=1LL<<60; recR(0); long long Rm=best;
 for(int i=0;i<n;i++){out[i]=0;allowed[i]=adjG[i];} best=2*Rm-m+1; recW(0);
 if(best!=2*Rm-m){ fail++; printf("FAIL %s m=%d Rmin=%lld Wbest=%lld\n",line,m,Rm,best); fflush(stdout);} 
 if(tot%1000000==0){fprintf(stderr,"%lld\n",tot);} }
 printf("tot=%lld fail=%lld\n",tot,fail); }
