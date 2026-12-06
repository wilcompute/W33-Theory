// Exact modular non-cancellation and float coefficient, L=4 or 6.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <unordered_set>
#include <vector>
using U=uint64_t;
const int P=10007;
struct Key {U lo,hi; bool operator==(const Key& o)const{return lo==o.lo&&hi==o.hi;} };
struct Hash {size_t operator()(const Key& a)const{return a.lo^(a.hi*0x9e3779b97f4a7c15ULL);} };
int L,N,D;
int ekey[36][36];
std::vector<std::pair<int,int>> E;
std::vector<int> at[36], picked;
std::vector<std::vector<int>> actions;
std::unordered_set<Key,Hash> seen;
std::map<std::pair<int,int>,std::pair<long double,int>> sums;
int all=0,orbits=0;
std::array<int,73> inv;
Key key(const std::vector<int>& a){
  Key k{0,0}; for(int e:a) if(e<64) k.lo|=U(1)<<e; else k.hi|=U(1)<<(e-64);
  return k;
}
int idx(int x,int y){return (x+L)%L+L*((y+L)%L);}
std::pair<int,int> winding(const std::vector<int>& a){
  int dx=0,dy=0;
  for(int e:a) {
    auto [v,w]=E[e]; // v->w is always a +1 step along edge axis.
    int sign=((v%L+v/L)%2==0)?1:-1;
    if(e%2==0)dx+=sign;else dy+=sign;
  }
  assert(dx%L==0&&dy%L==0);
  return {dx/L,dy/L};
}
void count_matching(){
  ++all;
  if(seen.count(key(picked)))return;
  ++orbits;
  std::map<std::pair<int,int>,int> hist;
  for(auto& A:actions){
    std::vector<int> v;
    for(int e:picked)v.push_back(A[e]);
    if(seen.insert(key(v)).second) ++hist[winding(v)];
  }
  int ids[36];
  for(int j=0;j<D;++j){auto [a,b]=E[picked[j]];ids[a]=ids[b]=j;}
  unsigned adj[18][4]={};
  int multiplicity[18][18]={};
  for(auto [a,b]:E)if(ids[a]!=ids[b]){
    ++multiplicity[ids[a]][ids[b]];
    ++multiplicity[ids[b]][ids[a]];
  }
  for(int j=0;j<D;++j)for(int k=0;k<D;++k)
    for(int m=0;m<multiplicity[j][k];++m)adj[j][m]|=1u<<k;
  const unsigned nn=1u<<D;
  std::vector<double> f(nn);
  std::vector<int> g(nn);
  std::vector<int8_t> cut(nn);
  f[0]=1.;g[0]=1;
  for(unsigned m=1;m<nn;++m){
    unsigned r=m&(m-1);
    int j=__builtin_ctz(m);
    int d=cut[r]+6-2*(__builtin_popcount(adj[j][0]&r)+__builtin_popcount(adj[j][1]&r)
                        +__builtin_popcount(adj[j][2]&r)+__builtin_popcount(adj[j][3]&r));
    assert(m==nn-1?d==0:d>0);
    cut[m]=d;
    double x=0;int y=0;
    for(unsigned z=m;z;z&=z-1){unsigned prev=m^(z&-z);x+=f[prev];y+=g[prev];}
    d=d?d:1;
    f[m]=x/d;g[m]=int(int64_t(y)*inv[d]%P);
  }
  for(auto [w,n]:hist){ auto& a=sums[w];a.first+=n*(long double)f[nn-1];a.second=(a.second+n*g[nn-1])%P;}
}
void enumerate(U mask){
  if(!mask){count_matching();return;}
  int a=__builtin_ctzll(mask);mask^=U(1)<<a;
  for(int b:at[a])if(mask&(U(1)<<b)){
    picked.push_back(ekey[a][b]);enumerate(mask^(U(1)<<b));picked.pop_back();
  }
}
int main(int argc,char**argv){
  L=argc>1?atoi(argv[1]):6;
  assert(L==4||L==6); N=L*L;D=N/2;
  for(int d=2;d*d<=P;++d)assert(P%d);
  for(int d=1;d<=72;++d){for(int a=1;a<P;++a)if((d*a)%P==1){inv[d]=a;break;}assert(inv[d]);}
  for(int a=0;a<N;++a)for(int j=0;j<2;++j){
    int b=idx(a%L+(j==0),a/L+(j==1));
    ekey[a][b]=ekey[b][a]=E.size(); E.push_back({a,b});at[a].push_back(b);at[b].push_back(a);
  }
  for(int tx=0;tx<L;++tx)for(int ty=0;ty<L;++ty)
    for(int sw=0;sw<2;++sw)for(int sx:{-1,1})for(int sy:{-1,1}){
      auto p=[&](int a){int x=a%L,y=a/L;if(sw)std::swap(x,y);return idx(sx*x+tx,sy*y+ty);};
      std::vector<int> A;
      for(auto[a,b]:E)A.push_back(ekey[p(a)][p(b)]);
      actions.push_back(A);
    }
  enumerate((U(1)<<N)-1);
  assert(int(seen.size())==all);
  int m=0; long double unt=0,tw=0;
  std::cout<<std::setprecision(17)<<"matchings "<<all<<" orbits "<<orbits<<'\n';
  for(auto [key,val]:sums){
    auto [x,y]=key;auto [v,k]=val;int s=(x+y)%2?-1:1;
    unt+=v;tw+=s*v;m=(m+s*k+P)%P;
    std::cout<<x<<" "<<y<<" "<<v<<" mod "<<k<<'\n';
  }
  std::cout<<"untwisted "<<unt<<" double-half "<<tw<<" ratio "<<tw/unt<<" residue "<<m<<'\n';
  if(L==4){assert(all==272);assert(std::abs(tw-898909891.L/7501410000.L)<1e-13);}
  if(L==6) assert(m!=0);
}
