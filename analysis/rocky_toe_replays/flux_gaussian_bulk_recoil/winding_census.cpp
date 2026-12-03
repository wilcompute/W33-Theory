#define main spin1_main_sample
#include "spin1_qlm.cpp"
#undef main
#include <functional>
int main(int argc,char**argv){
 int W=argc>1?atoi(argv[1]):0;assert(W>=0&&W<=2);
 Ice g(2,1); vector<array<int,4>> pairs;
 for(int u=0;u<8;++u)for(int d=0;d<3;++d){int v=g.dest[u][d];if(u<v)pairs.push_back({u,v,d,3*u+d});}
 assert(pairs.size()==12);
 int64_t pow32[10];for(int i=0;i<10;++i)pow32[i]=1ll<<(5*i);
 vector<vector<int64_t>> signed_keys(12,vector<int64_t>(9));
 for(int k=0;k<12;++k){
   auto [u,v,d,l]=pairs[k];
   for(int a=-1;a<=1;++a)for(int b=-1;b<=1;++b){
     int64_t z=(a+b)*pow32[7+d];if(u<7)z+=(a-b)*pow32[u];if(v<7)z+=(b-a)*pow32[v];
     signed_keys[k][3*(a+1)+b+1]=z;
   }
 }
 unordered_map<int64_t,vector<int>> left;
 uint64_t total=0,frozen=0,minFrozen=100;int p9=1;
 auto apply=[&](int k,int code){auto [u,v,d,l]=pairs[k];g.e[l]=code/3-1;g.e[3*v+d]=code%3-1;};
 function<void(int,int64_t,int,int)> go=[&](int k,int64_t key,int code,int scale){
   if(k==6){left[key].push_back(code);return;}
   for(int i=0;i<9;++i)go(k+1,key+signed_keys[k][i],code+i*scale,9*scale);
 };
 go(0,0,0,1);
 function<void(int,int64_t,int,int)> join=[&](int k,int64_t key,int code,int scale){
   if(k==12){
      auto it=left.find(2*W*pow32[7]-key);if(it==left.end())return;
      for(int c:it->second){
         int a=code;
         for(int j=0;j<6;++j){apply(j,c%9);c/=9;apply(j+6,a%9);a/=9;}
         array<int,3> wind{};
         for(int u=0;u<8;++u){
           int div=0;for(int d=0;d<6;++d)div+=(d<3?1:-1)*g.e[g.edge[u][d]];
           assert(div==0);for(int d=0;d<3;++d)wind[d]+=g.e[3*u+d];
         }
         assert(wind[0]==2*W&&wind[1]==0&&wind[2]==0);
         ++total;
         bool f=true;for(int i=0;i<(int)g.pos.size();++i)if(g.can(i)){f=false;break;}
         frozen+=f;if(f){int a=0;for(int x:g.e)a+=x*x;minFrozen=min(minFrozen,uint64_t(a));}
      }
      return;
   }
   for(int i=0;i<9;++i)join(k+1,key+signed_keys[k][i],code+i*scale,9*scale);
 };
 join(6,0,0,p9);
 cout<<"W "<<W<<" total integer Gauss configurations "<<total<<"; exactly frozen "<<frozen<<"; total nonfrozen "<<total-frozen<<" min frozen E2 "<<minFrozen<<"\n";
 
}
