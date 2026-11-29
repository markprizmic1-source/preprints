/* rupcheck (v2: blocking literals, inline binary clauses): forward checker for DRAT proofs whose added lemmas are RUP (no RAT steps).
 *
 *   rupcheck formula.cnf proof.drat      ("-" reads the proof from stdin)
 *
 * Every added lemma must follow by reverse unit propagation from the current clause set
 * (original clauses + earlier lemmas, minus deleted clauses).  The run succeeds when a
 * top-level conflict is reached (the empty clause is derived).  Deletions are honoured
 * lazily; this is sound because a deleted clause is implied by the formula anyway, and
 * top-level assignments are never retracted for the same reason.
 * Written independently of the SAT solver that produced the proof.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct Clause { int size, deleted, refs; int lits[]; } Clause;
typedef struct { Clause *c; int blk, bin; } W;   /* watch entry: clause, blocking literal, binary flag */
typedef struct { W *a; int n, cap; } Vec;

static int nvars, *val;            /* val indexed by literal index: 1 true, -1 false, 0 free */
static int *trail, trail_n, qhead;
static Vec *watch;                 /* watch[L]: clauses watching literal L */
static long long n_lemmas, n_dels, n_missing_dels, n_props, n_visits, n_gc, pending_del, live_watched;

static inline int LI(int l) { return l > 0 ? 2 * l : 2 * (-l) + 1; }
static inline void vpush(Vec *v, Clause *c, int blk, int bin) {
    if (v->n == v->cap) { v->cap = v->cap ? 2 * v->cap : 4; v->a = realloc(v->a, sizeof(W) * v->cap); }
    v->a[v->n].c = c; v->a[v->n].blk = blk; v->a[v->n].bin = bin; v->n++;
}
static inline void assign(int L) { val[L] = 1; val[L ^ 1] = -1; trail[trail_n++] = L; }

static void release(Clause *c) { if (--c->refs == 0) free(c); }

static int propagate(void) {
    while (qhead < trail_n) {
        int p = trail[qhead++];
        int fl = p ^ 1;
        Vec *ws = &watch[fl];
        int i = 0, j = 0;
        while (i < ws->n) {
            W e = ws->a[i++];
            n_visits++;
            if (val[e.blk] == 1) { ws->a[j++] = e; continue; }
            if (e.bin) {
                ws->a[j++] = e;
                if (val[e.blk] == -1) {
                    while (i < ws->n) ws->a[j++] = ws->a[i++];
                    ws->n = j;
                    return 0;
                }
                assign(e.blk);
                continue;
            }
            Clause *c = e.c;
            if (c->deleted) { release(c); continue; }
            n_props++;
            int *L = c->lits;
            if (L[0] == fl) { L[0] = L[1]; L[1] = fl; }
            if (val[L[0]] == 1) { e.blk = L[0]; ws->a[j++] = e; continue; }
            int k, found = 0;
            for (k = 2; k < c->size; k++) {
                if (val[L[k]] != -1) {
                    int t = L[1]; L[1] = L[k]; L[k] = t;
                    vpush(&watch[L[1]], c, L[0], 0);
                    found = 1; break;
                }
            }
            if (found) continue;
            e.blk = L[0]; ws->a[j++] = e;
            if (val[L[0]] == -1) {
                while (i < ws->n) ws->a[j++] = ws->a[i++];
                ws->n = j;
                return 0;
            }
            assign(L[0]);
        }
        ws->n = j;
    }
    return 1;
}

static void gc_watches(void) {
    for (long long L = 2; L < 2 * (long long)nvars + 2; L++) {
        Vec *ws = &watch[L];
        int j = 0;
        for (int i = 0; i < ws->n; i++) {
            if (ws->a[i].c->deleted) { release(ws->a[i].c); continue; }
            ws->a[j++] = ws->a[i];
        }
        ws->n = j;
    }
    pending_del = 0; n_gc++;
}

