/* pattern enumeration + pair matching score for even-width SWET columnar. usage: pm ct.txt W topK */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int N,W,Q,R; char ct[3000]; float plp[100];
float *SC; int NS; int segid[40][41][2]; int seglen[2000],segst[2000];
static float S(int a,int b){ int L=seglen[a]<seglen[b]?seglen[a]:seglen[b]; float v=0; const char*x=ct+segst[a],*y=ct+segst[b];
  for(int r=0;r<L;r++){ if(x[r]=='?'||y[r]=='?')continue; v+=plp[(x[r]-'0')*10+y[r]-'0'];} return v;}
typedef struct{float s; unsigned long long p;} T; T *top; int K,nt=0;
int cmpT(const void*a,const void*b){float x=((T*)a)->s,y=((T*)b)->s;return x<y?1:x>y?-1:0;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%s",ct)!=1)return 1; fclose(f); N=strlen(ct);
  f=fopen("pairlp.txt","r"); for(int i=0;i<100;i++) if(fscanf(f,"%f",&plp[i])!=1) return 2; fclose(f);
  W=atoi(argv[2]); K=atoi(argv[3]); Q=N/W; R=N%W;
  NS=0; for(int j=0;j<W;j++) for(int m=0;m<=R&&m<=j;m++) for(int l=0;l<2;l++){ int st=j*Q+m, L=Q+l; if(st+L>N){segid[j][m][l]=-1;continue;} segid[j][m][l]=NS; segst[NS]=st; seglen[NS]=L; NS++; }
  SC=malloc(sizeof(float)*NS*NS);
  for(int a=0;a<NS;a++) for(int b=0;b<NS;b++) SC[a*NS+b]= a==b?-1e9:S(a,b);
  top=malloc(sizeof(T)*(K+1));
  unsigned long long p= R? ((1ULL<<R)-1) : 0, lim=1ULL<<W; long cnt=0;
  int sid[40];
  while(1){
    int m=0,ok=1; for(int j=0;j<W;j++){ int l=(p>>j)&1; sid[j]=segid[j][m][l]; if(sid[j]<0){ok=0;break;} m+=l; }
    if(ok){ float tot=0;
      for(int i=0;i<W;i++){ float best=-1e9; int li=(p>>i)&1; for(int j=0;j<W;j++){ if(j==i||(((p>>j)&1)!=li))continue; float w=SC[sid[i]*NS+sid[j]], w2=SC[sid[j]*NS+sid[i]]; if(w2>w)w=w2; if(w>best)best=w;} tot+=best; }
      if(nt<K){top[nt].s=tot;top[nt].p=p;nt++; if(nt==K)qsort(top,nt,sizeof(T),cmpT);}
      else if(tot>top[K-1].s){ int i=K-1; while(i>0&&top[i-1].s<tot){top[i]=top[i-1];i--;} top[i].s=tot;top[i].p=p; }
    }
    cnt++;
    if(R==0||R==W) break;
    unsigned long long c=p&-p, rr=p+c; p=(((rr^p)>>2)/c)|rr; if(p>=lim)break;
  }
  if(nt<K) qsort(top,nt,sizeof(T),cmpT);
  fprintf(stderr,"W %d patterns %ld\n",W,cnt);
  for(int i=0;i<nt;i++){ printf("%.2f ",top[i].s); for(int j=0;j<W;j++) putchar('0'+((top[i].p>>j)&1)); printf("\n"); }
}
