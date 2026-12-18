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
 vector<array<int,6>> idx(n);
 vector<int> id(n);
 for(int i=0;i<n;i++){cin>>id[i];for(int &x:idx[i])cin>>x;}
 int X[40][40],adj[40][40];for(auto &row:adj)for(auto &u:row)cin>>u;
 for(int t=0;t<k;t++){
  for(auto &r:X)for(int &v:r)cin>>v;
  vector<long long> sums(d*54);
  for(int i=0;i<n;i++){
   int a[6][6];
   for(int u=0;u<6;u++)for(int v=0;v<6;v++)a[u][v]=X[idx[i][u]][idx[i][v]];
   int b[6]={};
   for(int u=0;u<6;u++)for(int v=0;v<6;v++)if(u!=v&&adj[idx[i][u]][idx[i][v]])b[u]++;
   int weights[8]={X[0][0]};
   for(int u=0;u<6;u++)for(int v=0;v<u;v++){
    int x=b[u],y=b[v],z=a[u][v];
    weights[1]+=z;weights[2]+=(x+y)*z;weights[3]+=x*y*z;
    weights[4]+=(x*x+y*y)*z;weights[5]+=x*y*(x+y)*z;
    weights[6]+=x*x*y*y*z;weights[7]+=(x==y)*z;
   }
   int other[18]={};
   for(int u=0;u<6;u++)for(int v=0;v<u;v++){
      int z=a[u][v],x=b[u],y=b[v],l=0;
      for(int m=0;m<6;m++)if(m!=u&&m!=v&&adj[idx[i][m]][idx[i][u]]&&adj[idx[i][m]][idx[i][v]])l++;
      other[0]+=l*z;other[1]+=l*l*z;
      other[2]+=l*(x+y)*z;other[3]+=l*x*y*z;
      int w=z*z%p;
      other[4]+=w;other[5]+=w*(x+y);other[6]+=w*x*y;other[7]+=l*w;
      for(int m=0;m<6;m++)if(m!=u&&m!=v){
         int q=a[u][m]*a[v][m]%p;
         other[8]+=q;other[9]+=q*b[m];other[10]+=q*l;
         other[11]+=q*(x+y);other[12]+=q*x*y;
         other[13]+=q*adj[idx[i][u]][idx[i][v]];
         other[14]+=q*l*b[m];other[15]+=q*x*y*b[m];
         other[16]+=q*b[m]*b[m];other[17]+=q*(x*x+y*y);
      }
   }
   int detval=det<6>(a);
   int j=id[i]*54;
   for(int r=0;r<8;r++)for(int u=0;u<=r;u++)sums[j++]+=(long long)(weights[r]%p)*(weights[u]%p)*detval;
   for(int r=0;r<18;r++)sums[j++]+=(long long)other[r]*(r<4?X[0][0]:1)*detval;
  }
  for(auto a:sums)cout<<a%p<<" ";
  cout<<endl;
 }
}
