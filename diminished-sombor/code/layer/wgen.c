#include <stdio.h>
#include <math.h>
double g(double a,double b){ double k=fabs(b-a)/(a+b); double t=k*k; return (t/(1+sqrt(1+t)))/sqrt(2);} // cancellation-free
int main(){ long bad1=0,bad2=0,bad3=0,cnt=0; double m1=1e9,m2=1e9;
 for(int n=5;n<=400;n++) for(int q=1;2*q+1<=n;q++){ double c=g(n-1-q,n-q);
  for(int a=0;a<=n-3;a++) for(int b=a+1;b<=n-2;b++){ double W=g(n-1-b,n-1-a)/c; int S=a+b,x=S-2*q+1,M=2*n-2-S,D=b-a; cnt++;
   if(a>=q-1 && x>=1){ double r=W/((double)D*D)-1; if(r<m1)m1=r; if(r<=0) bad1++; }
   if(a<=q-2 && x>=1 && n>=16*q*q && 8*b<7*n){ double r=W/((double)D*D)-1; if(r<m2)m2=r; if(r<0) bad2++; }
   if(x<=0){ double lb=(double)D*D*(1-2.0*(-x)/M-(double)D*D/(4.0*M*M)); if(W<lb-1e-9) bad3++; }
  }}
 printf("pairs %ld  W1 bad %ld (min rel margin %.3g)  W2 bad %ld (min %.3g)  W3 bad %ld\n",cnt,bad1,m1,bad2,m2,bad3);}
