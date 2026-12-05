// Exact min weight of each nontrivial regional Pauli coset, modulo sign.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct V{
 array<uint64_t,3>a{},b{};
};
V add(V x,V y){
 for(int i=0;i<3;i++){
  auto a=x.a[i],b=x.b[i],c=y.a[i],d=y.b[i];
  x.a[i]=(a&~(c|d))|(c&~(a|b))|(b&d);
  x.b[i]=(b&~(c|d))|(d&~(a|b))|(a&c);
 }
 return x;
}
int wt(V v){
 int k=0;for(int i=0;i<3;i++)k+=__builtin_popcountll(v.a[i]|v.b[i]);return k;
}
V best;int bestW;uint64_t seen;
void scan(const vector<V>&x,int j,V v){
 if(j==int(x.size())){seen++;int w=wt(v);if(w<bestW)bestW=w,best=v;return;}
 scan(x,j+1,v);v=add(v,x[j]);scan(x,j+1,v);v=add(v,x[j]);scan(x,j+1,v);
}
int main(){
 array<int,171> ids;
 for(int&i:ids)cin>>i;
 for(char p:{'Z','X'}){
  vector<V> basis(15);
  for(auto&v:basis){
   string s;cin>>s;assert(s.size()==171);
   for(int j=0;j<171;j++){
    if(s[j]=='1')v.a[j/64]|=1ull<<(j%64);
    if(s[j]=='2')v.b[j/64]|=1ull<<(j%64);
   }
  }
  bestW=172;seen=0;scan(basis,1,basis[0]);assert(seen==4782969);
  cout<<p<<" min weight "<<bestW<<", words "<<seen<<";";
  for(int j=0;j<171;j++)if(((best.a[j/64]|best.b[j/64])>>(j%64))&1)
    cout<<" "<<ids[j]<<":"<<(((best.a[j/64]>>(j%64))&1)?1:2);
  cout<<"\n";
 }
}
