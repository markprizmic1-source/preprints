// Rigid-body TIP4P water cluster basin hopping. Units: Angstrom, kJ/mol.
// Usage: water N seed steps T init.xyz|- out.xyz target
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

static int N; static double TS = 0.45, RS = 0.6;
static double SIG = 3.153581618, EPS = 0.6486852628, KC = 1389.354738;
static const double QH = 0.52, QM = -1.04;
static double B[4][3]; // body frame sites: O, H1, H2, M
static double urand(void) { return rand() / (RAND_MAX + 1.0); }

static void skew(const double *v, double K[3][3]) {
    K[0][0]=0; K[0][1]=-v[2]; K[0][2]=v[1];
    K[1][0]=v[2]; K[1][1]=0; K[1][2]=-v[0];
    K[2][0]=-v[1]; K[2][1]=v[0]; K[2][2]=0;
}
static void rotmat(const double *p, double R[3][3], double dR[3][3][3]) {
    double th = sqrt(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);
    double K[3][3]; skew(p, K);
    double K2[3][3];
    for (int i=0;i<3;i++) for (int j=0;j<3;j++){ K2[i][j]=0; for(int k=0;k<3;k++) K2[i][j]+=K[i][k]*K[k][j]; }
    double a, b;
    if (th < 1e-8) { a = 1; b = 0.5; } else { a = sin(th)/th; b = (1-cos(th))/(th*th); }
    for (int i=0;i<3;i++) for (int j=0;j<3;j++) R[i][j] = (i==j) + a*K[i][j] + b*K2[i][j];
    if (!dR) return;
    if (th < 1e-8) {
        for (int c=0;c<3;c++){ double e[3]={0,0,0}; e[c]=1; skew(e, dR[c]); }
        return;
    }
    // Gallego & Yezzi: dR/dp_c = (p_c [p]x + [p x ((I-R) e_c)]x) R / th^2
    for (int c=0;c<3;c++) {
        double v[3]; for (int i=0;i<3;i++) v[i] = (i==c) - R[i][c];
        double w[3] = { p[1]*v[2]-p[2]*v[1], p[2]*v[0]-p[0]*v[2], p[0]*v[1]-p[1]*v[0] };
        double S[3][3]; skew(w, S);
        double M[3][3];
        for (int i=0;i<3;i++) for (int j=0;j<3;j++) M[i][j] = p[c]*K[i][j] + S[i][j];
        for (int i=0;i<3;i++) for (int j=0;j<3;j++){ double s=0; for(int k=0;k<3;k++) s+=M[i][k]*R[k][j]; dR[c][i][j] = s/(th*th); }
    }
}

static double *S, *F; static double (*DR)[3][3][3]; static double (*R0)[3][3];
// x: [X(3N) | p(3N)]
static double energy(const double *x, double *g) {
    for (int m = 0; m < N; m++) {
        double Rp[3][3], R[3][3], dRp[3][3][3];
        rotmat(x + 3*N + 3*m, Rp, dRp);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){R[i][j]=0;for(int k=0;k<3;k++)R[i][j]+=Rp[i][k]*R0[m][k][j];}
        for(int c=0;c<3;c++)for(int i=0;i<3;i++)for(int j=0;j<3;j++){double t=0;for(int k=0;k<3;k++)t+=dRp[c][i][k]*R0[m][k][j];DR[m][c][i][j]=t;}
        for (int s = 0; s < 4; s++) for (int i = 0; i < 3; i++) {
            double v = x[3*m+i]; for (int k=0;k<3;k++) v += R[i][k]*B[s][k];
            S[12*m+3*s+i] = v;
        }
    }
    memset(F, 0, sizeof(double)*12*N);
    double E = 0;
    static const double q[4] = {0, QH, QH, QM};
    for (int a = 0; a < N; a++) for (int b = a+1; b < N; b++) {
        // O-O LJ
        double d[3]; for (int i=0;i<3;i++) d[i] = S[12*a+i]-S[12*b+i];
        double r2 = d[0]*d[0]+d[1]*d[1]+d[2]*d[2];
        double sr2 = SIG*SIG/r2, sr6 = sr2*sr2*sr2;
        E += 4*EPS*(sr6*sr6 - sr6);
        double f = 4*EPS*(-12*sr6*sr6 + 6*sr6)/r2; // dE/dr / r
        for (int i=0;i<3;i++){ F[12*a+i] += f*d[i]; F[12*b+i] -= f*d[i]; }
        for (int s = 1; s < 4; s++) for (int t = 1; t < 4; t++) {
            double e[3]; for (int i=0;i<3;i++) e[i] = S[12*a+3*s+i]-S[12*b+3*t+i];
            double rr = sqrt(e[0]*e[0]+e[1]*e[1]+e[2]*e[2]);
            double v = KC*q[s]*q[t]/rr;
            E += v;
            double ff = -v/(rr*rr);
            for (int i=0;i<3;i++){ F[12*a+3*s+i] += ff*e[i]; F[12*b+3*t+i] -= ff*e[i]; }
        }
    }
    if (g) {
        for (int m = 0; m < N; m++) {
            for (int i=0;i<3;i++){ double s=0; for (int st=0;st<4;st++) s += F[12*m+3*st+i]; g[3*m+i] = s; }
            for (int c=0;c<3;c++){
                double s=0;
                for (int st=0;st<4;st++) for (int i=0;i<3;i++){ double v=0; for(int k=0;k<3;k++) v+=DR[m][c][i][k]*B[st][k]; s += F[12*m+3*st+i]*v; }
                g[3*N+3*m+c] = s;
            }
        }
    }
    return E;
}

