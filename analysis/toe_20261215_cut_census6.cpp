// Exact cut enumeration using spanning-tree cut coordinates, <=6.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
struct B{uint64_t x[3]={0,0,0};};
B operator^(B a,B b){for(int k=0;k<3;k++)a.x[k]^=b.x[k];return a;}
int pop(B a){return __builtin_popcountll(a.x[0])+__builtin_popcountll(a.x[1])+__builtin_popcountll(a.x[2]);}
struct R{B v,e;};
vector<R> rows;uint64_t checked[7]={};
void rec(int i,int n,B v,B e,int k){
 if(n==0){checked[k]++;int d=pop(e);if(d<=6){if(d<3)abort();cout<<d;for(auto x:v.x)cout<<" "<<x;for(auto x:e.x)cout<<" "<<x;cout<<"\n";}return;}
 for(int t=i;t<=(int)rows.size()-n;t++)rec(t+1,n-1,v^rows[t].v,e^rows[t].e,k);
}
int main(){int n;cin>>n;for(int j=0;j<n;j++){R r;for(auto &x:r.v.x)cin>>x;for(auto &x:r.e.x)cin>>x;rows.push_back(r);}for(int k=1;k<=6;k++)rec(0,k,{},{},k);for(int k=1;k<=6;k++)cerr<<checked[k]<<" ";cerr<<"\n";}
