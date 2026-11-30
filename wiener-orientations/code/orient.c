// Conjecture 16 (Knor-Skrekovski-Tepeh): W_min(G) attained by an acyclic orientation.
// Distance convention: d(u,v)=0 if no directed u->v path. W(D)=sum over ordered pairs.
// For each input graph (graph6), enumerate all orientations (first edge fixed, since
// reversing all arcs preserves W), compute min W overall and min W over acyclic ones.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n, m, eu[64], ev[64];
static void parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s;
    n = *p++ - 63; m = 0;
    int k = 6, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (k == 6) { x = *p++ - 63; k = 0; }
        if (x & (1 << (5 - k))) { eu[m] = i; ev[m] = j; m++; }
        k++;
    }
}
static set out[32];
static long long Wdig(int *acyclic) {
    long long W = 0; int acyc = 1;
    for (int s = 0; s < n; s++) {
        set seen = 1u << s, front = seen; int d = 0;
        while (front) {
            set nxt = 0;
            for (set f = front; f; f &= f - 1) nxt |= out[__builtin_ctz(f)];
            if (nxt & (1u << s)) acyc = 0;
            nxt &= ~seen;
            if (!nxt) break;
            d++; W += (long long)d * __builtin_popcount(nxt);
            seen |= nxt; front = nxt;
        }
    }
    *acyclic = acyc; return W;
}
int main(int argc, char **argv) {
    char line[256]; long long graphs = 0, bad = 0, equalOnlyAcyc = 0;
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
        parse_g6(line); graphs++;
        long long best = -1, bestAc = -1;
        long long tot = 1LL << (m - 1);
        for (long long mask = 0; mask < tot; mask++) {
            for (int i = 0; i < n; i++) out[i] = 0;
            for (int e = 0; e < m; e++) {
                int dir = (e == 0) ? 0 : (int)((mask >> (e - 1)) & 1);
                if (dir) out[ev[e]] |= 1u << eu[e]; else out[eu[e]] |= 1u << ev[e];
            }
            int ac; long long W = Wdig(&ac);
            if (best < 0 || W < best) best = W;
            if (ac && (bestAc < 0 || W < bestAc)) bestAc = W;
        }
        if (getenv("DBG")) printf("%s %lld\n", line, bestAc);
        if (bestAc != best) { bad++; printf("COUNTEREXAMPLE %s n=%d m=%d Wmin=%lld WminAcyclic=%lld\n", line, n, m, best, bestAc); fflush(stdout); }
    }
    printf("graphs=%lld counterexamples=%lld\n", graphs, bad);
    return 0;
}
