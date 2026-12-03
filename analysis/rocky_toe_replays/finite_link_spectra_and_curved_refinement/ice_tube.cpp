#include <array>
#include <cassert>
#include <cstdlib>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
int main(int argc,char**argv){
 int L=argc>1?atoi(argv[1]):3,V=4*L;
 assert(2<=L&&L<=5);
 auto I=[&](int x,int y,int z){return (z*2+y)*2+x;};
 vector<array<uint64_t,3>> p;
 uint64_t seed=0;
 for(int z=0;z<L;++z)for(int y=0;y<2;++y)for(int x=0;x<2;++x){
   int u=I(x,y,z);
   if(y%2)seed|=1ull<<(3*u);
   if(x%2)seed|=(6ull<<(3*u));
   int n[3]={I(1-x,y,z),I(x,1-y,z),I(x,y,(z+1)%L)};
   for(int i=0;i<3;++i)for(int j=i+1;j<3;++j){
     uint64_t plus=(1ull<<(3*u+i))|(1ull<<(3*n[i]+j));
     uint64_t minus=(1ull<<(3*u+j))|(1ull<<(3*n[j]+i));
     p.push_back({plus,minus,plus|minus});
   }
 }
 vector<uint64_t>s={seed}; unordered_map<uint64_t,int> ix={{seed,0}};
 for(size_t i=0;i<s.size();++i){
   uint64_t u=s[i];
   for(auto [a,b,d]:p){
     auto w=u&d;
     if(w!=a&&w!=b)continue;
     uint64_t v=u^d;
     if(ix.emplace(v,s.size()).second)s.push_back(v);
   }
 }
 cerr<<"tube "<<L<<" active component "<<s.size()<<" vertices "<<V<<endl;
 bool binary=(argc>2);
 if(binary){uint32_t total=s.size();cout.write(reinterpret_cast<char*>(&total),4);}
 for(auto u:s){
   if(binary){
     array<int32_t,20> row{};row.fill(-1);
     assert(L<=4);
     for(int z=0;z<L;++z){int t=0;for(int x=0;x<2;++x)for(int y=0;y<2;++y)t+=(u>>(3*I(x,y,z)+1))&1?1:-1;row[z]=t;}
     array<int32_t,48> nbr{};nbr.fill(-1);int k=0;
     for(auto [a,b,d]:p){auto w=u&d;if(w==a||w==b)nbr[k++]=ix.at(u^d);}
     cout.write(reinterpret_cast<char*>(row.data()),4*L);cout.write(reinterpret_cast<char*>(nbr.data()),4*3*V);
     continue;
   }
   for(int z=0;z<L;++z){
     int t=0;for(int x=0;x<2;++x)for(int y=0;y<2;++y)t+=(u>>(3*I(x,y,z)+1))&1?1:-1;
     cout<<t<<" ";
   }
   for(auto [a,b,d]:p){auto w=u&d;if(w==a||w==b)cout<<ix.at(u^d)<<" ";}
   cout<<"\n";
 }
}
