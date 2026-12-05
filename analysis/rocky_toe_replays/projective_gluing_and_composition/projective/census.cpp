// Rank-four Singer ratio/product test, q=2 and q=3.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <vector>
#include <array>
using namespace std;
int main(){
 for(int q:{2,3}) {
  const int N=(q*q+1)*(q+1), Q=q*N-N+1;
  array<int,4> coeff=q==2 ? array<int,4>{1,1,0,0}:array<int,4>{2,1,0,0};
  auto add=[&](int a,int b){int t=0,p=1; for(int k=0;k<4;k++,p*=q){t+=((a%q+b%q)%q)*p;a/=q;b/=q;}return t;};
  auto scale=[&](int a,int k){int t=0,p=1; for(int i=0;i<4;i++,p*=q){t+=(a%q*k%q)*p;a/=q;}return t;};
  auto times_x=[&](int a){
   int f=a/(q*q*q), t=(a*q)%(q*q*q*q), p=1;
   for(int k:coeff){t=add(t,((q-f*k%q)%q)*p);p*=q;}
   return t;
  };
  vector<int> g(Q-1),seen(Q);
  int h=1; for(auto &v:g){v=h;assert(++seen[h]==1);h=times_x(h);}assert(h==1);
  vector<int>D;
  for(int i=0;i<N;i++){int t=0,v=i;for(int j=0;j<4;j++,v=v*q%(Q-1))t=add(t,g[v]);if(!t)D.push_back(i);}
  const int k=D.size(); assert(k==q*q+q+1);
  vector<int> dif(N);
  for(int a:D)for(int b:D)if(a!=b)dif[(a-b+N)%N]++;
  for(int i=1;i<N;i++)assert(dif[i]==q+1);
  vector<int> c(k);c[0]=0;
  int r[13][13],s[13][13],line[13][13][13];
  for(int a=0;a<k;a++)for(int b=0;b<k;b++){
   int d=(D[a]-D[b]+N)%N;r[a][b]=min(d,N-d);s[a][b]=(D[a]+D[b])%N;
   for(int u=0;u<k;u++){
    bool dep=false;
    if(a!=b&&b!=u&&u!=a){
     for(int i=1;i<q;i++)for(int j=1;j<q;j++)
      if(g[D[u]]==add(scale(g[D[a]],i),scale(g[D[b]],j))) dep=true;
    }
    line[a][b][u]=dep;
   }
  }
  uint64_t good=0,visits=0;array<uint64_t,14> hist{}; vector<vector<int>> witness(k+1);
  function<void(int,int,uint64_t,uint64_t)> dfs=[&](int pos,int used,uint64_t ratios,uint64_t prods){
   ++visits;
   int a=c[pos-1];
   auto valid=[&](int b){return 2*r[a][b]!=N&&!(ratios>>r[a][b]&1)&&!(prods>>s[a][b]&1);};
   if(pos==k){
    if(c[1]>=a||!valid(0))return;
    int ell=0;
    for(int i=0;i<k;i++)ell+=line[c[i]][c[(i+1)%k]][c[(i+2)%k]];
    good++;hist[ell]++;if(witness[ell].empty())witness[ell]=c;return;
   }
   for(int b=1;b<k;b++)if(!(used>>b&1)&&valid(b)){
    c[pos]=b;dfs(pos+1,used|1<<b,ratios|1ull<<r[a][b],prods|1ull<<s[a][b]);
   }
  };
  dfs(1,1,0,0);
  cout<<"q="<<q<<" D:";for(auto a:D)cout<<" "<<a;
  cout<<"\nvisited "<<visits<<"; good dihedral cycles "<<good<<"\n";
  for(int i=0;i<=k;i++)if(hist[i])cout<<" good with "<<i<<" collinear triples: "<<hist[i]<<"\n";
  for(int ell=0;ell<=k;ell++)if(hist[ell]){
   vector<int> b(k); for(int i=0;i<k;i++)b[i]=i;
   bool collision=false;
   do{
    if(b[1]>=b.back())continue;
    int u=0;uint64_t R=0,S=0;bool bad=false;
    for(int i=0;i<k;i++){
     int a=b[i],e=b[(i+1)%k];int rr=r[a][e],ss=s[a][e];
     if(2*rr==N||(R>>rr&1)||(S>>ss&1))bad=true;
     R|=1ull<<rr;S|=1ull<<ss;
     u+=line[a][e][b[(i+2)%k]];
    }
    if(bad&&u==ell){collision=true;break;}
   }while(next_permutation(b.begin()+1,b.end()));
   if(!collision)continue;
   cout<<" same projective triple histogram "<<ell<<": good";for(int i:witness[ell])cout<<" "<<D[i];
   cout<<"; bad";for(int i:b)cout<<" "<<D[i];cout<<"\n";
   break;
  }
  if(q==2)assert(good==4); else assert(good==280076 && good%4==0);
 }
}
