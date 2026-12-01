/* dense_comp.c -- exhaustive minimum of eps = DSO - m/sqrt2 over connected
 * graphs G = complement(H), for all graphs H (graph6 on stdin, from
 * `geng -q n k:k`), i.e. all G with m = C(n,2) - k edges.
 * Prints: n k m r s min_eps count_minimizers one_minimizer_H(g6)
 */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static int n; static uint32_t adj[32];
static double gtab[64][64];
static void parse(const char*s){ const unsigned char*p=(const unsigned char*)s; n=*p++-63;
 for(int i=0;i<n;i++)adj[i]=0; int x=0,bit=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(!bit){x=*p++-63;bit=6;} bit--; if(x>>bit&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} } }
int main(){
  char line[256], best_g6[256]=""; double best=1e9; long cnt=0, tot=0; int k=-1;
  for(int a=1;a<64;a++)for(int b=1;b<64;b++) gtab[a][b]=sqrt((double)a*a+(double)b*b)/(a+b)-1/sqrt(2.0);
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); tot++;
    uint32_t full=(n==32)?0xffffffffu:((1u<<n)-1);
    int d[32], e=0;
    for(int v=0;v<n;v++){ d[v]=n-1-__builtin_popcount(adj[v]); e+=__builtin_popcount(adj[v]); }
    k=e/2;
    /* connectivity of G */
    uint32_t seen=1, fr=1;
    while(fr){ uint32_t nf=0; for(uint32_t f=fr;f;f&=f-1){int x=__builtin_ctz(f); nf|=(~adj[x])&full&~(1u<<x);} nf&=~seen; seen|=nf; fr=nf; }
    if(seen!=full) continue;
    double eps=0;
    for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(!(adj[u]>>v&1) && d[u]!=d[v]) eps+=gtab[d[u]][d[v]];
    if(eps<best-1e-12){ best=eps; cnt=1; strcpy(best_g6,line); }
    else if(eps<best+1e-12) cnt++;
  }
  int m=n*(n-1)/2-k; int r=2*m/n, s=2*m%n;
  printf("%d %d %d %d %d %.12f %ld %s\n",n,k,m,r,s,best,cnt,best_g6);
  return 0;
}
