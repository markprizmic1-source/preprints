// Basin-hopping global optimizer for atomic clusters.
// Potentials: dz (Dzugutov orig), mdz (modified Dz), gupta (A,xi,p,q,r0), morse (rho), blj (sigma ratio), lj, sc (n,m,c)
// Usage: bh POT "params" N seed steps T step [init.xyz] [ntypeB] > out
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

static int N, NB = 0; // NB atoms of type B (last NB atoms) for blj
static char POT[16];
static double P[8];
static int *typ;

static double urand(void) { return rand() / (RAND_MAX + 1.0); }

// ---------- potentials: return energy, fill grad g ----------
static double pair_dz(double r, double *dv, const double *q) {
    // q: A B a b c d m
    double A = q[0], B = q[1], a = q[2], b = q[3], c = q[4], d = q[5], m = q[6];
    double v = 0, dvd = 0;
    if (r < a) {
        double e = exp(c / (r - a)), rm = pow(r, -m);
        v += A * (rm - B) * e;
        dvd += A * (-m * rm / r) * e + A * (rm - B) * e * (-c / ((r - a) * (r - a)));
    }
    if (r < b) {
        double e = exp(d / (r - b));
        v += B * e;
        dvd += B * e * (-d / ((r - b) * (r - b)));
    }
    *dv = dvd;
    return v;
}

static double energy(const double *x, double *g) {
    double E = 0;
    memset(g, 0, sizeof(double) * 3 * N);
    if (!strcmp(POT, "gupta") || !strcmp(POT, "sc")) {
        static double *rho = NULL; static int cap = 0;
        if (cap < N) { rho = realloc(rho, sizeof(double) * N); cap = N; }
        memset(rho, 0, sizeof(double) * N);
        double rep = 0;
        if (!strcmp(POT, "gupta")) {
            double A = P[0], xi = P[1], p = P[2], q = P[3], r0 = P[4];
            for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
                double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
                double r = sqrt(dx*dx+dy*dy+dz*dz);
                rep += 2 * A * exp(-p * (r / r0 - 1));
                double e2 = exp(-2 * q * (r / r0 - 1));
                rho[i] += e2; rho[j] += e2;
            }
            E = rep;
            for (int i = 0; i < N; i++) E -= xi * sqrt(rho[i]);
            for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
                double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
                double r = sqrt(dx*dx+dy*dy+dz*dz);
                double dv = 2 * A * (-p / r0) * exp(-p * (r / r0 - 1));
                double e2 = exp(-2 * q * (r / r0 - 1));
                dv -= xi * (0.5 / sqrt(rho[i]) + 0.5 / sqrt(rho[j])) * (-2 * q / r0) * e2;
                double f = dv / r;
                g[3*i] += f*dx; g[3*i+1] += f*dy; g[3*i+2] += f*dz;
                g[3*j] -= f*dx; g[3*j+1] -= f*dy; g[3*j+2] -= f*dz;
            }
        } else { // Sutton-Chen reduced: eps=1,a=1: E = sum_i [ 1/2 sum_j (1/r)^n - c sqrt(sum_j (1/r)^m) ]
            double n = P[0], m = P[1], c = P[2];
            for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
                double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
                double r = sqrt(dx*dx+dy*dy+dz*dz);
                rep += pow(r, -n);
                double em = pow(r, -m); rho[i] += em; rho[j] += em;
            }
            E = rep;
            for (int i = 0; i < N; i++) E -= c * sqrt(rho[i]);
            for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
                double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
                double r = sqrt(dx*dx+dy*dy+dz*dz);
                double dv = -n * pow(r, -n - 1);
                dv -= c * (0.5 / sqrt(rho[i]) + 0.5 / sqrt(rho[j])) * (-m * pow(r, -m - 1));
                double f = dv / r;
                g[3*i] += f*dx; g[3*i+1] += f*dy; g[3*i+2] += f*dz;
                g[3*j] -= f*dx; g[3*j+1] -= f*dy; g[3*j+2] -= f*dz;
            }
        }
        return E;
    }
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) {
        double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
        double r2 = dx*dx+dy*dy+dz*dz, r = sqrt(r2), v, dv;
        if (!strcmp(POT, "dz") || !strcmp(POT, "mdz")) {
            v = pair_dz(r, &dv, P);
        } else if (!strcmp(POT, "morse")) {
            double e = exp(P[0] * (1 - r));
            v = e * (e - 2); dv = -2 * P[0] * e * (e - 1);
        } else { // lj / blj
            double s = 1.0;
            if (!strcmp(POT, "blj")) {
                int ti = typ[i], tj = typ[j];
                s = (ti && tj) ? P[0] : (ti || tj) ? 0.5 * (1 + P[0]) : 1.0;
            }
            double sr2 = s*s / r2, sr6 = sr2*sr2*sr2;
            v = 4 * (sr6*sr6 - sr6); dv = 4 * (-12*sr6*sr6 + 6*sr6) / r;
        }
        E += v;
        double f = dv / r;
        g[3*i] += f*dx; g[3*i+1] += f*dy; g[3*i+2] += f*dz;
        g[3*j] -= f*dx; g[3*j+1] -= f*dy; g[3*j+2] -= f*dz;
    }
    return E;
}