typedef struct { uint64_t h; Clause *c; } HEnt;
static HEnt *ht; static uint64_t ht_cap, ht_n;
static uint64_t chash(const int *s, int n) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < n; i++) { h ^= (uint64_t)(uint32_t)s[i]; h *= 1099511628211ULL; h ^= h >> 29; }
    return h | 1;
}
static int cmpint(const void *a, const void *b) { int x = *(const int *)a, y = *(const int *)b; return (x > y) - (x < y); }
static void ht_insert(uint64_t h, Clause *c);
static void ht_grow(void) {
    HEnt *old = ht; uint64_t oc = ht_cap;
    ht_cap = oc ? 2 * oc : (1ULL << 20); ht = calloc(ht_cap, sizeof(HEnt)); ht_n = 0;
    for (uint64_t i = 0; i < oc; i++) if (old[i].c) ht_insert(old[i].h, old[i].c);
    free(old);
}
static void ht_insert(uint64_t h, Clause *c) {
    if (2 * (ht_n + 1) > ht_cap) ht_grow();
    uint64_t i = h & (ht_cap - 1);
    while (ht[i].c) i = (i + 1) & (ht_cap - 1);
    ht[i].h = h; ht[i].c = c; ht_n++;
}
static int same_set(Clause *c, const int *s, int n) {
    if (c->size != n) return 0;
    int tmp[n > 0 ? n : 1];
    for (int i = 0; i < n; i++) { int L = c->lits[i]; tmp[i] = (L & 1) ? -(L >> 1) : (L >> 1); }
    qsort(tmp, n, sizeof(int), cmpint);
    for (int i = 0; i < n; i++) if (tmp[i] != s[i]) return 0;
    return 1;
}
static Clause *ht_remove(uint64_t h, const int *s, int n) {
    if (!ht_cap) return NULL;
    uint64_t i = h & (ht_cap - 1);
    while (ht[i].c) {
        if (ht[i].h == h && !ht[i].c->deleted && same_set(ht[i].c, s, n)) {
            Clause *c = ht[i].c;
            uint64_t j = i;
            for (;;) {
                ht[j].c = NULL;
                uint64_t k = j;
                for (;;) {
                    k = (k + 1) & (ht_cap - 1);
                    if (!ht[k].c) { ht_n--; return c; }
                    uint64_t home = ht[k].h & (ht_cap - 1);
                    if ((j <= k) ? (home <= j || home > k) : (home <= j && home > k)) break;
                }
                ht[j] = ht[k]; j = k;
            }
        }
        i = (i + 1) & (ht_cap - 1);
    }
    return NULL;
}

static int add_clause(int *lits, int n) {
    qsort(lits, n, sizeof(int), cmpint);
    int m = 0;
    for (int i = 0; i < n; i++) {
        if (m && lits[m - 1] == lits[i]) continue;
        lits[m++] = lits[i];
    }
    for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) if (lits[i] == -lits[j]) return 1;
    uint64_t h = chash(lits, m);
    Clause *c = malloc(sizeof(Clause) + sizeof(int) * (m > 0 ? m : 1));
    c->size = m; c->deleted = 0; c->refs = 1;
    for (int i = 0; i < m; i++) c->lits[i] = LI(lits[i]);
    int nf = 0;
    for (int i = 0; i < m && nf < 2; i++) {
        if (val[c->lits[i]] != -1) { int t = c->lits[nf]; c->lits[nf] = c->lits[i]; c->lits[i] = t; nf++; }
    }
    ht_insert(h, c);
    if (m == 0) return 0;
    if (nf == 0) return 0;
    if (m == 1 || nf == 1) {
        if (val[c->lits[0]] == 0) { assign(c->lits[0]); if (!propagate()) return 0; }
        if (m >= 2) { live_watched++; c->refs += 2; vpush(&watch[c->lits[0]], c, c->lits[1], m == 2); vpush(&watch[c->lits[1]], c, c->lits[0], m == 2); }
        return 1;
    }
    live_watched++; c->refs += 2;
    vpush(&watch[c->lits[0]], c, c->lits[1], m == 2); vpush(&watch[c->lits[1]], c, c->lits[0], m == 2);
    return 1;
}

