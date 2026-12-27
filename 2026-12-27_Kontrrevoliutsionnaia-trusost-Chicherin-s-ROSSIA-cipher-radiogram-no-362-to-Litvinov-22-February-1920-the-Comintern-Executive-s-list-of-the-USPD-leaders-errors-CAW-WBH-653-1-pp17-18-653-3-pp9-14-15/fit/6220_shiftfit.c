#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define W 25
#define H 35
static float *Q; static int n; static unsigned char S[1200];
static unsigned long long x=88172645463325252ULL; static inline unsigned long long R(){x^=x<<13;x^=x>>7;x^=x<<17;return x;} static inline double U(){return (R()>>11)*(1.0/9007199254740992.0);}
static int o[W]; static double MU; static int BND=10;
typedef struct{int a[W],b[W],s[W];} P;
static unsigned char G[W*H];
static double pen(P*p){double t=abs(p->a[0]); for(int k=0;k<W;k++){t+=abs(p->b[k]-p->a[k]); if(k+1<W)t+=abs(p->a[k+1]-p->b[k]);} return t;}
static double sc(P*p){ for(int k=0;k<W;k++)for(int r=0;r<H;r++){int st=35*k+r+(r<p->s[k]?p->a[k]:p->b[k]); G[r*W+o[k]]=(st>=0&&st<n)?S[st]:26;}
  double s=0; for(int i=3;i<W*H;i++)s+=Q[((G[i-3]*27+G[i-2])*27+G[i-1])*27+G[i]]; return s/(W*H-3);}
int main(int ac,char**av){Q=malloc(531441*4);FILE*f=fopen("lm.bin","rb");if(fread(Q,4,531441,f)){};fclose(f);
 f=fopen(av[1],"r");int ch;while((ch=fgetc(f))!=EOF){if(ch>='a'&&ch<='z')S[n++]=ch-'a';else if(ch=='?')S[n++]=26;}fclose(f);
 int RS=atoi(av[2]);long IT=atol(av[3]);x^=atoll(av[4])*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)R();
 MU=getenv("MU")?atof(getenv("MU")):0.004; BND=getenv("BND")?atoi(getenv("BND")):10; {char*q=getenv("ORD");for(int i=0;i<W;i++)o[i]=strtol(q,&q,10);}
 if(ac>5){for(int i=n-1;i>0;i--){int j=R()%(i+1);int t=S[i];S[i]=S[j];S[j]=t;}}
 double B=-99;P bp;
 for(int r=0;r<RS;r++){P p;for(int k=0;k<W;k++){p.a[k]=p.b[k]=0;p.s[k]=H;} double raw=sc(&p),s=raw-MU*pen(&p);
  for(long it=0;it<IT;it++){double T=0.03*pow(0.02,(double)it/IT);P t=p;int k=R()%W,m=R()%8,d=(R()%2?1:-1)*(1+R()%3);
   if(m<3){for(int j=k;j<W;j++){if(j>k||R()%2==0){t.a[j]+=d;} t.b[j]+=d;} }            // global shift from k on
   else if(m<4){t.a[k]+=d;}
   else if(m<5){t.b[k]+=d;}
   else if(m<7){t.s[k]=R()%(H+1); }
   else {t.s[k]+=(R()%2?1:-1)*(1+R()%4); if(t.s[k]<0)t.s[k]=0; if(t.s[k]>H)t.s[k]=H;}
   int bad=0; for(int j=0;j<W;j++) if(abs(t.a[j])>BND||abs(t.b[j])>BND) bad=1; if(bad) continue; double q=sc(&t)-MU*pen(&t); if(q>=s||U()<exp((q-s)/T)){p=t;s=q;if(s>B){B=s;bp=p;}}}}
 double raw=sc(&bp); printf("%.4f raw %.4f pen %.0f\n",B,raw,pen(&bp));
 for(int k=0;k<W;k++)printf("blk%02d col%02d a%+d s%d b%+d\n",k,o[k],bp.a[k],bp.s[k],bp.b[k]);
 if(ac<=5){sc(&bp);for(int r=0;r<H;r++){for(int c=0;c<W;c++)putchar(G[r*W+c]==26?'?':'a'+G[r*W+c]);putchar('\n');}}
}
