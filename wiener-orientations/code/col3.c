// min over proper 3-colorings (classes A,S,B; orientation A->S->B, A->B) of
// c = sum_{s in S} |N_A(s)|*|N_B(s)|. Prints g6 c3 (or -1 if not 3-colorable)
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t set;
static int n; static set adj[32]; static int col[32], best;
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
}
static void rec(int v, int maxc) {
    if (v == n) { eval(); return; }
    for (int c = 0; c <= maxc && c < 3; c++) {
        int ok = 1; for (set f = adj[v] & ((1u << v) - 1); f; f &= f-1) if (col[__builtin_ctz(f)] == c) { ok = 0; break; }
        if (!ok) continue;
        col[v] = c; rec(v + 1, (c == maxc) ? maxc + 1 : maxc);
    }
}
int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
        parse_g6(line); best = 1 << 30; rec(0, 0);
        printf("%s %d\n", line, best == (1<<30) ? -1 : best);
    }
    return 0;
}
