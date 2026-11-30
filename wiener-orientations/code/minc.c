// min over orientations of c(D)=sum_v indeg*outdeg (B&B). Prints g6 m minc
#include <stdio.h>
#include <string.h>
static int n, m, eu[64], ev[64], din[32], dout[32], best;
static void parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s; n = *p++ - 63; m = 0;
    int k = 6, x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (k == 6) { x = *p++ - 63; k = 0; }
        if (x & (1 << (5 - k))) { eu[m] = i; ev[m] = j; m++; }
        k++;
    }
}
static void rec(int e, int cur) {
    if (cur >= best) return;
    if (e == m) { best = cur; return; }
    int a = eu[e], b = ev[e];
    for (int t = 0; t < 2; t++) {
        if (e == 0 && t) break;
        int s = t ? b : a, d = t ? a : b;
        int delta = din[s] + dout[d]; // s gains out: +din[s]; d gains in: +dout[d]
        dout[s]++; din[d]++;
        rec(e + 1, cur + delta);
        dout[s]--; din[d]--;
    }
}
int main(void) {
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
        parse_g6(line); memset(din, 0, sizeof din); memset(dout, 0, sizeof dout);
        best = 1 << 30; rec(0, 0);
        printf("%s %d %d\n", line, m, best);
    }
    return 0;
}
