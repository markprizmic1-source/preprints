// Weighted OCT via odd-cycle branching. weight(v)=deg(v)-1.
// tau  = min weight OCT; taui = min weight INDEPENDENT OCT (or -1 if none).
// Prints g6 m tau taui ; with -s prints only summary + graphs where taui != tau.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n, m, w[32]; static set adj[32];
static void parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s; n = *p++ - 63; m = 0;
    for (int i = 0; i < n; i++) adj[i] = 0;
    int k = 6, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (k == 6) { x = *p++ - 63; k = 0; }
        if (x & (1 << (5 - k))) { adj[i] |= 1u<<j; adj[j] |= 1u<<i; m++; }
        k++;
    }
}
// find a shortest odd cycle (as vertex set) in G[keep]; return 0 if bipartite
static set odd_cycle(set keep) {
    set bestC = 0; int bestLen = 99;
    for (int s = 0; s < n; s++) if ((keep >> s) & 1) {
        int dist[32], par[32]; for (int i = 0; i < n; i++) dist[i] = -1;
        int q[32], h = 0, t = 0; q[t++] = s; dist[s] = 0; par[s] = -1;
        while (h < t) { int v = q[h++];
            for (set f = adj[v] & keep; f; f &= f - 1) { int u = __builtin_ctz(f);
                if (dist[u] < 0) { dist[u] = dist[v] + 1; par[u] = v; q[t++] = u; }
                else if (dist[u] == dist[v] && u != par[v]) {
                    int len = 2 * dist[v] + 1;
                    if (len < bestLen) { // walk both up to LCA
                        set C = 0; int a = v, b = u;
                        while (a != b) { C |= 1u << a | 1u << b; a = par[a]; b = par[b]; }
                        C |= 1u << a;
                        if (__builtin_popcount(C) == len) { bestLen = len; bestC = C; }
                    }
                }
            }
        }
        if (bestLen == 3) break;
    }
    return bestC;
}
static int best;
static void rec(set S, int wt, set keep, int indep) {
    if (wt >= best) return;
    set C = odd_cycle(keep);
    if (!C) { best = wt; return; }
    for (set f = C; f; f &= f - 1) { int v = __builtin_ctz(f);
        if (indep && (adj[v] & S)) continue;
        rec(S | 1u << v, wt + w[v], keep & ~(1u << v), indep);
    }
}
int main(int argc, char **argv) {
    int summary = argc > 1; char line[256]; long long g = 0, diff = 0;
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
        parse_g6(line); g++;
        for (int i = 0; i < n; i++) w[i] = __builtin_popcount(adj[i]) - 1;
        set all = (1u << n) - 1;
        best = 1 << 30; rec(0, 0, all, 0); int tau = best;
        best = tau + 1; rec(0, 0, all, 1); int taui = (best == tau) ? tau : -1;
        if (!summary) printf("%s %d %d %d\n", line, m, tau, taui);
        else if (taui != tau) { diff++; printf("NOINDEP %s tau=%d\n", line, tau); fflush(stdout); }
    }
    if (summary) printf("graphs=%lld no_independent_min_OCT=%lld\n", g, diff);
    return 0;
}