static void delete_clause(int *lits, int n) {
    qsort(lits, n, sizeof(int), cmpint);
    int m = 0;
    for (int i = 0; i < n; i++) { if (m && lits[m - 1] == lits[i]) continue; lits[m++] = lits[i]; }
    n_dels++;
    Clause *c = ht_remove(chash(lits, m), lits, m);
    if (!c) { n_missing_dels++; return; }
    if (c->size <= 1) { release(c); return; }
    c->deleted = 1;
    release(c);
    live_watched--; pending_del++;
    if (pending_del > 20000 && 8 * pending_del > live_watched) gc_watches();
}

static int rup(const int *lits, int n) {
    int mark = trail_n, ok = 0;
    for (int i = 0; i < n; i++) {
        int L = LI(lits[i]);
        if (val[L] == 1) { ok = 1; break; }
    }
    if (!ok) {
        for (int i = 0; i < n; i++) {
            int L = LI(lits[i]);
            if (val[L] == 0) assign(L ^ 1);
        }
        ok = !propagate();
    }
    for (int i = trail_n - 1; i >= mark; i--) { val[trail[i]] = 0; val[trail[i] ^ 1] = 0; }
    trail_n = mark; qhead = mark;
    return ok;
}

static FILE *in; static unsigned char buf[1 << 20]; static size_t bpos, blen;
static int rc(void) { if (bpos == blen) { blen = fread(buf, 1, sizeof buf, in); bpos = 0; if (!blen) return EOF; } return buf[bpos++]; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: rupcheck formula.cnf proof.drat|-\n"); return 2; }
    in = fopen(argv[1], "r"); if (!in) { perror(argv[1]); return 2; }
    int nclauses = 0, c;
    for (;;) {
        c = rc();
        if (c == 'c') { while ((c = rc()) != '\n' && c != EOF); continue; }
        if (c == 'p') break;
        if (c == EOF) { fprintf(stderr, "no header\n"); return 2; }
    }
    { while ((c = rc()) == ' '); while (c != ' ' && c != EOF) c = rc();
      long v = 0, cl = 0; while ((c = rc()) == ' '); while (c >= '0' && c <= '9') { v = 10 * v + (c - '0'); c = rc(); }
      while ((c = rc()) == ' ') {}
      while (c >= '0' && c <= '9') { cl = 10 * cl + (c - '0'); c = rc(); }
      nvars = (int)v; nclauses = (int)cl; }
    val = calloc(2 * (size_t)nvars + 2, sizeof(int));
    trail = malloc(sizeof(int) * (2 * (size_t)nvars + 2));
    watch = calloc(2 * (size_t)nvars + 2, sizeof(Vec));
    int cap = 1024, n = 0, *lits = malloc(sizeof(int) * cap);
    int top_conflict = 0, read = 0;
    long cur = 0; int neg = 0, innum = 0;
    while ((c = rc()) != EOF) {
        if (c == 'c' && !innum) { while ((c = rc()) != '\n' && c != EOF); continue; }
        if (c == '-') { neg = 1; continue; }
        if (c >= '0' && c <= '9') { cur = 10 * cur + (c - '0'); innum = 1; continue; }
        if (innum) {
            int l = (int)(neg ? -cur : cur); cur = 0; neg = 0; innum = 0;
            if (l == 0) {
                if (!top_conflict && !add_clause(lits, n)) top_conflict = 1;
                read++; n = 0;
            } else {
                if (abs(l) > nvars) { fprintf(stderr, "literal out of range\n"); return 2; }
                if (n == cap) { cap *= 2; lits = realloc(lits, sizeof(int) * cap); }
                lits[n++] = l;
            }
        }
    }
    fclose(in);
    fprintf(stderr, "formula: %d vars, %d clauses read (header %d)%s\n", nvars, read, nclauses,
            top_conflict ? ", top-level conflict already" : "");
    if (top_conflict) { printf("VERIFIED (formula refuted by unit propagation)\n"); return 0; }
    if (!propagate()) { printf("VERIFIED (formula refuted by unit propagation)\n"); return 0; }

    in = strcmp(argv[2], "-") ? fopen(argv[2], "r") : stdin; if (!in) { perror(argv[2]); return 2; }
    bpos = blen = 0;
    int c0 = rc(), c1 = rc();
    int binary = (c0 == 'a') || (c0 == 'd' && c1 != ' ');
    bpos = 0;
    if (blen < 2) bpos = 0;
    fprintf(stderr, "proof format: %s\n", binary ? "binary DRAT" : "text DRAT");
    long long line = 0;
    if (binary) {
        for (;;) {
            int t = rc();
            if (t == EOF) break;
            if (t != 'a' && t != 'd') { printf("FAILED: bad binary record byte 0x%02x after %lld records\n", t, line); return 1; }
            n = 0;
            for (;;) {
                unsigned long long u = 0; int sh = 0, b;
                do { b = rc(); if (b == EOF) { printf("FAILED: truncated binary proof\n"); return 1; }
                     u |= (unsigned long long)(b & 0x7f) << sh; sh += 7; } while (b & 0x80);
                if (u == 0) break;
                int l = (u & 1) ? -(int)(u >> 1) : (int)(u >> 1);
                if (abs(l) > nvars || l == 0) { printf("FAILED: literal out of range in record %lld\n", line + 1); return 1; }
                if (n == cap) { cap *= 2; lits = realloc(lits, sizeof(int) * cap); }
                lits[n++] = l;
            }
            line++;
            if (t == 'd') { delete_clause(lits, n); continue; }
            n_lemmas++;
            if (!rup(lits, n)) {
                printf("FAILED: lemma %lld (record %lld, size %d) is not RUP\n", n_lemmas, line, n);
                return 1;
            }
            if (n == 0 || !add_clause(lits, n)) {
                printf("VERIFIED: empty clause derived after %lld lemmas, %lld deletions (%lld unmatched), %lld clause visits, %lld watch visits, %lld gc passes\n",
                       n_lemmas, n_dels, n_missing_dels, n_props, n_visits, n_gc);
                return 0;
            }
        }
        printf("FAILED: proof ended without deriving the empty clause (%lld lemmas checked)\n", n_lemmas);
        return 1;
    }
    int isdel = 0; n = 0; cur = 0; neg = 0; innum = 0;
    while ((c = rc()) != EOF) {
        if (!innum && n == 0 && !isdel && c == 'c') { while ((c = rc()) != '\n' && c != EOF); continue; }
        if (c == 'd' && !innum && n == 0) { isdel = 1; continue; }
        if (c == '-') { neg = 1; continue; }
        if (c >= '0' && c <= '9') { cur = 10 * cur + (c - '0'); innum = 1; continue; }
        if (innum) {
            int l = (int)(neg ? -cur : cur); cur = 0; neg = 0; innum = 0;
            if (l != 0) {
                if (abs(l) > nvars) { printf("FAILED: literal %d out of range at proof line %lld\n", l, line + 1); return 1; }
                if (n == cap) { cap *= 2; lits = realloc(lits, sizeof(int) * cap); }
                lits[n++] = l; continue;
            }
            line++;
            if (isdel) { delete_clause(lits, n); isdel = 0; n = 0; continue; }
            n_lemmas++;
            if (!rup(lits, n)) {
                printf("FAILED: lemma %lld (proof line %lld, size %d) is not RUP\n", n_lemmas, line, n);
                return 1;
            }
            if (n == 0 || !add_clause(lits, n)) {
                printf("VERIFIED: empty clause derived after %lld lemmas, %lld deletions (%lld unmatched), %lld clause visits, %lld watch visits, %lld gc passes\n",
                       n_lemmas, n_dels, n_missing_dels, n_props, n_visits, n_gc);
                return 0;
            }
            n = 0;
        }
    }
    printf("FAILED: proof ended without deriving the empty clause (%lld lemmas checked)\n", n_lemmas);
    return 1;
}
