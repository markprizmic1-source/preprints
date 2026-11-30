// Conj 16 branch-and-bound. Convention: d(u,v)=0 if no directed u->v path.
// For each graph: (1) min W over acyclic orientations (B&B, cycles forbidden);
// (2) search ANY orientation with W < bestAcyclic (B&B). Report counterexamples.
// Lower bound for partial orientation: W >= m + 2 * #{(u,v): u reaches v via oriented
// arcs, u!=v, and NOT (edge uv exists and is oriented u->v or unoriented)}.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n, m, eu[64], ev[64];
static set adjG[32];
static int dir[64]; // -1 unoriented, 0: eu->ev, 1: ev->eu
static set out[32];
static long long best; static int acyclicOnly; static long long target; static int found;
static long long nodes;
static void parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s;
    n = *p++ - 63; m = 0;
    for (int i = 0; i < n; i++) adjG[i] = 0;
    int k = 6, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (k == 6) { x = *p++ - 63; k = 0; }
        if (x & (1 << (5 - k))) { eu[m] = i; ev[m] = j; m++; adjG[i] |= 1u<<j; adjG[j] |= 1u<<i; }
        k++;
    }
}
static void closure(set *reach) {
    for (int s = 0; s < n; s++) {
        set seen = 0, front = 1u << s;
        while (front) { set nx = 0; for (set f = front; f; f &= f-1) nx |= out[__builtin_ctz(f)]; nx &= ~seen; seen |= nx; front = nx; }
        reach[s] = seen & ~(1u << s);
    }
}
static long long fullW(void) {
    long long W = 0;
    for (int s = 0; s < n; s++) {
        set seen = 1u << s, front = seen; int d = 0;
        while (front) { set nx = 0; for (set f = front; f; f &= f-1) nx |= out[__builtin_ctz(f)]; nx &= ~seen; if (!nx) break; d++; W += (long long)d * __builtin_popcount(nx); seen |= nx; front = nx; }
    }
    return W;
}
static set allowed[32]; // allowed[u]: v with arc u->v or unoriented edge uv
static void rec(int e) {
    nodes++;
    if (found) return;
    set reach[32]; closure(reach);
    long long lb = m;
    for (int u = 0; u < n; u++) lb += 2LL * __builtin_popcount(reach[u] & ~allowed[u]);
    if (lb >= best) return;
    if (e == m) {
        long long W = fullW();
        if (W < best) { best = W; if (!acyclicOnly && W < target) found = 1; }
        return;
    }
    int a = eu[e], b = ev[e];
    for (int t = 0; t < 2; t++) {
        if (e == 0 && t == 1) break; // reversal symmetry
        int s = t ? b : a, d = t ? a : b;
        if (acyclicOnly && ((reach[d] >> s) & 1)) continue; // would close a cycle
        dir[e] = t; out[s] |= 1u << d; allowed[d] &= ~(1u << s);
        rec(e + 1);
        out[s] &= ~(1u << d); allowed[d] |= 1u << s; dir[e] = -1;
        if (found) return;
    }
}
static void reorder_edges(void) { // BFS edge order from vertex 0 for earlier pruning
    int order[64], used[64] = {0}, k = 0; int vis[32] = {0}, q[32], qh = 0, qt = 0;
    q[qt++] = 0; vis[0] = 1;
    while (qh < qt) { int v = q[qh++];
        for (int e = 0; e < m; e++) if (!used[e] && (eu[e]==v || ev[e]==v)) { used[e]=1; order[k++]=e; int w = eu[e]==v?ev[e]:eu[e]; if(!vis[w]){vis[w]=1;q[qt++]=w;} } }
    int a[64], b[64]; for (int i = 0; i < m; i++) { a[i] = eu[order[i]]; b[i] = ev[order[i]]; }
    memcpy(eu, a, sizeof(int)*m); memcpy(ev, b, sizeof(int)*m);
}
int main(void) {
    char line[256]; long long graphs = 0, bad = 0, compar = 0;
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
        parse_g6(line); graphs++; reorder_edges();
        for (int i = 0; i < n; i++) { out[i] = 0; allowed[i] = adjG[i]; }
        for (int e = 0; e < m; e++) dir[e] = -1;
        best = 1LL << 60; acyclicOnly = 1; found = 0; rec(0);
        long long bestAc = best; if (getenv("DBG")) printf("%s %lld\n", line, bestAc);
        if (bestAc == m) { compar++; continue; } // W=m is a global lower bound
        for (int i = 0; i < n; i++) { out[i] = 0; allowed[i] = adjG[i]; }
        best = bestAc; target = bestAc; acyclicOnly = 0; found = 0; rec(0);
        if (found) { bad++; printf("COUNTEREXAMPLE %s n=%d m=%d WminAcyclic=%lld foundW=%lld\n", line, n, m, bestAc, best); fflush(stdout); }
    }
    printf("graphs=%lld comparability(W=m)=%lld counterexamples=%lld nodes=%lld\n", graphs, compar, bad, nodes);
    return 0;
}