static void normp(double *x) { // fold rotation into reference, reset p=0
    for (int m=0;m<N;m++){ double *p = x+3*N+3*m, Rp[3][3], R[3][3];
        rotmat(p, Rp, NULL);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){R[i][j]=0;for(int k=0;k<3;k++)R[i][j]+=Rp[i][k]*R0[m][k][j];}
        memcpy(R0[m], R, sizeof R); p[0]=p[1]=p[2]=0; }
}

#define MM 10
static double lbfgs(double *x, int maxit, double gtol) {
    int n = 6*N;
    static double *g,*s,*y,*rh,*al,*d,*xn,*gn; static int cap=0;
    if (cap < n) { cap=n; g=realloc(g,8*n); d=realloc(d,8*n); xn=realloc(xn,8*n); gn=realloc(gn,8*n);
        s=realloc(s,8*n*MM); y=realloc(y,8*n*MM); rh=realloc(rh,8*MM); al=realloc(al,8*MM); }
    double E = energy(x, g); int k = 0;
    for (int it = 0; it < maxit; it++) {
        double gn2=0; for (int i=0;i<n;i++) gn2+=g[i]*g[i];
        if (sqrt(gn2/n) < gtol) break;
        for (int i=0;i<n;i++) d[i]=-g[i];
        int m = k<MM?k:MM;
        for (int l=0;l<m;l++){ int j=(k-1-l)%MM; double a=0; for(int i=0;i<n;i++) a+=s[j*n+i]*d[i]; a*=rh[j]; al[j]=a; for(int i=0;i<n;i++) d[i]-=a*y[j*n+i]; }
        if (m>0){ int j=(k-1)%MM; double yy=0,sy=0; for(int i=0;i<n;i++){yy+=y[j*n+i]*y[j*n+i]; sy+=s[j*n+i]*y[j*n+i];} for(int i=0;i<n;i++) d[i]*=sy/yy; }
        else for (int i=0;i<n;i++) d[i]*=0.001;
        for (int l=m-1;l>=0;l--){ int j=(k-1-l)%MM; double b=0; for(int i=0;i<n;i++) b+=y[j*n+i]*d[i]; b*=rh[j]; for(int i=0;i<n;i++) d[i]+=s[j*n+i]*(al[j]-b); }
        double dg=0; for(int i=0;i<n;i++) dg+=d[i]*g[i];
        if (dg>0) for(int i=0;i<n;i++) d[i]=-d[i];
        double dn=0; for(int i=0;i<n;i++) dn+=d[i]*d[i]; dn=sqrt(dn);
        double sc = dn>0.3 ? 0.3/dn : 1.0, En=0; int tr;
        for (tr=0;tr<14;tr++){ for(int i=0;i<n;i++) xn[i]=x[i]+sc*d[i]; En=energy(xn,gn); if (En<=E+1e-9) break; sc*=0.5; }
        if (tr==14){ if (k==0) break; k=0; continue; }
        int j=k%MM; double sy=0;
        for(int i=0;i<n;i++){ s[j*n+i]=xn[i]-x[i]; y[j*n+i]=gn[i]-g[i]; sy+=s[j*n+i]*y[j*n+i]; }
        if (sy>1e-14){ rh[j]=1/sy; k++; }
        memcpy(x,xn,8*n); memcpy(g,gn,8*n); E=En;
    }
    return E;
}

static void logmap(double R[3][3], double *p) {
    double c = (R[0][0]+R[1][1]+R[2][2]-1)/2; if (c>1) c=1; if (c<-1) c=-1;
    double th = acos(c);
    if (th < 1e-9) { p[0]=p[1]=p[2]=0; return; }
    if (M_PI - th < 1e-6) { // near pi
        int i = 0; if (R[1][1]>R[i][i]) i=1; if (R[2][2]>R[i][i]) i=2;
        double v[3]; for (int k=0;k<3;k++) v[k] = (R[k][i] + (k==i)) ; double nn=sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);
        for (int k=0;k<3;k++) p[k]=v[k]/nn*th; return;
    }
    double s = th/(2*sin(th));
    p[0]=s*(R[2][1]-R[1][2]); p[1]=s*(R[0][2]-R[2][0]); p[2]=s*(R[1][0]-R[0][1]);
}

