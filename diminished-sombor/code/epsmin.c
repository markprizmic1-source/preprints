#include <stdio.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>
int main(int argc,char**argv){char line[256];double best=1e9;long cnt=0,eqc=0;char bestg[256]="";
 double tol=1e-12;
 while(fgets(line,256,stdin)){int n=line[0]-63;int deg[64]={0};int eu[2000],ev[2000],ne=0;int k=0,b=0;char*p=line+1;int bits=0,val=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(bits==0){val=*p++-63;bits=6;}bits--;if((val>>bits)&1){eu[ne]=i;ev[ne]=j;ne++;deg[i]++;deg[j]++;}}
  double e=0;for(int t=0;t<ne;t++){double a=deg[eu[t]],c=deg[ev[t]];e+=sqrt(a*a+c*c)/(a+c)-M_SQRT1_2;}
  cnt++; if(e<best-tol){best=e;eqc=1;strcpy(bestg,line);} else if(fabs(e-best)<tol)eqc++;}
 printf("count=%ld best=%.12f numbest=%ld ex=%s",cnt,best,eqc,bestg);}
