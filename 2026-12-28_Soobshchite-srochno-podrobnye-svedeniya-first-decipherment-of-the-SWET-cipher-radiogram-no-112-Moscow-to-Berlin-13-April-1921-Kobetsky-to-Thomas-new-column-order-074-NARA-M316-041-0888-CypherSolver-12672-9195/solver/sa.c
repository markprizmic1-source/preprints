// joint order annealer: sa model.bin wl wh restarts iters seed T0 T1 file...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static uint64_t s;static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static inline double U(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int A,M;static int kc[100][4];static float u[100],pu[100],*G;
static signed char q[8][3000];static int N[8],NM;static float al=1;
static inline float gg(int a,int b,int c,int d){return G[((a*M+b)*M+c)*M+d];}
static float sc(int*o,int w){float t=0,g=0;signed char row[3000];
 for(int m=0;m<NM;m++){int n=N[m],p=0;signed char*Q=q[m];for(int i=0;i<w;i++)for(int r=o[i];r<n;r+=w)row[r]=Q[p++];
  int a=A,b=A,c=A;for(int i=0;i+1<n;i+=2){if(row[i]<0||row[i+1]<0){a=b=c=A;continue;}int x=row[i]*10+row[i+1];int*k=kc[x];t+=u[x];if(k[0]<0)continue;
   float h=0;for(int j=0;j<4&&k[j]>=0;j++){int d=k[j];h+=gg(a,b,c,d);a=b;b=c;c=d;}h-=pu[x];g+=h<-4?-4:h;}}
 return t+al*g;}
int main(int ac,char**v){FILE*f=fopen(v[1],"rb");size_t z=fread(&A,4,1,f);M=A+1;z=fread(kc,4,400,f);z=fread(u,4,100,f);z=fread(pu,4,100,f);G=malloc(4L*M*M*M*M);z=fread(G,4,(size_t)M*M*M*M,f);fclose(f);
 int wl=atoi(v[2]),wh=atoi(v[3]),R=atoi(v[4]);long IT=atol(v[5]);s=88172645463325252ull+atol(v[6])*7919;for(int i=0;i<20;i++)rn();double T0=atof(v[7]),T1=atof(v[8]);
 for(int i=9;i<ac;i++){f=fopen(v[i],"r");char buf[4000];z=fscanf(f,"%3999s",buf);fclose(f);N[NM]=strlen(buf);for(int j=0;j<N[NM];j++)q[NM][j]=buf[j]>='0'&&buf[j]<='9'?buf[j]-'0':-1;NM++;}
 for(int w=wl;w<=wh;w++){float B=-1e9;int bo[64];char lg[8000]="";
  for(int r=0;r<R;r++){int p[64],n[64],o[64];for(int i=0;i<w;i++)p[i]=i;for(int i=w-1;i>0;i--){int j=rn()%(i+1),t=p[i];p[i]=p[j];p[j]=t;}
   al=0.3;float cur=sc(p,w),rb=-1e9;double T=T0;
   for(long it=0;it<IT;it++){if(it%500==0){T=T0*pow(T1/T0,(double)it/IT);al=(double)it/IT<0.2?0.3:1;cur=sc(p,w);}
    memcpy(n,p,sizeof p);int m=rn()%12;
    if(m<4){int i=rn()%w,j=rn()%w,t=n[i];n[i]=n[j];n[j]=t;}
    else if(m<9){int len=1+(rn()%3?rn()%3:rn()%(w/2)),i=rn()%(w-len+1),rest[64],k=0;for(int x=0;x<w;x++)if(x<i||x>=i+len)rest[k++]=p[x];int j=rn()%(k+1);memcpy(n,rest,j*4);memcpy(n+j,p+i,len*4);memcpy(n+j+len,rest+j,(k-j)*4);}
    else if(m<10){int a=rn()%(w),b=rn()%w,d;
      if(a!=b){for(int x=0;x<w;x++){int c=p[x];if(c==a)n[x]=b;else if(a<b&&c>a&&c<=b)n[x]=c-1;else if(a>b&&c>=b&&c<a)n[x]=c+1;}}}
    else {int len=2+rn()%(w/2-1),a=rn()%(w-len+1),b=rn()%(w-len+1);
      int l[64],k=0,inv[64];for(int x=0;x<w;x++)if(x<a||x>=a+len)l[k++]=x;int out[64],c=0;for(int x=0;x<b;x++)out[c++]=l[x];for(int x=0;x<len;x++)out[c++]=a+x;for(int x=b;x<k;x++)out[c++]=l[x];for(int x=0;x<w;x++)inv[out[x]]=x;for(int x=0;x<w;x++)n[x]=inv[p[x]];}
    float x=sc(n,w);if(x>=cur||U()<exp((x-cur)/T)){memcpy(p,n,sizeof p);cur=x;if(al==1&&cur>rb){rb=cur;if(cur>B){B=cur;memcpy(bo,p,sizeof p);}}}}
   sprintf(lg+strlen(lg)," %.0f",rb);}
  printf("%d %.1f |",w,B);for(int i=0;i<w;i++)printf(" %d",bo[i]);printf(" |%s\n",lg);fflush(stdout);}
}