// ---------- L-BFGS (GMIN-style: step cap, no line search, halve on uphill) ----------
#define MM 8
static double lbfgs(double *x, int maxit, double gtol, double maxstep) {
    int n = 3 * N;
    static double *g, *s, *y, *rh, *al, *d, *xn, *gn; static int cap = 0;
    if (cap < n) {
        cap = n;
        g = realloc(g, sizeof(double)*n); d = realloc(d, sizeof(double)*n);
        xn = realloc(xn, sizeof(double)*n); gn = realloc(gn, sizeof(double)*n);
        s = realloc(s, sizeof(double)*n*MM); y = realloc(y, sizeof(double)*n*MM);
        rh = realloc(rh, sizeof(double)*MM); al = realloc(al, sizeof(double)*MM);
    }
    double E = energy(x, g);
    int k = 0, it;
    for (it = 0; it < maxit; it++) {
        double gn2 = 0; for (int i = 0; i < n; i++) gn2 += g[i]*g[i];
        if (sqrt(gn2 / n) < gtol) break;
        for (int i = 0; i < n; i++) d[i] = -g[i];
        int m = k < MM ? k : MM;
        for (int l = 0; l < m; l++) {
            int jj = (k - 1 - l) % MM; double a = 0;
            for (int i = 0; i < n; i++) a += s[jj*n+i]*d[i];
            a *= rh[jj]; al[jj] = a;
            for (int i = 0; i < n; i++) d[i] -= a * y[jj*n+i];
        }
        if (m > 0) {
            int jj = (k - 1) % MM; double yy = 0, sy = 0;
            for (int i = 0; i < n; i++) { yy += y[jj*n+i]*y[jj*n+i]; sy += s[jj*n+i]*y[jj*n+i]; }
            double h = sy / yy; for (int i = 0; i < n; i++) d[i] *= h;
        } else { for (int i = 0; i < n; i++) d[i] *= 0.01; }
        for (int l = m - 1; l >= 0; l--) {
            int jj = (k - 1 - l) % MM; double b = 0;
            for (int i = 0; i < n; i++) b += y[jj*n+i]*d[i];
            b *= rh[jj];
            for (int i = 0; i < n; i++) d[i] += s[jj*n+i] * (al[jj] - b);
        }
        double dg = 0; for (int i = 0; i < n; i++) dg += d[i]*g[i];
        if (dg > 0) { for (int i = 0; i < n; i++) d[i] = -d[i]; }
        double dn = 0; for (int i = 0; i < n; i++) dn += d[i]*d[i]; dn = sqrt(dn);
        double sc = dn > maxstep ? maxstep / dn : 1.0;
        double En = 0; int tries;
        for (tries = 0; tries < 12; tries++) {
            for (int i = 0; i < n; i++) xn[i] = x[i] + sc * d[i];
            En = energy(xn, gn);
            if (En <= E + 1e-10) break;
            sc *= 0.5;
        }
        if (tries == 12) { k = 0; continue; }
        int jj = k % MM; double sy = 0;
        for (int i = 0; i < n; i++) {
            s[jj*n+i] = xn[i] - x[i]; y[jj*n+i] = gn[i] - g[i]; sy += s[jj*n+i]*y[jj*n+i];
        }
        if (sy > 1e-14) { rh[jj] = 1.0 / sy; k++; }
        memcpy(x, xn, sizeof(double)*n); memcpy(g, gn, sizeof(double)*n); E = En;
    }
    return E;
}

