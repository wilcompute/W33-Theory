// Exact X distance of the 15-vertex binary-power three-torus over F3.
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <cassert>
#include <vector>
using A=std::array<int,3>;
constexpr int N=15,mask=(1<<N)-1;
int rot(int x,int k){return ((x>>k)|(x<<(N-k)))&mask;}
int pow3(int k){int b=1;while(k--)b*=3;return b;}
int main(){
 std::vector<A> classes;
 for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)
   if(a==1 || (!a && (b==1||(!b&&c==1))))classes.push_back({a,b,c});
 assert(classes.size()==13);
 int D[13][7][2];
 for(int h=0;h<13;h++)for(int k=1;k<=7;k++)for(int r=0;r<2;r++){
   auto [a,b,c]=classes[h];
   D[h][k-1][r]=(6-a*((k>>1)&1)-b*((k>>2)&1)-c*r)%3;
 }
 int best[13],at[13]={},count[13]={};std::fill(best,best+13,106);
 // Fix vertex potential zero at 0. Increment the remaining digits in base three.
 A m={mask,0,0};std::array<int,N> x{};
 int n=pow3(N-1);
 for(int t=0;t<n;t++){
   int ok[7][2][3];
   for(int k=1;k<=7;k++){
     int lo=(1<<(N-k))-1,hi=mask^lo;
     A rr={rot(m[0],k),rot(m[1],k),rot(m[2],k)};
     for(int d=0;d<3;d++){
       int w=(m[0]&rr[d])|(m[1]&rr[(d+1)%3])|(m[2]&rr[(d+2)%3]);
       ok[k-1][0][d]=__builtin_popcount(unsigned(w&lo));
       ok[k-1][1][d]=__builtin_popcount(unsigned(w&hi));
     }
   }
   for(int h=0;h<13;h++){
     int z=0;for(int k=0;k<7;k++)z+=ok[k][0][D[h][k][0]]+ok[k][1][D[h][k][1]];
     int wt=105-z;
     if(wt<best[h]){best[h]=wt;at[h]=t;count[h]=1;}
     else if(wt==best[h])count[h]++;
   }
   for(int i=1;i<N;i++){
     int b=1<<i,p=x[i];x[i]=(p+1)%3;m[p]^=b;m[x[i]]|=b;
     if(x[i])break;
   }
 }
 std::cout<<"potentials per class "<<n<<", projective classes "<<classes.size()<<"\n";
 int global=106;
 for(int h=0;h<13;h++){
   auto [a,b,c]=classes[h];int idx=at[h],old=idx;
   for(int i=1;i<N;i++){x[i]=idx%3;idx/=3;}
   int wt=0;
   for(int i=0;i<N;i++)for(int k=1;k<=7;k++){
     int j=(i+k)%N,r=(i+k)/N,v=(6+x[j]-x[i]+a*((k>>1)&1)+b*((k>>2)&1)+c*r)%3;
     wt+=v!=0;
   }
   assert(wt==best[h]);global=std::min(global,wt);
   std::cout<<a<<b<<c<<" min "<<wt<<" multiplicity "<<count[h]<<" witness code "<<old<<" potential ";
   for(int u:x)std::cout<<u;
   std::cout<<"\n";
 }
 std::cout<<"dX "<<global<<"\n";
}
