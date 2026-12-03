#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <complex>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <string>
#include <vector>
using namespace std;
using C=complex<double>;
struct Ice {
 int L,V; uint64_t rng; vector<int> e,x; vector<array<int,6>> dest, edge; vector<array<int,4>> pe, ep;
 vector<int> xy,act,slot; vector<C> phase; C mode=0;
 Ice(int l,uint64_t seed): L(l),V(l*l*l),rng(seed),e(3*V),x(V),dest(V),edge(V),xy(3*V),act(),slot(3*V),phase(l) {
   auto index=[&](int a,int b,int c){return ((a+L)%L*L+(b+L)%L)*L+(c+L)%L;};
   vector<int> deg(3*V);
   for(int a=0;a<L;++a) phase[a]=polar(1.,2*acos(-1.)*a/L);
   for(int a=0;a<L;++a) for(int b=0;b<L;++b) for(int c=0;c<L;++c) {
     int u=index(a,b,c);x[u]=a;
     dest[u]={index(a+1,b,c),index(a,b+1,c),index(a,b,c+1),
              index(a-1,b,c),index(a,b-1,c),index(a,b,c-1)};
     e[3*u]=b%2?1:-1;e[3*u+1]=c%2?1:-1;e[3*u+2]=a%2?1:-1;
     for(int d=0;d<6;++d) edge[u][d]=3*(d<3?u:dest[u][d])+d%3;
   }
   ep.resize(3*V);
   for(int u=0;u<V;++u) for(int i=0;i<3;++i) for(int j=i+1;j<3;++j){
     int p=pe.size();xy[p]=(i==0&&j==1);
     pe.push_back({3*u+i,3*dest[u][i]+j,3*dest[u][j]+i,3*u+j});
     for(int n:pe[p]) ep[n][deg[n]++]=p;
   }
   assert(all_of(deg.begin(),deg.end(),[](int d){return d==4;}));
   verify();
 }
 uint64_t rand64(){rng^=rng>>12;rng^=rng<<25;rng^=rng>>27;return rng*2685821657736338717ULL;}
 int rnd(int n){return int((__uint128_t(rand64())*uint64_t(n))>>64);}
 double uni(){return (double(rand64()>>11)+.5)*0x1p-53;}
 bool flip(int p)const{auto a=pe[p];return e[a[0]]==e[a[1]]&&e[a[0]]==-e[a[2]]&&e[a[0]]==-e[a[3]];}
 void verify()const{
   array<int,3> flow{};
   for(int u=0;u<V;++u){
     int D=0;for(int d=0;d<6;++d)D+=(d<3?1:-1)*e[edge[u][d]];
     assert(D==0);for(int d=0;d<3;++d)flow[d]+=e[3*u+d];
   }
   for(auto v:flow)assert(v==0);
 }
 void worm() {
   int start=rnd(V),u=start; array<int,3> w{}; vector<int> hist;
   do {
     int out[6],n=0;
     for(int d=0;d<6;++d) if(e[edge[u][d]]==(d<3?1:-1))out[n++]=d;
     assert(n==(hist.empty()?3:4));
     int d=out[rnd(n)],z=edge[u][d]; w[d%3]+=d<3?1:-1;
     e[z]=-e[z];hist.push_back(z);u=dest[u][d];
   }while(u!=start);
   if(w!=array<int,3>{}) for(int z:hist)e[z]=-e[z];
 }
 pair<C,int> observe()const{
   C f=0.; int n=0;
   for(int u=0;u<V;++u) f+=double(e[3*u+1])*phase[x[u]];
   for(int p=0;p<3*V;++p) if(xy[p]&&flip(p))++n;
   return {f/sqrt(double(V)),n};
 }
 void setact(int p,bool want) {
   if(want&&slot[p]<0) {slot[p]=act.size();act.push_back(p);}
   if(!want&&slot[p]>=0){int j=slot[p],last=act.back();act[j]=last;slot[last]=j;act.pop_back();slot[p]=-1;}
 }
 void reset(){
   act.clear();fill(slot.begin(),slot.end(),-1);
   mode=observe().first;
   for(int p=0;p<3*V;++p) setact(p,flip(p));
 }
 void jump(){
   int p=act[rnd(act.size())];
   for(int n:pe[p]){
     if(n%3==1) mode-=2.*double(e[n])*phase[x[n/3]]/sqrt(double(V));
     e[n]=-e[n];
   }
   for(int n:pe[p])for(int q:ep[n])setact(q,flip(q));
 }
};
struct Stats {double s=0,s2=0;int n=0; void add(double x){++n;s+=x;s2+=x*x;}double mean()const{return s/n;}double se()const{return sqrt(max(0.,(s2-s*s/n)/(n-1)/n));}};
int main(int argc,char**argv){
 string type=argv[1];int L=stoi(argv[2]),m=stoi(argv[3]);uint64_t sd=stoull(argv[4]);Ice I(L,sd);
 for(int t=0;t<600;++t)I.worm();
 double sb=4*pow(sin(acos(-1.)/L),2);Stats S,F,C1,C4;
 if(type=="stat"){
   assert(m%20==0);
   for(int b=0;b<20;++b){
     double s=0.,f=0.;
     for(int i=0;i<m/20;++i){
       for(int j=0;j<6;++j)I.worm();
       auto [z,n]=I.observe(); s+=norm(z);f+=double(n)/I.V;
     }
     S.add(s/(m/20));F.add(f/(m/20));I.verify();
   }
   cout<<"stat "<<L<<" "<<sd<<" S "<<S.mean()<<" "<<S.se()<<" fxy "<<F.mean()<<" "<<F.se()<<" M1/S "<<2*F.mean()*sb/S.mean()<<" scaled "<<2*F.mean()/S.mean()<<"\n";
 }else {
   assert(m%20==0); double c0=0,c1=0,c4=0; int width=m/20;
   for(int i=0;i<m;++i){
     for(int j=0;j<12;++j)I.worm();
     I.reset();
     C a=I.mode; double t=0, tau=.25/sb, tau2=1./sb;
     bool one=false;
     while(true) {
       double next=I.act.empty()?1e300:t-log(I.uni())/I.act.size();
       if(!one&&next>=tau){c1+=real(conj(a)*I.mode);one=true;}
       if(next>=tau2){c4+=real(conj(a)*I.mode);break;}
       t=next;I.jump();
     }
     c0+=norm(a);
     if((i+1)%width==0){S.add(c0/width); C1.add(c1/width); C4.add(c4/width);c0=c1=c4=0;}
     if(i%64==0){I.verify();assert(abs(I.observe().first-I.mode)<1e-8);}
   }
   cout<<"dyn "<<L<<" "<<sd<<" C0 "<<S.mean()<<" "<<S.se()<<" C(t*s²=.25) "<<C1.mean()<<" "<<C1.se()<<" C(t*s²=1) "<<C4.mean()<<" "<<C4.se()<<"\n";
 }
 return 0;
}

