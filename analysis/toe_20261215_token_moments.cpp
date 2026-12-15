// Exact three-particle hard-core hopping moment certification.
// stdin: number of vertices, number of edges, then sorted undirected endpoints.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
long long C(int n,int k){long long x=1;for(int j=1;j<=k;++j)x=x*(n-j+1)/j;return x;}
int idx(vector<int> v){sort(v.begin(),v.end());int i=0;for(int j=0;j<(int)v.size();j++)i+=C(v[j],j+1);return i;}
struct Edge{int v,s;};
void run(int n, int k, const vector<vector<int>>&g){
 int dim=C(n,k);vector<vector<Edge>> adj(dim);
 for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=(k==3?b+1:0); c<(k==3?n:1);c++){
  vector<int> v={a,b};if(k==3)v.push_back(c);int i=idx(v);
  for(int j=0;j<k;j++)for(int w:g[v[j]]){
   if(find(v.begin(),v.end(),w)!=v.end())continue;
   int sign=1;for(int z:v)if(min(v[j],w)<z&&z<max(v[j],w))sign=-sign;
   auto u=v;u[j]=w;adj[i].push_back({idx(u),sign});
  }
 }
 long long edges=0;for(auto& r:adj)edges+=r.size();edges/=2;
 vector<char> seen(2*dim);queue<int> Q;seen[0]=1;Q.push(0);
 while(!Q.empty()){int u=Q.front();Q.pop();for(auto e:adj[u/2]){
   int v=2*e.v+((u%2)^(e.s==-1));if(!seen[v]){seen[v]=1;Q.push(v);}
 }}
 int cover=count(seen.begin(),seen.end(),1);assert(cover==2*dim);
 vector<int> B(dim),F(dim),touch;long long mB[3]={0},mF[3]={0};
 for(int u=0;u<dim;u++){
   for(auto a:adj[u]){
     mB[0]++;mF[0]++;
     for(auto b:adj[a.v]){if(B[b.v]==0)touch.push_back(b.v);B[b.v]++;F[b.v]+=a.s*b.s;}
   }
   for(int v:touch){mB[1]+=B[v]*B[v];mF[1]+=F[v]*F[v];B[v]=F[v]=0;}touch.clear();
   for(auto a:adj[u])for(auto b:adj[a.v])for(auto c:adj[b.v]){
     if(B[c.v]==0)touch.push_back(c.v);B[c.v]++;F[c.v]+=a.s*b.s*c.s;
   }
   for(int v:touch){mB[2]+=B[v]*B[v];mF[2]+=F[v]*F[v];B[v]=F[v]=0;}touch.clear();
 }
 assert(mB[0]==mF[0]&&mB[1]==mF[1]);assert(mB[2]-mF[2]==24*302*C(n-4,k-2));
 cout<<"{\"particles\":"<<k<<",\"configurations\":"<<dim<<",\"hopping_edges\":"<<edges<<",\"ordered_parity_cover_reachable\":"<<cover<<",\"moments_boson\":["<<mB[0]<<","<<mB[1]<<","<<mB[2]<<"],\"moments_fermion\":["<<mF[0]<<","<<mF[1]<<","<<mF[2]<<"],\"sixth_difference\":"<<mB[2]-mF[2]<<"}";
}
int main(){int n,m;cin>>n>>m;vector<vector<int>>g(n);for(int i=0,a,b;i<m;i++){cin>>a>>b;g[a].push_back(b);g[b].push_back(a);}cout<<"[";run(n,2,g);cout<<",";run(n,3,g);cout<<"]\n";}
