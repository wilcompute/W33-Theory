// Cheap paired estimator using seven time origins on each whole-path sample.
#include "worldsheet_half.hpp"
#include <time.h>
using V12=array<double,12>;
using Trio=array<Mode,3>;
V12 pairedall(HT& g,double q,double s,double h){
 const int N=13;
 const double zstar=.5*(exp(-h*1.15)+exp(-h*1.65));
 vector<pair<double,int>> time;
 for(int n=0;n<N;++n){
  double c=g.T/2+(n-6)*.22/q;
  for(int j=0;j<3;++j){
    double t=(s+j*h/2)/q,u=(2*s+j*h/2)/q;
    time.emplace_back(c-t,12*n+4*j);time.emplace_back(c-u,12*n+4*j+1);
    time.emplace_back(c+t,12*n+4*j+2);time.emplace_back(c+u,12*n+4*j+3);
  }
 }
 sort(time.begin(),time.end());
 auto all=g.collect();auto w=g.get_mode();int now=0;size_t a=0;
 array<Trio,N> L{},R{};
 for(auto [t,i]:time){
   while(a<all.size()&&all[a].t<t){for(int j=0;j<6;++j)w[j]+=g.change[all[a].a][j];++a;}
   auto &z=(i%4<2?L:R)[i/12][(i%12)/4];
   for(int j=0;j<6;++j)z[j]+=(i%2?-1.:1.)*w[j];
 }
 V12 out{};double f=1./(N*3.*q);
 for(int n=0;n<N;++n)for(int j=0;j<4;++j)for(int d=0;d<3;++d){
   auto val=[&](const Trio&a,int k){return j<3?a[j][k]:a[2][k]-zstar*a[0][k];};
   auto ly=val(L[n],2*d),lz=val(L[n],2*d+1),ry=val(R[n],2*d),rz=val(R[n],2*d+1);
   out[3*j]+=f*real(conj(ly)*ry);out[3*j+1]+=f*real(conj(lz)*rz);
   out[3*j+2]+=.5*f*real(conj(ly)*rz+conj(lz)*ry);
 }
 return out;
}
int main(int argc,char**argv){
 if(argc!=9){cerr<<"L warm draws outer_stride blocks tail_scaled alpha seed\n";return 1;}
 assert(getenv("WORLD_CENTERS"));
 int l=atoi(argv[1]),warm=atoi(argv[2]),draws=atoi(argv[3]),stride=atoi(argv[4]),blk=atoi(argv[5]);
 double tail=atof(argv[6]),alpha=atof(argv[7]);auto seed=stoull(argv[8]);
 assert(draws%blk==0&&seed&&tail>=1.32);
 double q=2*sin(acos(-1.)/l),s=.3,h=.7,T=(4*s+2*h+2*tail)/q;
 const double zstar=.5*(exp(-h*1.15)+exp(-h*1.65));
 HT g(l,seed,T,.02,alpha);g.initialize(seed%2==0);
 for(int k=0;k<warm;++k){g.sweep();if(k%100==0)g.validate();}
 vector<array<V12,2>> out(blk);double t0=0,t1=0;
 auto now=[](){timespec z{};clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&z);return z.tv_sec+z.tv_nsec*1e-9;};
 for(int k=0;k<draws;++k){auto t=now();
   for(int j=0;j<stride;++j)g.sweep();
   if(k%100==0)g.validate();
   auto w=g.observe(q,s,h);int b=k/(draws/blk);
   for(int j=0;j<9;++j)out[b][0][j]+=w[j]/(draws/blk);
   for(int j=0;j<3;++j)out[b][0][9+j]+=(w[6+j]-2*zstar*w[3+j]+zstar*zstar*w[j])/(draws/blk);
   t0+=now()-t;t=now();
   auto w1=pairedall(g,q,s,h);
   for(int j=0;j<12;++j)out[b][1][j]+=w1[j]/(draws/blk);
   t1+=now()-t;
 }
 cout<<setprecision(10)<<"L "<<l<<" seed "<<seed<<" q "<<q<<" T "<<T<<" alpha "<<alpha<<" draws "<<draws<<" warm "<<warm<<" stride "<<stride<<" K 1 blocks "<<blk<<" change_half 0 time_outer "<<t0<<" time_half "<<t1<<" cpuK1 "<<t1<<"\n";
 for(int b=0;b<blk;++b)for(int k=0;k<2;++k){cout<<"B "<<b<<" K "<<k;for(auto x:out[b][k])cout<<" "<<x;cout<<"\n";}
}