static void write_xyz(const char *fn, const double *x, double E) {
    FILE *f = fopen(fn,"w"); fprintf(f,"%d\nEnergy = %.10f kJ/mol\n",3*N,E);
    energy(x, NULL);
    const char *nm[3]={"O","H","H"};
    for (int m=0;m<N;m++) for (int s=0;s<3;s++) fprintf(f,"%s %.8f %.8f %.8f\n",nm[s],S[12*m+3*s],S[12*m+3*s+1],S[12*m+3*s+2]);
    fclose(f);
}

static void random_rot(double *p, double maxang) {
    double v[3], nn; do { for(int k=0;k<3;k++) v[k]=2*urand()-1; nn=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]; } while(nn>1||nn<1e-4);
    nn = sqrt(nn); double ang = maxang*urand();
    // compose: R_new = R(v*ang) R(p)
    double R1[3][3], R2[3][3], R[3][3], w[3]={v[0]/nn*ang,v[1]/nn*ang,v[2]/nn*ang};
    rotmat(w,R1,NULL); rotmat(p,R2,NULL);
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){R[i][j]=0;for(int k=0;k<3;k++)R[i][j]+=R1[i][k]*R2[k][j];}
    logmap(R,p);
}

int main(int argc, char **argv) {
    if (getenv("WEPS")) EPS = atof(getenv("WEPS")); if (getenv("WKC")) KC = atof(getenv("WKC")); if (getenv("WSIG")) SIG = atof(getenv("WSIG"));
    if (getenv("WTS")) TS = atof(getenv("WTS")); if (getenv("WRS")) RS = atof(getenv("WRS"));
    N = atoi(argv[1]); int seed = atoi(argv[2]); long steps = atol(argv[3]); double T = atof(argv[4]);
    const char *init = argv[5], *outf = argv[6]; double target = argc>7 ? atof(argv[7]) : -1e300;
    srand(seed);
    double ang = 104.52/2*M_PI/180, roh = 0.9572;
    double Bv[4][3] = {{0,0,0},{roh*sin(ang),0,roh*cos(ang)},{-roh*sin(ang),0,roh*cos(ang)},{0,0,0.15}};
    memcpy(B, Bv, sizeof B);
    S = malloc(8*12*N); F = malloc(8*12*N); DR = malloc(sizeof(*DR)*N);
    double *x = malloc(8*6*N), *xb = malloc(8*6*N), *xc = malloc(8*6*N);
    double (*Rc)[3][3] = malloc(sizeof(*Rc)*N), (*Rt)[3][3] = malloc(sizeof(*Rt)*N), (*Rb)[3][3] = malloc(sizeof(*Rb)*N);
    for (int m=0;m<N;m++) for(int i=0;i<3;i++)for(int j=0;j<3;j++) Rc[m][i][j]=(i==j);
    size_t RS_ = sizeof(*Rc)*N;
    int n0 = 0;
    if (strcmp(init,"-")) {
        FILE *f = fopen(init,"r"); char line[512]; double at[3][3]; int ia=0;
        while (fgets(line,sizeof line,f) && n0 < N) {
            char t[8]; double a,b,c;
            if (sscanf(line,"%7s %lf %lf %lf",t,&a,&b,&c)==4 && (t[0]=='O'||t[0]=='H')) {
                at[ia][0]=a; at[ia][1]=b; at[ia][2]=c; ia++;
                if (ia==3) { ia=0;
                    double z[3],xx[3],y[3];
                    for(int k=0;k<3;k++){ z[k]=at[1][k]+at[2][k]-2*at[0][k]; xx[k]=at[1][k]-at[2][k]; }
                    double nz=sqrt(z[0]*z[0]+z[1]*z[1]+z[2]*z[2]), nx=sqrt(xx[0]*xx[0]+xx[1]*xx[1]+xx[2]*xx[2]);
                    for(int k=0;k<3;k++){ z[k]/=nz; xx[k]/=nx; }
                    y[0]=z[1]*xx[2]-z[2]*xx[1]; y[1]=z[2]*xx[0]-z[0]*xx[2]; y[2]=z[0]*xx[1]-z[1]*xx[0];
                    double R[3][3]; for(int k=0;k<3;k++){ R[k][0]=xx[k]; R[k][1]=y[k]; R[k][2]=z[k]; }
                    for(int k=0;k<3;k++) x[3*n0+k]=at[0][k];
                    memcpy(Rc[n0], R, sizeof R); x[3*N+3*n0]=x[3*N+3*n0+1]=x[3*N+3*n0+2]=0; n0++;
                }
            }
        }
        fclose(f);
    }
    double rad = 2.0*cbrt((double)N) + 1.0;
    for (int m = n0; m < N; m++) { // add extra molecules on surface
        double v[3],nn; do{for(int k=0;k<3;k++)v[k]=2*urand()-1; nn=v[0]*v[0]+v[1]*v[1]+v[2]*v[2];}while(nn>1||nn<1e-3); nn=sqrt(nn);
        double c[3]={0,0,0}, rr=0; for(int j=0;j<n0;j++) for(int k=0;k<3;k++) c[k]+=x[3*j+k]/(n0?n0:1);
        for(int j=0;j<n0;j++){ double d=0; for(int k=0;k<3;k++) d+=(x[3*j+k]-c[k])*(x[3*j+k]-c[k]); if (sqrt(d)>rr) rr=sqrt(d); }
        if (n0==0) rr = rad*urand();
        for(int k=0;k<3;k++) x[3*m+k] = c[k] + v[k]/nn*(rr+2.8);
        for(int k=0;k<3;k++) x[3*N+3*m+k] = (2*urand()-1)*M_PI/1.8;
    }
    R0 = Rc; double E = lbfgs(x, 50000, 1e-5), Eb = E; normp(x);
    memcpy(xb, x, 8*6*N); memcpy(Rb, Rc, RS_);
    clock_t t0 = clock(); long since = 0, nbad = 0;
    for (long st = 0; st < steps; st++) {
        memcpy(xc, x, 8*6*N); memcpy(Rt, Rc, RS_); R0 = Rt;
        double u = urand();
        if (u < 0.5) { // global small perturbation
            for (int m=0;m<N;m++){ for(int k=0;k<3;k++) xc[3*m+k] += (2*urand()-1)*TS; random_rot(xc+3*N+3*m, RS); }
        } else if (u < 0.8) { // reorient 1-3 molecules strongly (H-bond topology)
            int nm = 1 + rand()%3;
            for (int q=0;q<nm;q++){ int m = rand()%N; random_rot(xc+3*N+3*m, M_PI); }
        } else { // move a molecule to the surface (furthest-from-center direction random)
            int m = rand()%N; double c[3]={0,0,0}, rr=0;
            for(int j=0;j<N;j++) for(int k=0;k<3;k++) c[k]+=xc[3*j+k]/N;
            for(int j=0;j<N;j++){ double d=0; for(int k=0;k<3;k++) d+=(xc[3*j+k]-c[k])*(xc[3*j+k]-c[k]); if (sqrt(d)>rr) rr=sqrt(d); }
            double v[3],nn; do{for(int k=0;k<3;k++)v[k]=2*urand()-1; nn=v[0]*v[0]+v[1]*v[1]+v[2]*v[2];}while(nn>1||nn<1e-3); nn=sqrt(nn);
            for(int k=0;k<3;k++) xc[3*m+k] = c[k]+v[k]/nn*(rr+0.5);
            random_rot(xc+3*N+3*m, M_PI);
        }
        double En = lbfgs(xc, 50000, 1e-5); normp(xc);
        // reject evaporated molecules: max O-O nearest-neighbour > 4 A
        int bad = 0;
        energy(xc, NULL);
        for (int a=0;a<N && !bad;a++){ double mn=1e9; for(int b=0;b<N;b++) if(b!=a){ double d=0; for(int k=0;k<3;k++){double t=S[12*a+k]-S[12*b+k]; d+=t*t;} if(d<mn) mn=d; } if (mn > 16) bad=1; }
        if (bad) { nbad++; continue; }
        if (En < E || urand() < exp(-(En-E)/T)) { memcpy(x, xc, 8*6*N); memcpy(Rc, Rt, RS_); E = En; }
        since++;
        if (En < Eb - 1e-6) { Eb = En; memcpy(xb, xc, 8*6*N); memcpy(Rb, Rt, RS_); since = 0;
            fprintf(stderr,"step %ld E %.6f t %.1f\n", st, Eb, (double)(clock()-t0)/CLOCKS_PER_SEC);
            if (Eb < target - 1e-4) { R0 = Rb; write_xyz(outf, xb, Eb); R0 = Rt; }
        }
        if (since > 2000) { memcpy(x, xb, 8*6*N); memcpy(Rc, Rb, RS_); E = Eb; since = 0; }
    }
    R0 = Rb; double Ef = lbfgs(xb, 100000, 1e-8); normp(xb);
    printf("FINAL tip4p N=%d seed=%d E=%.8f bad=%ld\n", N, seed, Ef, nbad);
    write_xyz(outf, xb, Ef);
    return 0;
}