static void center(double *x) {
    double c[3] = {0,0,0};
    for (int i = 0; i < N; i++) for (int k = 0; k < 3; k++) c[k] += x[3*i+k];
    for (int i = 0; i < N; i++) for (int k = 0; k < 3; k++) x[3*i+k] -= c[k] / N;
}

static double pair_scale(void) { // characteristic nn distance
    if (!strcmp(POT, "gupta")) return P[4];
    if (!strcmp(POT, "sc")) return 1.0 / sqrt(2.0);
    if (!strcmp(POT, "dz")) return 1.13;
    if (!strcmp(POT, "mdz")) return 1.1;
    if (!strcmp(POT, "morse")) return 1.0;
    return 1.12;
}

// per-atom energy for surface moves (pair potentials approx; gupta via finite diff not needed: use coordination)
static int worst_atom(const double *x) {
    double rc = 1.35 * pair_scale(); int best = 0, bc = 1 << 30;
    for (int i = 0; i < N; i++) {
        int c = 0;
        for (int j = 0; j < N; j++) if (j != i) {
            double dx = x[3*i]-x[3*j], dy = x[3*i+1]-x[3*j+1], dz = x[3*i+2]-x[3*j+2];
            if (dx*dx+dy*dy+dz*dz < rc*rc) c++;
        }
        if (c < bc || (c == bc && urand() < 0.3)) { bc = c; best = i; }
    }
    return best;
}

