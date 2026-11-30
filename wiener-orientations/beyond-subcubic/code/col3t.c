// input: "g6 m minc"; output "g6 m minc col3" where col3 is exact min over 3-col orientations,
// but search stops early as soon as a colouring with value == minc is found (then col3=minc).
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n, target, stop; static set adj[32]; static int col[32], best, ord[32];
static void parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s; n = *p++ - 63;
    for (int i = 0; i < n; i++) adj[i] = 0;
    int k = 6, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (k == 6) { x = *p++ - 63; k = 0; }
        if (x & (1 << (5 - k))) { adj[i] |= 1u<<j; adj[j] |= 1u<<i; }
        k++;
    }
}
static void eval(void) {
    set C[3] = {0,0,0}; for (int i = 0; i < n; i++) C[col[i]] |= 1u << i;
    for (int mid = 0; mid < 3; mid++) {
        int a = (mid + 1) % 3, b = (mid + 2) % 3; int c = 0;
        for (set f = C[mid]; f; f &= f-1) { int v = __builtin_ctz(f); c += __builtin_popcount(adj[v] & C[a]) * __builtin_popcount(adj[v] & C[b]); }
        if (c < best) best = c;
    }
    if (best <= target) stop = 1;
}
static void rec(int i, int maxc, set done) {
    if (stop) return;
    if (i == n) { eval(); return; }
    int v = ord[i];
    for (int c = 0; c <= maxc && c < 3; c++) {
        int ok = 1; for (set f = adj[v] & done; f; f &= f-1) if (col[__builtin_ctz(f)] == c) { ok = 0; break; }
        if (!ok) continue;
        col[v] = c; rec(i + 1, (c == maxc) ? maxc + 1 : maxc, done | (1u<<v));
        if (stop) return;
    }
}
int main(void) {
    char line[256], g[128]; int m, mc;
    while (fgets(line, sizeof line, stdin)) {
        if (sscanf(line, "%127s %d %d", g, &m, &mc) != 3) continue;
        parse_g6(g);
        // BFS order
        int seen[32] = {0}, h = 0, t = 0;
        for (int s = 0; s < n; s++) if (!seen[s]) { seen[s] = 1; ord[t++] = s; while (h < t) { int u = ord[h++]; for (set f = adj[u]; f; f &= f-1) { int w = __builtin_ctz(f); if (!seen[w]) { seen[w] = 1; ord[t++] = w; } } } }
        target = mc; stop = 0; best = 1 << 30; rec(0, 0, 0);
        printf("%s %d %d %d\n", g, m, mc, best == (1<<30) ? -1 : best);
    }
    return 0;
}
