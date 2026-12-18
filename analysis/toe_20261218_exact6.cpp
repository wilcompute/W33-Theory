#include <iostream>
#include <array>
#include <vector>
using namespace std;
long long det(long long a[6][6]){
 long long prev=1;int s=1;
 for(int k=0;k<5;k++){
  int j=k;while(j<6&&!a[j][k])j++;
  if(j==6)return 0;
  if(j!=k){swap(a[j],a[k]);s=-s;}
  for(int i=k+1;i<6;i++)for(int l=k+1;l<6;l++)
    a[i][l]=((__int128)a[i][l]*a[k][k]-(__int128)a[i][k]*a[k][l])/prev;
  prev=a[k][k];
 }
 return s*a[5][5];
}
int main(){
 int n,d,k;cin>>n>>d>>k;
 vector<array<int,6>> idx(n);vector<int> id(n);
 for(int i=0;i<n;i++){cin>>id[i];for(int &x:idx[i])cin>>x;}
 for(int t=0;t<k;t++){
  long long X[40][40];for(auto &r:X)for(auto &v:r)cin>>v;
  vector<long long> sums(d);
  for(int i=0;i<n;i++){
   long long a[6][6];
   for(int u=0;u<6;u++)for(int v=0;v<6;v++)a[u][v]=X[idx[i][u]][idx[i][v]];
   sums[id[i]]+=det(a);
  }
  for(auto a:sums)cout<<a<<" ";
  cout<<endl;
 }
}