static void write_xyz(FILE *f, const double *x, double E) {
    fprintf(f, "%d\nE= %.10f\n", N, E);
    for (int i = 0; i < N; i++)
        fprintf(f, "%s %.12f %.12f %.12f\n", typ[i] ? "B" : "A", x[3*i], x[3*i+1], x[3*i+2]);
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage\n"); return 1; }
    strcpy(POT, argv[1]);
    int np = sscanf(argv[2], "%lf %lf %lf %lf %lf %lf %lf %lf", &P[0],&P[1],&P[2],&P[3],&P[4],&P[5],&P[6],&P[7]);
    (void)np;
    N = atoi(argv[3]); int seed = atoi(argv[4]); long steps = atol(argv[5]);
    double T = atof(argv[6]), step = atof(argv[7]);
    const char *init = argc > 8 ? argv[8] : "-";
    NB = argc > 9 ? atoi(argv[9]) : 0;
    const char *outf = argc > 10 ? argv[10] : "best.xyz";
    double target = argc > 11 ? atof(argv[11]) : -1e300;
    srand(seed);
    typ = calloc(N, sizeof(int));
    double *x = malloc(sizeof(double)*3*N), *xb = malloc(sizeof(double)*3*N), *xc = malloc(sizeof(double)*3*N);
    double sc = pair_scale();
    double R = sc * (0.6 * cbrt((double)N) + 0.5);
    int loaded = 0;
    if (strcmp(init, "-")) {
        FILE *f = fopen(init, "r");
        if (f) {
            int n0; char line[512];
            // plain points file (3 columns per line) or xyz
            int cnt = 0; double a, b, c; char t[8];
            while (fgets(line, sizeof line, f) && cnt < N) {
                if (sscanf(line, "%7s %lf %lf %lf", t, &a, &b, &c) == 4 && (t[0]=='A'||t[0]=='B')) {
                    x[3*cnt]=a; x[3*cnt+1]=b; x[3*cnt+2]=c; typ[cnt] = (t[0]=='B'); cnt++;
                } else if (sscanf(line, "%lf %lf %lf", &a, &b, &c) == 3) {
                    x[3*cnt]=a; x[3*cnt+1]=b; x[3*cnt+2]=c; cnt++;
                }
            }
            fclose(f); n0 = cnt;
            // fill remaining atoms at random surface positions; extra atoms are dropped (cnt capped at N)
            for (int i = n0; i < N; i++) {
                double u[3]; double nn;
                do { for (int k=0;k<3;k++) u[k]=2*urand()-1; nn = u[0]*u[0]+u[1]*u[1]+u[2]*u[2]; } while (nn>1||nn<1e-3);
                nn = sqrt(nn); double rr = 0;
                for (int j = 0; j < n0; j++) { double d = sqrt(x[3*j]*x[3*j]+x[3*j+1]*x[3*j+1]+x[3*j+2]*x[3*j+2]); if (d > rr) rr = d; }
                for (int k=0;k<3;k++) x[3*i+k] = u[k]/nn * (rr + 0.8*sc);
            }
            loaded = 1;
        }
    }
    if (!loaded) for (int i = 0; i < 3*N; i++) x[i] = (2*urand()-1) * R;
    if (NB > 0 && !loaded) for (int i = N - NB; i < N; i++) typ[i] = 1;
    if (NB > 0 && loaded) { int nb = 0; for (int i=0;i<N;i++) nb += typ[i]; if (nb != NB) { for (int i=0;i<N;i++) typ[i] = i >= N-NB; } }
    center(x);
    double E = lbfgs(x, 20000, 1e-6, 0.2 * sc), Eb = E;
    memcpy(xb, x, sizeof(double)*3*N);
    long since = 0;
    clock_t t0 = clock();
    for (long s = 0; s < steps; s++) {
        memcpy(xc, x, sizeof(double)*3*N);
        double u = urand();
        if (NB > 0 && u < 0.15) { // swap A/B
            int i, j; do { i = rand()%N; j = rand()%N; } while (typ[i] == typ[j]);
            for (int k=0;k<3;k++){ double tt=xc[3*i+k]; xc[3*i+k]=xc[3*j+k]; xc[3*j+k]=tt; }
        } else if (u < 0.45) { // surface relocation of 1-2 weakly bound atoms
            int nm = 1 + (urand() < 0.3);
            for (int q = 0; q < nm; q++) {
                int i = worst_atom(xc);
                double rr = 0;
                for (int j = 0; j < N; j++) { double d = sqrt(xc[3*j]*xc[3*j]+xc[3*j+1]*xc[3*j+1]+xc[3*j+2]*xc[3*j+2]); if (d > rr) rr = d; }
                double v[3], nn;
                do { for (int k=0;k<3;k++) v[k]=2*urand()-1; nn = v[0]*v[0]+v[1]*v[1]+v[2]*v[2]; } while (nn>1||nn<1e-3);
                nn = sqrt(nn);
                for (int k=0;k<3;k++) xc[3*i+k] = v[k]/nn * (rr * (0.85 + 0.15*urand()));
            }
        } else { // random displacement
            for (int i = 0; i < 3*N; i++) xc[i] += (2*urand()-1) * step * sc;
        }
        center(xc);
        // container
        for (int i = 0; i < N; i++) {
            double d = sqrt(xc[3*i]*xc[3*i]+xc[3*i+1]*xc[3*i+1]+xc[3*i+2]*xc[3*i+2]);
            if (d > 2.5 * R) for (int k=0;k<3;k++) xc[3*i+k] *= 0.5 * R / d;
        }
        double En = lbfgs(xc, 20000, 1e-6, 0.2 * sc);
        // reject fragmented / unconverged garbage implicitly via energy
        if (En < E || urand() < exp(-(En - E) / T)) { memcpy(x, xc, sizeof(double)*3*N); E = En; }
        since++;
        if (En < Eb - 1e-7) {
            Eb = En; memcpy(xb, xc, sizeof(double)*3*N); since = 0;
            fprintf(stderr, "step %ld E %.8f t %.1fs\n", s, Eb, (double)(clock()-t0)/CLOCKS_PER_SEC);
            if (Eb < target - 1e-6) { // record beaten: dump immediately
                double *xr = malloc(sizeof(double)*3*N); memcpy(xr, xb, sizeof(double)*3*N);
                double Er = lbfgs(xr, 100000, 1e-9, 0.05*sc);
                FILE *fo = fopen(outf, "w"); write_xyz(fo, xr, Er); fclose(fo); free(xr);
            }
        }
        if (since > 3000) { memcpy(x, xb, sizeof(double)*3*N); E = Eb; since = 0; } // reseed from best
    }
    double Ef = lbfgs(xb, 100000, 1e-9, 0.05 * sc);
    printf("FINAL %s N=%d seed=%d E=%.10f\n", POT, N, seed, Ef);
    FILE *fo = fopen(outf, "w"); write_xyz(fo, xb, Ef); fclose(fo);
    return 0;
}
