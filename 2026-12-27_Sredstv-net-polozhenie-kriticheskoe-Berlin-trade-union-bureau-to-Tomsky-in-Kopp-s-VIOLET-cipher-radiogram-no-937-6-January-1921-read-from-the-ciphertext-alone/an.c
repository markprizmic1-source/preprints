// gapped columnar annealer: an file N Wmin Wmax restarts iters extra shuffle seed fixedorder("-" or comma list, plaintext col per wire block)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static float *L4;static uint64_t S;
static inline uint32_t R(){S^=S<<13;S^=S>>7;S^=S<<17;return S>>32;}
static inline int rn(int n){return ((uint64_t)R()*n)>>32;}
static inline double ru(){return R()/4294967296.0;}
#define MX 1400
static int8_t c[MX];int n,N;
typedef struct{int o[64];int ni,nd;int in[80],de[80];}St;
static int W;static double PEN=2.5;
static int8_t tape[MX],pt[MX];
static double eval(St*s){
  static uint8_t ic[MX+1],dc[MX+1];memset(ic,0,n+1);memset(dc,0,n+1);
  for(int i=0;i<s->ni;i++)ic[s->in[i]]++;for(int i=0;i<s->nd;i++)dc[s->de[i]]=1;
  int k=0;for(int i=0;i<=n;i++){for(int j=0;j<ic[i];j++)if(k<N)tape[k++]=-1;if(i<n&&!dc[i]&&k<N)tape[k++]=c[i];}
  while(k<N)tape[k++]=-1;
  int r=N/W,e=N%W,p=0;
  for(int b=0;b<W;b++){int j=s->o[b];int h=r+(j<e);for(int i=0;i<h;i++)pt[i*W+j]=tape[p++];}
  double t=0;int run=0;int idx=0;
  for(int i=0;i<N;i++){int a=pt[i];if(a<0){run=0;idx=0;continue;}idx=(idx*26+a)%456976;run++;if(run>=4)t+=L4[idx];}
  int dup=0;for(int i=0;i<=n;i++)dup+=0;
  return t-PEN*(s->nd);
}
int main(int ac,char**av){
  L4=malloc(456976*4);FILE*f=fopen("l4.bin","rb");if(fread(L4,4,456976,f)!=456976)return 1;fclose(f);
  f=fopen(av[1],"r");int ch;while((ch=fgetc(f))!=EOF){if(ch>='a'&&ch<='z')c[n++]=ch-97;else if(ch=='?')c[n++]=-1;}
  N=atoi(av[2]);if(!N)N=n;int w0=atoi(av[3]),w1=atoi(av[4]),rs=atoi(av[5]);long it=atol(av[6]);int ex=atoi(av[7]),sh=atoi(av[8]);S=88172645463325252ULL^((uint64_t)atoi(av[9])*7919*1000003);for(int i=0;i<20;i++)R();
  int fo[64],fw=0;if(ac>10&&av[10][0]!='-'){for(char*q=strtok(av[10],",");q;q=strtok(0,","))fo[fw++]=atoi(q);}
  if(sh)for(int i=n-1;i>0;i--){int j=rn(i+1);int8_t t=c[i];c[i]=c[j];c[j]=t;}
  for(W=w0;W<=w1;W++){double gb=-1e9;St gs;if(fw)W=fw;int hits=0;double rb[200];
   for(int q=0;q<rs;q++){St s;for(int i=0;i<W;i++)s.o[i]=i;if(fw)memcpy(s.o,fo,sizeof fo);else for(int i=W-1;i>0;i--){int j=rn(i+1);int t=s.o[i];s.o[i]=s.o[j];s.o[j]=t;}
    s.nd=ex;if(n>N)s.nd=ex+n-N;s.ni=s.nd+N-n;for(int i=0;i<s.ni;i++)s.in[i]=rn(n+1);
    for(int i=0;i<s.nd;i++)s.de[i]=rn(n);
    double e=eval(&s),b=e;St bs=s;double T0=6,T1=0.4;
    for(long k=0;k<it;k++){double T=T0*pow(T1/T0,(double)k/it);St u=s;
      int m=rn(100);int ed=u.ni+u.nd;
      if(fw&&!ed)break;
      if((fw||m<(ed?25:0))){int z=rn(ed);int*p=z<u.ni?&u.in[z]:&u.de[z-u.ni];int lim=z<u.ni?n+1:n;
        int y=rn(10);if(y<5){*p+=rn(13)-6;}else if(y<7&&u.ni>1&&z<u.ni){*p=u.in[rn(u.ni)];}else *p=rn(lim);if(*p<0||*p>=lim)continue;
        if(z>=u.ni){int bad=0;for(int i=0;i<u.nd;i++)if(i!=z-u.ni&&u.de[i]==*p)bad=1;if(bad)continue;}}
      else if(m<65){int a=rn(W),d=rn(W);int t=u.o[a];u.o[a]=u.o[d];u.o[d]=t;}
      else { // shift a block of plaintext columns
        int inv[64];for(int i=0;i<W;i++)inv[u.o[i]]=i;int l=1+rn(W/2),a=rn(W-l+1),d=rn(W-l+1);int tmp[64],rst[64],x=0;
        for(int i=0;i<l;i++)tmp[i]=inv[a+i];for(int i=0;i<W;i++)if(i<a||i>=a+l)rst[x++]=inv[i];
        x=0;int y=0;for(int i=0;i<W;i++){if(i>=d&&i<d+l)inv[i]=tmp[y++];else inv[i]=rst[x++];}
        for(int i=0;i<W;i++)u.o[inv[i]]=i;}
      double g=eval(&u);if(g>=e||ru()<exp((g-e)/T)){s=u;e=g;if(e>b){b=e;bs=s;}}}
    rb[q]=b;if(b>gb){gb=b;gs=bs;}}
   for(int q=0;q<rs;q++)if(rb[q]>gb-3)hits++;
   eval(&gs);printf("W%d %.3f hits %d/%d ",W,gb/N,hits,rs);for(int i=0;i<N;i++)putchar(pt[i]<0?'?':97+pt[i]);printf(" o=");for(int i=0;i<W;i++)printf("%d,",gs.o[i]);
   printf(" ins=");for(int i=0;i<gs.ni;i++)printf("%d,",gs.in[i]);printf(" del=");for(int i=0;i<gs.nd;i++)printf("%d,",gs.de[i]);puts("");fflush(stdout);if(fw)break;}
}
