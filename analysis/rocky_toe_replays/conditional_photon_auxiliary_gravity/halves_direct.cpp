// Paired fixed-center scalar/matrix Euclidean moment estimator.
#include "worldsheet_half.hpp"
#include <chrono>
#include <time.h>
using Trio=array<Mode,3>;
using Mat=array<double,12>;
struct Sub:HT {
 Sub(int l,uint64_t seed,double t,double a):HT(l,seed,t,.02,a){pin_start=true;}
 Trio read_y(double q,double s,double h){
  vector<pair<double,int>> times;
  for(int j=0;j<3;++j){times.emplace_back((s+j*h/2)/q,2*j);times.emplace_back((2*s+j*h/2)/q,2*j+1);}
  sort(times.begin(),times.end());
  auto marks=collect();auto w=get_mode();size_t i=0;Trio out{};
  for(auto [t,a]:times){while(i<marks.size()&&marks[i].t<t){for(int k=0;k<6;++k)w[k]+=change[marks[i].a][k];++i;}
    for(int k=0;k<6;++k)out[a/2][k]+=(a%2?-1.:1.)*w[k];}
  return out;
 }
};
Mat cross(const Trio&a,const Trio&b,double q,int n){
 Mat r{};
 for(int j=0;j<3;++j)for(int d=0;d<3;++d){
  double z=1./(3.*q*n*n);
  r[3*j]+=z*real(conj(a[j][2*d])*b[j][2*d]);
  r[3*j+1]+=z*real(conj(a[j][2*d+1])*b[j][2*d+1]);
  r[3*j+2]+=.5*z*real(conj(a[j][2*d])*b[j][2*d+1]+conj(a[j][2*d+1])*b[j][2*d]);
 }
 for(int d=0;d<3;++d){
   double z=1./(3.*q*n*n);
   const auto ay=a[2][2*d]-.5*a[0][2*d],az=a[2][2*d+1]-.5*a[0][2*d+1];
   const auto by=b[2][2*d]-.5*b[0][2*d],bz=b[2][2*d+1]-.5*b[0][2*d+1];
   r[9]+=z*real(conj(ay)*by);r[10]+=z*real(conj(az)*bz);
   r[11]+=.5*z*real(conj(ay)*bz+conj(az)*by);
 }
 return r;
}
int main(int argc,char**argv){
 if(argc!=10){cerr<<"L warm draws outer_stride blocks tail_scaled alpha seed max_halves\n";return 1;}
 int l=atoi(argv[1]),warm=atoi(argv[2]),draws=atoi(argv[3]),stride=atoi(argv[4]),blk=atoi(argv[5]);
 double tail=atof(argv[6]),alpha=atof(argv[7]);auto seed=stoull(argv[8]);int K=atoi(argv[9]);
 int nK=1;for(int k=1;k<K;k*=2)++nK;assert(draws%blk==0&&seed&&(K&(K-1))==0);
 double q=2*sin(acos(-1.)/l),s=.3,h=.5,T=(4*s+2*h+2*tail)/q,c=T/2;
 HT g(l,seed,T,.02,alpha);Sub a(l,seed+6677,c,alpha),b(l,seed+88777,c,alpha);
 g.initialize(seed%2==0);
 for(int k=0;k<warm;++k){g.sweep();if(k%100==0)g.validate();}
 vector<vector<Mat>> out(blk,vector<Mat>(nK+1));double time_outer=0,time_half=0;vector<double> cpu(nK+1);
 auto now=[](){timespec z{};clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&z);return z.tv_sec+z.tv_nsec*1e-9;};
 auto elapsed=[&](double t){return now()-t;};
 for(int n=0;n<draws;++n){
   int jBlock=n/(draws/blk),x=0;
   auto t=now();
   for(int j=0;j<stride;++j)g.sweep();
   auto whole=g.observe(q,s,h);for(int u=0;u<9;++u)out[jBlock][0][u]+=whole[u]/(draws/blk);
   for(int u=0;u<3;++u)out[jBlock][0][9+u]+=(whole[6+u]-whole[3+u]+.25*whole[u])/(draws/blk);
   time_outer+=elapsed(t);t=now();
   // Original stationary left and right seeds are independent given E(c).
   // Reversing the left reverses the plaquette signs; diagonal action unchanged.
   a.e=g.e;
   for(int p=0;p<int(g.stream.size());++p){
      a.stream[p].clear();b.stream[p].clear();
      auto &old=g.stream[p];
      for(auto j:old)if(j.t<c){for(int k=0;k<4;++k)a.e[g.pe[p][k]]+=g.dsign(j.a,k);}
      else b.stream[p].push_back({j.t-c,j.a});
      for(auto it=old.rbegin();it!=old.rend();++it)if(it->t<c)a.stream[p].push_back({c-it->t,it->a^1});
   }
   b.e=a.e;
   if(n%100==0){g.validate();a.validate();b.validate();}
   Trio aa{},bb{};
   for(int k=1;k<=K;++k){
      auto ma=a.read_y(q,s,h),mb=b.read_y(q,s,h);
      for(int u=0;u<3;++u)for(int d=0;d<6;++d){aa[u][d]+=ma[u][d];bb[u][d]+=mb[u][d];}
      if((k&(k-1))==0){auto o=cross(aa,bb,q,k);++x;cpu[x]+=elapsed(t);for(int u=0;u<12;++u)out[jBlock][x][u]+=o[u]/(draws/blk);}
      if(k<K){a.sweep();b.sweep();}
   }
   assert(x==nK&&a.e==b.e);
   if(n%100==0){a.validate();b.validate();}
   time_half+=elapsed(t);
 }
 cout<<setprecision(10)<<"L "<<l<<" seed "<<seed<<" seven "<<(getenv("WORLD_CENTERS")?1:0)<<" q "<<q<<" T "<<T<<" alpha "<<alpha<<" draws "<<draws<<" warm "<<warm<<" stride "<<stride<<" K "<<K<<" blocks "<<blk<<" time_outer "<<time_outer<<" time_half "<<time_half<<" change_half "<<(a.acc+b.acc)/double(a.att+b.att)<<" center_half "<<(a.center+b.center)/double(a.att+b.att);
 for(int k=1;k<=nK;++k)cout<<" cpuK"<<(1<<(k-1))<<" "<<cpu[k];cout<<"\n";
 for(int j=0;j<blk;++j)for(int k=0;k<=nK;++k){
   cout<<"B "<<j<<" K "<<(k?(1<<(k-1)):0);for(double z:out[j][k])cout<<" "<<z;cout<<"\n";
 }
}

