#include <bits/stdc++.h>
using namespace std;
static float Q[27*27*27*27];
int main(int c,char**v){ // lexfreq, spans..., seed count
 // build 4gram with word boundary (26) from dict weighted by zipf
 fill(Q,Q+27*27*27*27,0.f); ifstream f(v[1]);string w;double z;double tot=0; auto id=[](int a,int b,int c,int d){return((a*27+b)*27+c)*27+d;};
 while(f>>w>>z){double p=pow(10,z-3);string s="{"+w+"{";for(size_t i=0;i+3<s.size();i++){Q[id(s[i]-'a',s[i+1]-'a',s[i+2]-'a',s[i+3]-'a')]+=p;tot+=p;}}
 for(auto&x:Q)x=log((x+tot*2e-7)/tot);
 vector<vector<int>>W; for(int i=4;i<c;i++){vector<int>a;string s;stringstream q(v[i]);while(getline(q,s,'-'))a.push_back(stoi(s)%100);W.push_back(a);}
 int mode=atoi(v[2]),iters=atoi(v[3]);
 set<int>T;for(auto&a:W)for(int x:a)T.insert(x/10);vector<int>t(T.begin(),T.end());int n=t.size();
 auto solve=[&](vector<vector<int>>&W,unsigned seed,string&best){ mt19937 g(seed);double B=-1e18; 
  for(int rs=0;rs<iters;rs++){ int row[10];for(int x:t)row[x]=g()%3; array<int,30>L;iota(L.begin(),L.end(),0);shuffle(L.begin(),L.end(),g); // >=26 blank
   auto sc=[&](){double s=0;for(auto&a:W){int p[24];int m=0;p[m++]=26;bool any=false;for(int x:a){int l=L[row[x/10]*10+x%10];p[m++]=l>25?-1:l;}p[m++]=26;for(int i=0;i+3<m;i++)s+=(p[i]<0||p[i+1]<0||p[i+2]<0||p[i+3]<0)?-17:Q[id(p[i],p[i+1],p[i+2],p[i+3])];}return s;};
   double cur=sc(); int N=60000; for(int k=0;k<N;k++){double Tm=6.0*(1-k/(double)N)+0.15; int a=g()%30,b=g()%30,rt=-1,ro=0; if(g()%12==0){rt=t[g()%n];ro=row[rt];row[rt]=g()%3;}else swap(L[a],L[b]); double s=sc(); if(s>=cur||exp((s-cur)/Tm)>(g()%1000000)/1e6)cur=s;else{if(rt>=0)row[rt]=ro;else swap(L[a],L[b]);} if(cur>B){B=cur;best.clear();for(auto&aa:W){for(int x:aa){int l=L[row[x/10]*10+x%10];best+=l>25?'?':char('a'+l);}best+=' ';}for(int x:t)best+=to_string(x)+":"+to_string(row[x])+" ";}}
  } return B;};
 #pragma omp parallel for schedule(dynamic)
 for(int s=0;s<mode;s++){auto X=W;if(s>=10){mt19937 g(s*77);vector<int>a;for(auto&x:W)for(int y:x)a.push_back(y);shuffle(a.begin(),a.end(),g);int i=0;for(auto&x:X)for(int&y:x)y=a[i++];}string b;double r=solve(X,s+1,b);
 #pragma omp critical
 printf("%s %.1f %s\n",s<10?"REAL":"ctrl",r,b.c_str());}
}
