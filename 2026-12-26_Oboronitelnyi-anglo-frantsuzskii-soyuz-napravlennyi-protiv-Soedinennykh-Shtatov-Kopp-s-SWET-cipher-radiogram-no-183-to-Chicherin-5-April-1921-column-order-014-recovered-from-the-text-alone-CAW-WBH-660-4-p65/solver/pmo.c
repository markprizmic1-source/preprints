/* odd-width: pattern enumeration with bound, then per-pattern path SA. usage: pmo ct W topK iters */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int N,W,Q,R; char ct[3000]; float plp[100];
int NS; int segid[40][41][2]; int seglen[2000],segst[2000]; float *SE,*SO;
static void S2(int a,int b,float*e,float*o){ int L=seglen[a]<seglen[b]?seglen[a]:seglen[b]; float ve=0,vo=0; const char*x=ct+segst[a],*y=ct+segst[b];
  for(int r=0;r<L;r++){ if(x[r]=='?'||y[r]=='?')continue; float v=plp[(x[r]-'0')*10+y[r]-'0']; if(r&1)vo+=v; else ve+=v;} *e=ve;*o=vo;}
/* wrap: col W-1 at even row r pairs with col0 at row r+1 */
static float WR(int a,int b){ float v=0; const char*x=ct+segst[a],*y=ct+segst[b]; for(int r=0;r+1<seglen[b]&&r<seglen[a];r+=2){ if(x[r]=='?'||y[r+1]=='?')continue; v+=plp[(x[r]-'0')*10+y[r+1]-'0'];} return v;}
typedef struct{float s; unsigned long long p;} T;
int cmpT(const void*a,const void*b){float x=((T*)a)->s,y=((T*)b)->s;return x<y?1:x>y?-1:0;}
unsigned long long rs=88172645463325252ULL; unsigned rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int sid[40];
static float edge(int k,int a,int b){ return (k&1)? SO[sid[a]*NS+sid[b]] : SE[sid[a]*NS+sid[b]]; }
static float pathscore(int*P){ float s=0; for(int k=0;k<W-1;k++) s+=edge(k,P[k],P[k+1]); s+=WR(sid[P[W-1]],sid[P[0]]); return s; }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%s",ct)!=1)return 1; fclose(f); N=strlen(ct);
  f=fopen("pairlp.txt","r"); for(int i=0;i<100;i++) if(fscanf(f,"%f",&plp[i])!=1) return 2; fclose(f);
  W=atoi(argv[2]); int K=atoi(argv[3]); int IT=atoi(argv[4]); Q=N/W; R=N%W;
  NS=0; for(int j=0;j<W;j++) for(int m=0;m<=R&&m<=j;m++) for(int l=0;l<2;l++){ int st=j*Q+m, L=Q+l; if(st+L>N){segid[j][m][l]=-1;continue;} segid[j][m][l]=NS; segst[NS]=st; seglen[NS]=L; NS++; }
  SE=malloc(sizeof(float)*NS*NS); SO=malloc(sizeof(float)*NS*NS);
  for(int a=0;a<NS;a++) for(int b=0;b<NS;b++){ if(a==b){SE[a*NS+b]=SO[a*NS+b]=-1e6;continue;} S2(a,b,&SE[a*NS+b],&SO[a*NS+b]); }
  T*top=malloc(sizeof(T)*(K+1)); int nt=0;
  unsigned long long p= R? ((1ULL<<R)-1):0, lim=1ULL<<W; long cnt=0;
  while(1){
    int m=0,ok=1; for(int j=0;j<W;j++){ int l=(p>>j)&1; sid[j]=segid[j][m][l]; if(sid[j]<0){ok=0;break;} m+=l; }
    if(ok){ float tot=0;
      for(int i=0;i<W;i++){ float bl=-1e9,br=-1e9; for(int j=0;j<W;j++){ if(j==i)continue; float a=SE[sid[i]*NS+sid[j]],b=SO[sid[i]*NS+sid[j]],c=SE[sid[j]*NS+sid[i]],d=SO[sid[j]*NS+sid[i]];
          float x=a>b?a:b, y=c>d?c:d; if(x>bl)bl=x; if(y>br)br=y; } tot+=bl+br; }
      if(nt<K){top[nt].s=tot;top[nt].p=p;nt++; if(nt==K)qsort(top,nt,sizeof(T),cmpT);}
      else if(tot>top[K-1].s){int i=K-1; while(i>0&&top[i-1].s<tot){top[i]=top[i-1];i--;} top[i].s=tot;top[i].p=p;}
    }
    cnt++; if(R==0||R==W)break;
    unsigned long long c=p&-p, rr=p+c; p=(((rr^p)>>2)/c)|rr; if(p>=lim)break;
  }
  if(nt<K) qsort(top,nt,sizeof(T),cmpT);
  fprintf(stderr,"W %d patterns %ld\n",W,cnt);
  for(int t=0;t<nt;t++){
    p=top[t].p; int m=0; for(int j=0;j<W;j++){int l=(p>>j)&1; sid[j]=segid[j][m][l]; m+=l;}
    int L[40],S[40],nl=0,ns=0; for(int j=0;j<W;j++) if((p>>j)&1)L[nl++]=j; else S[ns++]=j;
    float gb=-1e9; int GP[40];
    { /* beam over positions: first nl positions long slots, rest short */
      int B=atoi(getenv("BEAM")?getenv("BEAM"):"20000");
      typedef struct{float s; unsigned long long used; signed char path[40];} BS;
      BS*cur=malloc(sizeof(BS)*B), *nx=malloc(sizeof(BS)*(size_t)B*W); int nc=0;
      for(int i=0;i<W;i++){ if(nl>0 && !((p>>i)&1)) continue; if(nl==0 && ((p>>i)&1)) continue; cur[nc].s=0; cur[nc].used=1ULL<<i; cur[nc].path[0]=i; nc++; }
      for(int k=1;k<W;k++){ int nn=0; int needlong = k<nl;
        for(int b=0;b<nc;b++){ for(int j=0;j<W;j++){ if(cur[b].used>>j&1)continue; if((((p>>j)&1)!=0)!=needlong)continue;
            nx[nn]=cur[b]; nx[nn].used|=1ULL<<j; nx[nn].path[k]=j; nx[nn].s+=edge(k-1,cur[b].path[k-1],j); nn++; } }
        /* dedupe on (used,last): keep best */
        { static int *hk=0; static int hs=0; int need=1; while(need<2*nn)need<<=1; if(hs<need){free(hk);hk=malloc(sizeof(int)*need);hs=need;}
          for(int i=0;i<need;i++)hk[i]=-1; int w=0;
          for(int i=0;i<nn;i++){ unsigned long long key=nx[i].used*31+nx[i].path[k]; unsigned long long h=(key*0x9E3779B97F4A7C15ULL)>>17; int sl=h&(need-1);
            while(hk[sl]>=0){ int q=hk[sl]; if(nx[q].used==nx[i].used && nx[q].path[k]==nx[i].path[k]) break; sl=(sl+1)&(need-1);}
            if(hk[sl]<0){ hk[sl]=w; nx[w++]=nx[i]; } else { int q=hk[sl]; if(nx[i].s>nx[q].s) nx[q]=nx[i]; } }
          nn=w; }
        if(nn>B){ float *vals=malloc(sizeof(float)*nn); for(int i=0;i<nn;i++)vals[i]=nx[i].s;
          /* quickselect for B-th largest */
          int lo=0,hi=nn-1,kk=B-1; while(lo<hi){ float pv=vals[(lo+hi)/2]; int i=lo,j=hi; while(i<=j){ while(vals[i]>pv)i++; while(vals[j]<pv)j--; if(i<=j){float t=vals[i];vals[i]=vals[j];vals[j]=t;i++;j--;} } if(kk<=j)hi=j; else if(kk>=i)lo=i; else break; }
          float th=vals[kk]; free(vals); int w=0; for(int i=0;i<nn&&w<B;i++) if(nx[i].s>=th) cur[w++]=nx[i]; nc=w; }
        else { memcpy(cur,nx,sizeof(BS)*nn); nc=nn; }
      }
      for(int b=0;b<nc;b++){ int P[40]; for(int k=0;k<W;k++)P[k]=cur[b].path[k]; float v=pathscore(P); if(v>gb){gb=v;memcpy(GP,P,sizeof P);} }
      free(cur);free(nx);
    }
    int ord[40]; for(int k=0;k<W;k++) ord[GP[k]]=k;
    printf("%.2f %.2f ",top[t].s,gb); for(int j=0;j<W;j++)putchar('0'+((p>>j)&1)); for(int j=0;j<W;j++)printf("%s%d",j?",":" ",ord[j]); printf("\n");
  }
}
