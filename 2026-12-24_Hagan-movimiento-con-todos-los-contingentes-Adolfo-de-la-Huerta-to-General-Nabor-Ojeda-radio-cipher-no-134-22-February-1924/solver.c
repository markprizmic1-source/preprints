#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static float Q[456976];static unsigned long long x=88172645463325252ULL;static unsigned r(){x^=x<<13;x^=x>>7;x^=x<<17;return x>>11;}
int main(){FILE*f=fopen("q.bin","r");for(int i=0;i<456976;i++)fscanf(f,"%f",Q+i);f=fopen("ct.txt","r");int n;for(int c=0;c<11;c++){int t[100];if(fscanf(f,"%d",&n)!=1)break;for(int i=0;i<100;i++)fscanf(f,"%d",t+i);
char res[100][101];double rs[100];int R=100;for(int q=0;q<R;q++){int k[26];for(int i=0;i<26;i++)k[i]=i;for(int i=25;i;i--){int j=r()%(i+1),z=k[i];k[i]=k[j];k[j]=z;}double cur=-1e9;double T=1.5,B=-1e9;
for(int it=0;it<60000;it++){int i=r()%n,j=r()%26;int z=k[i];k[i]=k[j];k[j]=z;double s=0;for(int p=0;p<97;p++)s+=Q[((k[t[p]]*26+k[t[p+1]])*26+k[t[p+2]])*26+k[t[p+3]]];
if(s>=cur||(r()%1000000)/1e6<exp((s-cur)/T))cur=s;else{z=k[i];k[i]=k[j];k[j]=z;}T=T*0.99992;if(T<.03)T=.03;if(cur>B){B=cur;for(int p=0;p<100;p++)res[q][p]=97+k[t[p]];res[q][100]=0;}}rs[q]=B;}
int b=0;for(int q=1;q<R;q++)if(rs[q]>rs[b])b=q;int same=0;for(int q=0;q<R;q++)if(rs[q]>rs[b]-.01)same++;printf("%s %.1f x%d/%d %s\n",c==0?"REAL":c<6?"shuffled":"control",rs[b],same,R,res[b]);fflush(stdout);}}
