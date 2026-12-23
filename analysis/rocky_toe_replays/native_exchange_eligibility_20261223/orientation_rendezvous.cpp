// Enumerate all 2^7 local orientation assignments; exact reverse propagation.
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
int main(){
 const int N=279936;array<int,7>P={1,6,36,216,1296,7776,46656};
 array<int,6> L={1,3,2,6,4,5};int next[7][6],inv[7][7];
 for(int i=0;i<7;i++)for(int a=0;a<6;a++){next[i][a]=(i+L[a])%7;inv[i][next[i][a]]=a;}
 vector<array<unsigned char,7>> x(N);
 for(int k=0;k<N;k++)for(int i=0;i<7;i++)x[k][i]=(k/P[i])%6;
 vector<int> roots;
 for(int k=0;k<N;k++){bool ok=false;for(int i=0;i<7;i++){int j=next[i][x[k][i]];if(j>i&&next[j][x[k][j]]==i)ok=true;}if(!ok)roots.push_back(k);}
 assert(roots.size()==138690);
 cout<<"[\n";
 for(int mask=0;mask<128;mask++){
  int step[7];for(int i=0;i<7;i++)step[i]=((mask>>i)&1)?-1:1;
  vector<int> dist(N,-1),term(N,-1),q=roots;
  for(int i:roots){dist[i]=0;term[i]=i;}
  int maxd=0;
  for(size_t p=0;p<q.size();p++){
   int k=q[p];
   for(int i=0;i<7;i++){
    int a=(x[k][i]-step[i]+6)%6,j=next[i][a];
    if(j<=i)continue;
    int b=(x[k][j]-step[j]+6)%6;
    if(next[j][b]!=i)continue;
    int old=k+(a-x[k][i])*P[i]+(b-x[k][j])*P[j];
    if(dist[old]<0){dist[old]=dist[k]+1;term[old]=term[k];q.push_back(old);maxd=max(maxd,dist[old]);}
    else assert(dist[old]==dist[k]+1&&term[old]==term[k]);
   }
  }
  cout<<(mask?",\n":"")<<"{\"mask\":"<<mask<<",\"live\":"<<N-q.size()<<",\"max_deadlock_steps\":"<<maxd<<"}";
 }
 cout<<"\n]\n";
}
