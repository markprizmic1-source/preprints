#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int N; char ct[2000]; int pa[100][2],pn[100]; float *lm;
int W, ord[40]; char pt[2000];
static inline float L4(int a,int b,int c,int d){return lm[27930+((a*30+b)*30+c)*30+d];}
static inline float Lk(int n,signed char*c,int x){ if(n==0)return lm[x]; if(n==1)return lm[30+c[0]*30+x]; return lm[930+(c[0]*30+c[1])*30+x];}
int MODE=0; float plp[100]; double WP=0;
double score(void){
  int k=0;
  for(int c=0;c<W;c++){int col=ord[c]; for(int i=col;i<N;i+=W) pt[i]=ct[k++];}
  double s=0; int n=0,h[3],hn=0;
  for(int i=0;i+1<N;i+=2){
    if(pt[i]=='?'||pt[i+1]=='?'){hn=0;continue;}
    int p=(pt[i]-'0')*10+pt[i+1]-'0'; s+=WP*plp[p];
    if(pn[p]==0){hn=0;s-=1.0;n++;continue;}
    for(int j=0;j<pn[p];j++){int x=pa[p][j];
      if(MODE==1){ s+=lm[x]; } else if(MODE==2){ signed char cc[3]={h[2],0,0}; s+= hn>=1? lm[30+h[hn<3?hn-1:2]*30+x] : lm[x]; } else
      if(hn>=3) s+=L4(h[0],h[1],h[2],x); else {signed char cc[3]={h[0],h[1],h[2]}; s+=Lk(hn,cc,x);} n++;
      if(hn<3)h[hn++]=x; else {h[0]=h[1];h[1]=h[2];h[2]=x;}}
  }
  return s/(n?n:1);
}
unsigned long long rs=88172645463325252ULL; unsigned r(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%s",ct)!=1)return 1; N=strlen(ct);
  for(int i=0;i<100;i++){char t[16];if(fscanf(f,"%s",t)!=1)return 1; if(!strcmp(t,"-1")){pn[i]=0;continue;}
    pn[i]=sscanf(t,"%d,%d",&pa[i][0],&pa[i][1]);}
  fclose(f); lm=malloc(837930*4); f=fopen("lm4.bin","rb"); if(fread(lm,4,837930,f)!=837930)return 2; fclose(f);
  if(getenv("MODE"))MODE=atoi(getenv("MODE")); if(getenv("WP"))WP=atof(getenv("WP"));
  {FILE*g=fopen("pairlp.txt","r"); for(int i=0;i<100;i++) if(fscanf(g,"%f",&plp[i])!=1) return 3; fclose(g);}
  if(getenv("BATCH")){ char line[4000]; while(fgets(line,sizeof line,stdin)){ W=0; char*p=line; while(*p&&*p!='\n'){ord[W++]=strtol(p,&p,10); while(*p==',')p++;} printf("%.5f\n",score()); } return 0; }
  if(argc>7){W=0;char*p=argv[7];while(*p){ord[W++]=strtol(p,&p,10);while(*p==',')p++;}
    if(!getenv("POLISH")){printf("given W %d score %.4f\n",W,score()); return 0;}
    double cur=score(); int imp=1;
    while(imp){ imp=0;
      for(int a=0;a<W/2;a++)for(int b=a+1;b<W/2;b++){ int o2[40]; memcpy(o2,ord,sizeof o2);
        for(int t=0;t<W;t++){ int c=ord[t]; if(c/2==a) ord[t]=2*b+c%2; else if(c/2==b) ord[t]=2*a+c%2; }
        double v=score(); if(v>cur+1e-9){cur=v;imp=1;} else memcpy(ord,o2,sizeof o2);}
      for(int i=0;i<W;i++)for(int j=i+1;j<W;j++){ int t=ord[i];ord[i]=ord[j];ord[j]=t; double v=score(); if(v>cur+1e-9){cur=v;imp=1;} else {t=ord[i];ord[i]=ord[j];ord[j]=t;} }
      for(int a=0;a<W;a++)for(int b=0;b<W;b++){ if(a==b)continue; /* column relabel swap: swap columns a and b values */
        int o2[40]; memcpy(o2,ord,sizeof o2); for(int t=0;t<W;t++){ if(ord[t]==a)ord[t]=b; else if(ord[t]==b)ord[t]=a; }
        double v=score(); if(v>cur+1e-9){cur=v;imp=1;} else memcpy(ord,o2,sizeof o2);}
    }
    printf("polished W %d score %.4f order",W,cur); for(int i=0;i<W;i++)printf("%s%d",i?",":" ",ord[i]); printf("\n"); return 0;}
  double T0=getenv("T0")?atof(getenv("T0")):0.5, TD=pow(0.004/T0,1.0/atoi(argv[5])); int w0=atoi(argv[2]),w1=atoi(argv[3]),R=atoi(argv[4]),IT=atoi(argv[5]); rs+=atoi(argv[6])*7919;
  for(W=w0;W<=w1;W++){ double gb=-99; int gbo[40];
    for(int rr=0;rr<R;rr++){
      for(int i=0;i<W;i++)ord[i]=i; for(int i=W-1;i>0;i--){int j=r()%(i+1);int t=ord[i];ord[i]=ord[j];ord[j]=t;}
      double cur=score(),T=T0,bl=cur; int bo[40]; memcpy(bo,ord,sizeof ord);
      for(int it=0;it<IT;it++){int o2[40];memcpy(o2,ord,sizeof ord);
        int Rr=N%W; int mv=r()%10,i=r()%W,j=r()%W; if(i==j)continue;
        if(mv<7){ int cls=ord[i]<Rr; int tries=0; while(((ord[j]<Rr)!=cls||j==i)&&tries<200){j=r()%W;tries++;} if(tries>=200)continue; mv=0; }
        else mv=(mv-7);
        if(mv==0){int t=ord[i];ord[i]=ord[j];ord[j]=t;}
        else if(mv==1){int t=ord[i]; if(i<j)memmove(ord+i,ord+i+1,(j-i)*sizeof(int)); else memmove(ord+j+1,ord+j,(i-j)*sizeof(int)); ord[j]=t;}
        else {if(i>j){int t=i;i=j;j=t;} while(i<j){int t=ord[i];ord[i]=ord[j];ord[j]=t;i++;j--;}}
        double v=score();
        if(v>=cur||exp((v-cur)/T)*1e6>(r()%1000000)) cur=v; else memcpy(ord,o2,sizeof ord);
        T*=TD; if(T<0.004)T=0.004;
        if(cur>bl){bl=cur;memcpy(bo,ord,sizeof ord);}
      }
      if(bl>gb){gb=bl;memcpy(gbo,bo,sizeof bo);}
    }
    printf("W %d best %.4f order",W,gb); for(int i=0;i<W;i++)printf(" %d",gbo[i]); printf("\n"); fflush(stdout);
  }
}
