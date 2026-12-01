/* rmin.c -- for each graph (graph6 on stdin) compute
 *   R_min = min over orientations of #ordered reachable pairs (u != v)
 * and decide whether some R-minimal orientation is "short"
 * (every reachable pair at directed distance <= 2).
 * If yes, W_min = 2 R_min - m and every W-minimal orientation is acyclic.
 *
 * Search: branch and bound over acyclic orientations (R-minimal orientations
 * are acyclic, so this loses nothing), edges taken in BFS order, maintaining
 * the transitive closure.  Lower bound: R + #unassigned edges whose ends are
 * currently incomparable.  Global reversal symmetry fixes the first edge.
 *
 * Output per graph only on failure: "NOSHORT <g6> Rmin" ; summary at end.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXN 16
typedef uint32_t set;
static int n, m;
static int eu[MAXN*MAXN], ev[MAXN*MAXN];
static set adj[MAXN];
static set reach[MAXN], pred[MAXN], out[MAXN];
static int R;
static int best, bestshort;
static long long nodes;

static int pc(set x){ return __builtin_popcount(x); }

static int parse_g6(const char *s){
    int i,j,k=0,bit=0; const unsigned char *p=(const unsigned char*)s;
    n = p[0]-63; p++;
    for(i=0;i<n;i++) adj[i]=0;
    int x=0;
    for(j=1;j<n;j++) for(i=0;i<j;i++){
        if(bit==0){ x=*p++-63; bit=6; }
        bit--;
        if((x>>bit)&1){ adj[i]|=1u<<j; adj[j]|=1u<<i; }
    }
    (void)k; return n;
}

static void order_edges(void){
    /* BFS from vertex 0, list edges as discovered */
    int q[MAXN], seen[MAXN]={0}, h=0,t=0; m=0;
    static int used[MAXN][MAXN]; memset(used,0,sizeof used);
    for(int s=0;s<n;s++){ if(seen[s]) continue; seen[s]=1; q[t++]=s;
      while(h<t){ int u=q[h++];
        for(int v=0;v<n;v++) if(adj[u]>>v&1){
            if(!used[u][v]){ used[u][v]=used[v][u]=1; eu[m]=u; ev[m]=v; m++; }
            if(!seen[v]){ seen[v]=1; q[t++]=v; }
        } } }
}

static int is_short(void){
    for(int u=0;u<n;u++){
        set two=out[u];
        set o=out[u];
        while(o){ int w=__builtin_ctz(o); o&=o-1; two|=out[w]; }
        if((reach[u] & ~two)) return 0;
    }
    return 1;
}

/* add arc a->b; returns 0 if creates cycle */
static int add_arc(int a,int b){
    if(reach[b]>>a&1) return 0;
    out[a]|=1u<<b;
    if(reach[a]>>b&1) return 1;           /* already comparable: closure unchanged */
    set srcs = pred[a] | (1u<<a);
    set tgts = reach[b] | (1u<<b);
    set s=srcs;
    while(s){ int x=__builtin_ctz(s); s&=s-1; set add=tgts & ~reach[x]; R+=pc(add); reach[x]|=add; }
    set t=tgts;
    while(t){ int y=__builtin_ctz(t); t&=t-1; pred[y]|=srcs; }
    return 1;
}

static void dfs(int k){
    nodes++;
    int lb=R;
    for(int i=k;i<m;i++){ int a=eu[i],b=ev[i];
        if(!((reach[a]>>b)&1) && !((reach[b]>>a)&1)) lb++; }
    if(lb>best || (lb==best && bestshort)) return;
    if(k==m){
        if(R<best){ best=R; bestshort=is_short(); }
        else if(R==best && !bestshort){ bestshort=is_short(); }
        return;
    }
    set sr[MAXN],sp[MAXN],so[MAXN]; int sR=R;
    memcpy(sr,reach,sizeof(set)*n); memcpy(sp,pred,sizeof(set)*n); memcpy(so,out,sizeof(set)*n);
    int a=eu[k],b=ev[k];
    /* try the direction that adds less first */
    int dirs[2][2]={{a,b},{b,a}};
    int first=0;
    if(reach[b]>>a&1) first=1;
    for(int d=0;d<2;d++){
        if(k==0 && d==1) break;            /* reversal symmetry */
        int x=dirs[(first+d)&1][0], y=dirs[(first+d)&1][1];
        if(add_arc(x,y)) dfs(k+1);
        R=sR; memcpy(reach,sr,sizeof(set)*n); memcpy(pred,sp,sizeof(set)*n); memcpy(out,so,sizeof(set)*n);
    }
}

/* heuristic upper bound: random linear orders + greedy swaps */
static unsigned long long rs=88172645463325252ULL;
static unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)rs; }
static int R_of_order(int *pos){
    memset(reach,0,sizeof(set)*n); memset(pred,0,sizeof(set)*n); memset(out,0,sizeof(set)*n); R=0;
    for(int i=0;i<m;i++){ int a=eu[i],b=ev[i]; if(pos[a]<pos[b]) add_arc(a,b); else add_arc(b,a); }
    return R;
}
static void heuristic(void){
    int pos[MAXN], perm[MAXN];
    for(int it=0; it<8; it++){
        for(int i=0;i<n;i++) perm[i]=i;
        for(int i=n-1;i>0;i--){ int j=rnd()%(i+1); int t=perm[i]; perm[i]=perm[j]; perm[j]=t; }
        for(int i=0;i<n;i++) pos[perm[i]]=i;
        int cur=R_of_order(pos), imp=1;
        while(imp){ imp=0;
            for(int u=0;u<n;u++) for(int v=0;v<n;v++) if(u!=v){
                int t=pos[u]; pos[u]=pos[v]; pos[v]=t;
                int r=R_of_order(pos);
                if(r<cur){ cur=r; imp=1; } else { t=pos[u]; pos[u]=pos[v]; pos[v]=t; }
            } }
        R_of_order(pos);
        if(cur<best){ best=cur; bestshort=is_short(); }
        else if(cur==best && !bestshort) bestshort=is_short();
    }
}

int main(int argc,char**argv){
    char line[512]; long long cnt=0, fail=0, maxnodes=0;
    while(fgets(line,sizeof line,stdin)){
        line[strcspn(line,"\r\n")]=0; if(!line[0]) continue;
        parse_g6(line); order_edges();
        best=1<<30; bestshort=0;
        heuristic();
        memset(reach,0,sizeof(set)*n); memset(pred,0,sizeof(set)*n); memset(out,0,sizeof(set)*n); R=0;
        if(!bestshort){ best++; }   /* re-find best exactly, with shortness, in the tree */
        nodes=0;
        { int hb=best-(!bestshort?1:0); (void)hb; }
        dfs(0);
        if(nodes>maxnodes) maxnodes=nodes;
        cnt++;
        if(!bestshort){ fail++; printf("NOSHORT %s Rmin=%d m=%d\n",line,best,m); fflush(stdout); }
        if(argc>1) printf("%s R=%d short=%d\n",line,best,bestshort);
    }
    fprintf(stderr,"graphs=%lld noshort=%lld maxnodes=%lld\n",cnt,fail,maxnodes);
    return 0;
}
