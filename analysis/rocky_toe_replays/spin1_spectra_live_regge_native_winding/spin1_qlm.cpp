#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <complex>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <unordered_map>
#include <vector>
using namespace std;
using C=complex<double>;
using Obs=array<C,4>;
struct Ice {
 int L,V;uint64_t r;int E2=0;
 vector<int> e,act,pos;vector<array<int,6>> dest,edge;vector<array<int,4>> pe;
 vector<array<int,32>> affected;
 vector<C> phase; Obs mode{};
 Ice(int l,uint64_t seed):L(l),V(l*l*l),r(seed),e(3*V),dest(V),edge(V),phase(l) {
   auto idx=[&](int a,int b,int c){return ((a+L)%L*L+(b+L)%L)*L+(c+L)%L;};
   vector<vector<int>> linkp(3*V);
   for(int a=0;a<L;++a)phase[a]=polar(1.,2*acos(-1.)*a/L);
   for(int a=0;a<L;++a)for(int b=0;b<L;++b)for(int c=0;c<L;++c){
     int u=idx(a,b,c);dest[u]={idx(a+1,b,c),idx(a,b+1,c),idx(a,b,c+1),idx(a-1,b,c),idx(a,b-1,c),idx(a,b,c-1)};
     for(int d=0;d<6;++d)edge[u][d]=3*(d<3?u:dest[u][d])+d%3;
   }
   for(int u=0;u<V;++u)for(int i=0;i<3;++i)for(int j=i+1;j<3;++j){
     int p=pe.size();pe.push_back({3*u+i,3*dest[u][i]+j,3*dest[u][j]+i,3*u+j});
     for(int l:pe[p]){linkp[l].push_back(2*p);linkp[l].push_back(2*p+1);}
   }
   pos.resize(2*pe.size());
   for(auto b:pe){vector<int> a;for(int l:b)a.insert(a.end(),linkp[l].begin(),linkp[l].end());
     sort(a.begin(),a.end()); a.erase(unique(a.begin(),a.end()),a.end());assert(a.size()<=32);
     array<int,32> ar;ar.fill(-1);copy(a.begin(),a.end(),ar.begin());affected.push_back(ar);
   }
 }
 uint64_t rnd(){r^=r<<13;r^=r>>7;r^=r<<17;return r;}
 double uni(){return ((rnd()>>11)+.5)*0x1p-53;}
 int dsign(int i,int j)const{return ((i&1)?-1:1)*(j<2?1:-1);}
 bool can(int i)const {
   auto p=pe[i/2];
   for(int j=0;j<4;++j){int n=e[p[j]]+dsign(i,j);if(n<-1||n>1)return false;}
   return true;
 }
 void verify()const {
    array<int,3> w{};int en=0;
    for(int u=0;u<V;++u){
      int v=0;for(int d=0;d<6;++d)v+=(d<3?1:-1)*e[edge[u][d]];assert(v==0);
      for(int j=0;j<3;++j){int n=e[3*u+j];assert(abs(n)<=1);w[j]+=n;en+=n*n;}
    }
    for(int a:w)assert(a==0);
 }
 // A directed integer current worm. A rejected outward step is a self-transition.
 void worm(){
   int a=rnd()%V,u=a;array<int,3>w{};vector<pair<int,int>> history;
   do{
     int d=rnd()%6,l=edge[u][d],s=d<3?1:-1,n=e[l]+s;
     if(abs(n)>1)continue;
     e[l]=n;u=dest[u][d];w[d%3]+=s;history.push_back({l,s});
   }while(u!=a);
   if(w!=array<int,3>{})for(auto [l,s]:history)e[l]-=s;
 }
 void set(int i,bool b){
   int j=pos[i];
   if(j<0&&b){pos[i]=act.size();act.push_back(i);}
   if(j>=0&&!b){int l=act.back();act[j]=l;pos[l]=j;act.pop_back();pos[i]=-1;}
 }
 void reset(){
   mode={};E2=0;const double v=1/sqrt(double(V));
   act.clear();fill(pos.begin(),pos.end(),-1);
   for(int l=0;l<3*V;++l){
     E2+=e[l]*e[l];int j=l%3; if(j==0)continue;
     int x=(l/3)/(L*L);mode[j-1]+=v*phase[x]*double(e[l]);mode[j+1]+=v*phase[2*x%L]*double(e[l]);
   }
   for(int i=0;i<(int)pos.size();++i)set(i,can(i));
 }
 void jump(){
   int i=act[rnd()%act.size()]; const double v=1/sqrt(double(V));
   auto p=pe[i/2];
   for(int j=0;j<4;++j){
     int l=p[j],d=dsign(i,j);E2+=2*d*e[l]+1;e[l]+=d;assert(abs(e[l])<=1);
     int pol=l%3;if(!pol)continue;
     int x=(l/3)/(L*L);mode[pol-1]+=v*phase[x]*double(d);mode[pol+1]+=v*phase[2*x%L]*double(d);
   }
   for(int a:affected[i/2])if(a>=0)set(a,can(a));else break;
 }
};
struct Sum{
 double top=-1e300,w=0,w2=0;array<double,5>a{};
 void add(double x,const array<double,5>& v){
   if(x>top){double d=exp(top-x);w*=d;w2*=d*d;for(auto &z:a)z*=d;top=x;}
   x=exp(x-top);w+=x;w2+=x*x;
   for(int i=0;i<5;++i)a[i]+=v[i]*x;
 }
 void join(const Sum& x){
   if(x.w==0)return;
   if(x.top>top){double d=exp(top-x.top);w*=d;w2*=d*d;for(auto& z:a)z*=d;top=x.top;}
   double d=exp(x.top-top);w+=d*x.w;w2+=d*d*x.w2;
   for(int i=0;i<5;++i)a[i]+=d*x.a[i];
 }
};
struct Turn{double I=0,J=0;Obs e{};};
vector<Turn> walk(Ice& g,const vector<double>& times){
 vector<Turn> out(times.size());size_t p=0;double I=0,J=0,t=0;
 while(p<times.size()){
   double d=g.act.size(), tn=d>0?t-log(g.uni())/d:1e100;
   double f=g.E2-1.75*g.V, h=d-1.3*g.V;
   while(p<times.size()&&times[p]<=tn){double dt=times[p]-t;out[p]={I+dt*f,J+dt*h,g.mode};++p;}
   if(p==times.size())break;
   I+=(tn-t)*f;J+=(tn-t)*h;t=tn;g.jump();
 }
 return out;
}
int main(int argc,char**argv){
 assert(argc>=4);int L=atoi(argv[1]),n=atoi(argv[2]);uint64_t s=stoull(argv[3]);assert(n>0&&n%20==0);
 double q=2*sin(acos(-1)/L),q2=q*q;
 const bool dyn=argc>4;
 const double b=1.5/q2;
 const vector<double> right=dyn?vector<double>{.25/q2,1/q2,b+.25/q2,b+1/q2}:vector<double>{b/3,b,2*b};
 const vector<double> left=dyn?vector<double>{b}:right;
 const vector<pair<double,double>> pairs={{0,0},{.005,0},{.01,0},{.02,0},{.04,0},{0,.01},{0,.02}};
 const int nt=dyn?2:3,nr=nt*pairs.size();
 vector<Sum> total(nr);vector<vector<Sum>> batch(20,vector<Sum>(nr));
 Ice g(L,s+71),eq(L,s);
 for(int i=0;i<5000;++i)eq.worm();
 for(int i=0;i<n;++i){
   for(int j=0;j<12;++j)eq.worm();
   if(i%256==0)eq.verify();
   g.e=eq.e;g.reset();Obs x=g.mode;
   auto a=walk(g,left);
   g.e=eq.e;g.reset();auto z=walk(g,right);
   for(int k=0;k<nt;++k){
     const Obs y=dyn?z[k].e:x;
     array<double,5> f={real(conj(x[0])*y[0]),real(conj(x[1])*y[1]),
                        real((conj(x[0])*y[1]+conj(x[1])*y[0])/2.),
                        real(conj(x[2])*y[2]),real(conj(x[3])*y[3])};
     auto p=a[dyn?0:k],u=z[dyn?k+2:k];
     int j=0;
     for(auto [mu,delta]:pairs){
       double w=-mu*(p.I+u.I)+delta*(p.J+u.J);
       auto ix=k*pairs.size()+j++;total[ix].add(w,f);batch[i/(n/20)][ix].add(w,f);
     }
   }
 }
 cout<<setprecision(9);
 for(int k=0,ix=0;k<nt;++k)for(auto [mu,delta]:pairs){
   auto a=total[ix]; double mean=(a.a[0]+a.a[1])/(2*a.w),am=0,var=0;array<double,20> zz{};
   for(int i=0;i<20;++i){Sum g;for(int j=0;j<20;++j)if(i!=j)g.join(batch[j][ix]);zz[i]=(g.a[0]+g.a[1])/(2*g.w);am+=zz[i]/20;}
   for(double t:zz)var+=(t-am)*(t-am)*19/20.;
   cout<<(dyn?"dyn":"stat")<<" "<<L<<" "<<s<<" "<<(dyn?b:left[k])<<" "<<(dyn?right[k]:0)<<" "<<mu<<" "<<delta;
   for(double x:a.a)cout<<" "<<x/a.w;
   cout<<" "<<mean<<" "<<sqrt(var)<<" "<<a.w*a.w/a.w2<<"\n";++ix;
 }
 return 0;
}
