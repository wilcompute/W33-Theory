#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using W=uint64_t;
struct Mask{ W a[3]{}; void flip(int i){a[i/64]^=W(1)<<(i%64);}
bool has(int i) const {return a[i/64]>>(i%64)&1;} 
void add(Mask z){for(int i=0;i<3;i++) a[i]^=z.a[i];}};
std::array<Mask,130> basis;
bool push(Mask v){for(int j=129;j>=0;j--)if(v.has(j)){if(!basis[j].has(j)){basis[j]=v;return true;}v.add(basis[j]);}return false;}
bool outside(Mask v){for(int j=129;j>=0;j--)if(v.has(j)){if(!basis[j].has(j))return true;v.add(basis[j]);}return false;}
struct Entry {W s; uint32_t m;};
int main(int argc,char**argv){
 int n,r,g,ns;std::cin>>n>>r>>g>>ns; assert(n==130);
 std::vector<Mask> R(r),U(g); 
 for(auto& u:R)for(W& x:u.a)std::cin>>std::hex>>x;
 for(auto& u:U)for(W& x:u.a)std::cin>>std::hex>>x;
 std::cin>>std::dec;
 std::vector<int> S(ns);for(int &v:S)std::cin>>v;
 int cap=argc>1?atoi(argv[1]):4, t=argc>2?atoi(argv[2]):0; assert(cap>=1&&cap<=4&&t>=0&&t<=ns);
 bool used[130]{};
 W reduced[64]{},C[130]{};
 auto cut=[&](W w){for(int j=r-1;j>=0;j--)if((w>>j&1)&&reduced[j])w^=reduced[j];return w;};
 for(int i=0;i<n;i++)for(int j=0;j<r;j++)if(R[j].has(i))C[i]|=W(1)<<j;
 for(auto u:U)assert(push(u));
 for(int i=0;i<t;i++){
   int x=S[i];used[x]=true;Mask u;u.flip(x); assert(push(u));
   W w=cut(C[x]);assert(w);reduced[63-__builtin_clzll(w)]=w;
 }
 for(int i=0;i<n;i++)C[i]=cut(C[i]);
 std::vector<Entry> tbl; if(cap==4)tbl.reserve(12000000);
 auto emit=[&](int start,int k,W s,uint32_t m, auto&& self)->void {
   tbl.push_back({s,m});
   if(k<cap)for(int i=start;i<n;i++)if(!used[i])self(i+1,k+1,s^C[i],m<<8|uint32_t(i+1),self);
 };
 emit(0,0,0,0,emit);
 std::sort(tbl.begin(),tbl.end(),[](const Entry& a,const Entry& b){return a.s<b.s;});
 int best=2*cap+1; Mask winner;
 for(size_t i=0;i<tbl.size()&&best>1;i++){
   for(size_t j=i+1;j<tbl.size()&&best>1&&tbl[j].s==tbl[i].s;j++){
     Mask z;
     for(uint32_t v:{tbl[i].m,tbl[j].m})for(;v;v>>=8)z.flip((v&255)-1);
     int wt=0;for(W x:z.a)wt+=__builtin_popcountll(x);
     if(wt<best&&outside(z)){best=wt;winner=z;}
   }
 }
 std::cout<<"controls "<<t<<", entries "<<tbl.size()<<", ";
 if(best>2*cap)std::cout<<"distance > "<<2*cap;
 else{std::cout<<"exact distance "<<best<<", witness:";for(int i=0;i<n;i++)if(winner.has(i))std::cout<<" "<<i;}
 std::cout<<"\n";
}
