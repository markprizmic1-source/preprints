#include <stdio.h>
#include <string.h>
static int n,m,eu[64],ev[64];
int main(void){char line[256];while(fgets(line,sizeof line,stdin)){line[strcspn(line,"\r\n")]=0;if(!line[0])continue;
const unsigned char*p=(const unsigned char*)line;n=*p++-63;m=0;int k=6,x=0;
for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==6){x=*p++-63;k=0;}if(x&(1<<(5-k))){eu[m]=i;ev[m]=j;m++;}k++;}
int best=1<<30;for(long long mask=0;mask<(1LL<<(m-1));mask++){int din[32]={0},dout[32]={0};
for(int e=0;e<m;e++){int d=e?(mask>>(e-1))&1:0;if(d){dout[ev[e]]++;din[eu[e]]++;}else{dout[eu[e]]++;din[ev[e]]++;}}
int c=0;for(int i=0;i<n;i++)c+=din[i]*dout[i];if(c<best)best=c;}
printf("%s brute_minc=%d\n",line,best);}return 0;}
