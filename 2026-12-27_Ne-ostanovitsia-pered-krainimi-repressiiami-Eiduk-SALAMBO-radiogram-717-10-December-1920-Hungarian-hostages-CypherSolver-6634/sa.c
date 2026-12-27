// ragged columnar SA, multi-tape. stdin: lines "L letters(L, ?=mask)"; args lm W iters restarts seed T0
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
float*LM;int W,NT;int L[8];unsigned char w[8][3000],p[3000];unsigned long long rs;
#define R (rs^=rs<<13,rs^=rs>>7,rs^=rs<<17)
static double sc(int*P){double s=0;for(int t=0;t<NT;t++){int q=L[t]/W,r=L[t]%W,o=0;for(int k=0;k<W;k++){int c=P[k],h=q+(c<r);unsigned char*x=w[t]+o;for(int i=0,j=c;i<h;i++,j+=W)p[j]=x[i];o+=h;}
 int a=26,b=26,c=26;for(int i=0;i<L[t];i++){int d=p[i];s+=LM[((a*27+b)*27+c)*27+d];a=b;b=c;c=d;}}return s;}
int main(int n,char**v){FILE*f=fopen(v[1],"rb");LM=malloc(531441*4);fread(LM,4,531441,f);W=atoi(v[2]);long it=atol(v[3]);int rst=atoi(v[4]);rs=strtoull(v[5],0,10)*2654435761ULL+88172645463325252ULL;double T0=atof(v[6]);
char b[4000];int tot=0;while(scanf("%d %3999s",&L[NT],b)==2){for(int i=0;i<L[NT];i++)w[NT][i]=b[i]=='?'?26:b[i]-'a';tot+=L[NT];NT++;}
for(int z=0;z<rst;z++){int P[64],Q[64],B[64];for(int i=0;i<W;i++)P[i]=i;for(int i=W-1;i>0;i--){int j=R%(i+1),x=P[i];P[i]=P[j];P[j]=x;}double c=sc(P),bs=c;memcpy(B,P,sizeof P);
for(long k=0;k<it;k++){double T=T0*pow(0.05,(double)k/it);memcpy(Q,P,sizeof P);int m=R%4;int i=R%W,j=R%W;if(m==0){int x=Q[i];Q[i]=Q[j];Q[j]=x;}else if(m==1){int x=Q[i];if(i<j)memmove(Q+i,Q+i+1,(j-i)*4);else memmove(Q+j+1,Q+j,(i-j)*4);Q[j]=x;}
else if(m==2){int len=1+R%(W/2),tmp[64],rest[64],nr=0;i=R%(W-len+1);memcpy(tmp,Q+i,len*4);for(int k2=0;k2<W;k2++)if(k2<i||k2>=i+len)rest[nr++]=Q[k2];j=R%(nr+1);int o=0;for(int a=0;a<j;a++)Q[o++]=rest[a];for(int a=0;a<len;a++)Q[o++]=tmp[a];for(int a=j;a<nr;a++)Q[o++]=rest[a];}
else{ // value cyc shift: relabel plain cols
 int d=1+R%(W-1),lo=R%W,hi=R%W;if(lo>hi){int x=lo;lo=hi;hi=x;}int ln=hi-lo+1;d%=ln;for(int a=0;a<W;a++)if(Q[a]>=lo&&Q[a]<=hi)Q[a]=lo+(Q[a]-lo+d)%ln;}
double s=sc(Q);if(s>=c||(R>>11)*(1.0/9007199254740992.0)<exp((s-c)/T)){c=s;memcpy(P,Q,sizeof P);if(c>bs){bs=c;memcpy(B,P,sizeof P);}}}
printf("%.4f W%d",bs/tot,W);for(int i=0;i<W;i++)printf(" %d",B[i]);puts("");fflush(stdout);}}
