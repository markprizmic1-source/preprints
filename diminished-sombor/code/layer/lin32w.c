#include <stdio.h>
#include <math.h>
double g(double a,double b){ double k=fabs(b-a)/(a+b); double t=k*k; return (t/(1+sqrt(1+t)))/sqrt(2);}
int main(){ long bad=0,cnt=0;
 for(int q=2;q<=40;q++) for(int n=(32*q<64?64:32*q);n<=32*q+500 && n<=3000;n+=5){ double c=g(n-1-q,n-q);
  for(int a=0;a<=q-2;a++){ int B=2*(q-1-a)+1; for(int b=a+1;b<3.0*n/4-1;b++){ double W=g(n-1-b,n-1-a)/c; int D=b-a,x=a+b-2*q+1,M=2*n-2-a-b; double loss=D*(double)D-W; cnt++;
    if(x>=1){ if(loss>8.34*pow(B,4)/((double)n*n)+1e-9){bad++;} if(x>=1.18*B*B/n && loss>1e-9){bad++;} }
    else { double lb=D*(double)D*(2.0*(-x)/M+(double)D*D/(4.0*M*M)); if(loss>lb+1e-9) bad++; } } } }
 printf("pairs %ld bad %ld\n",cnt,bad); }
