#include <algorithm>
#include <iostream>
#include <vector>
#include <array>
using namespace std;
constexpr int p=1009;
int invs[p];
template<int n> int det(int a[6][6]){
 int s=1;
 for(int k=0;k<n;k++){
  if(!a[k][k]){
   int j=k+1;while(j<n&&!a[j][k])j++;
   if(j==n)return 0;
   swap(a[j],a[k]);s=-s;
  }
  s=s*a[k][k]%p;
  int z=invs[a[k][k]];
  for(int i=k+1;i<n;i++){
   int b=z*a[i][k]%p;
   for(int j=k+1;j<n;j++)a[i][j]=(a[i][j]+p*p-b*a[k][j])%p;
  }
 }
 return s;
}
int main(){
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)invs[i]=j;
 int n,d,k;cin>>n>>d>>k;
 vector<array<int,28>> idx(n);
 vector<int> id(n);
 for(int i=0;i<n;i++){cin>>id[i];for(int &x:idx[i])cin>>x;}
 int X[40][40];
 for(int t=0;t<k;t++){
  for(auto &r:X)for(int &v:r)cin>>v;
  vector<long long> sums(d*120);
  for(int i=0;i<n;i++){
   int a[6][6];
   for(int u=0;u<6;u++)for(int v=0;v<6;v++)a[u][v]=X[idx[i][u]][idx[i][v+6]];
   int z=det<6>(a),r=id[i]*120;
   for(int u=12;u<28;u++)for(int v=12;v<u;v++)
       sums[r++]+=z*X[idx[i][u]][idx[i][v]];
  }
  for(auto a:sums)cout<<a%p<<" ";
  cout<<endl;
 }
}
