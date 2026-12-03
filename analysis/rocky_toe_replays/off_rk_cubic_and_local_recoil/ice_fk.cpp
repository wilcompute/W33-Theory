#define main old_ice_main
#include "ice_rk.cpp"
#undef main
#include <map>
using A6=array<C,6>;
struct Running{
 double mx=-1e300, sw{},sw2{}, yy{},zz{}, ex{}, ey{};
 void add(double lw,double y,double z){
    if(lw>mx){double q=exp(mx-lw);sw*=q;sw2*=q*q;yy*=q;zz*=q;ex*=q;ey*=q;mx=lw;}
    double w=exp(lw-mx);sw+=w;sw2+=w*w;yy+=w*y;zz+=w*z;
 }
 void append(const Running &from){
   if(from.sw==0)return;
   if(from.mx>mx){double q=exp(mx-from.mx);sw*=q;sw2*=q*q;yy*=q;zz*=q;mx=from.mx;}
   double f=exp(from.mx-mx);sw+=f*from.sw;sw2+=f*f*from.sw2;yy+=f*from.yy;zz+=f*from.zz;
 }
};
double measure(Ice &g,int k){
 A6 a{};
 for(int u=0;u<g.V;++u){
  int x[3]={g.x[u],(u/g.L)%g.L,u%g.L};
  for(int d=0,p=0;d<3;++d)for(int j=0;j<3;++j)if(j!=d)a[p++]+=g.phase[k*x[d]%g.L]*double(g.e[3*u+j]);
 }
 double ans=0;for(auto q:a)ans+=norm(q);
 return ans/(6*g.V);
}
vector<double> walk(Ice &g,const vector<double>& times,vector<C>* obs=nullptr){
 double t=0,start=0,val=0,center=.78*g.V;
 size_t j=0; vector<double> ret(times.size());
 while(j<times.size()){
   double rate=g.act.size();
   double tn=rate? t-log(g.uni())/rate:1e100;
   while(j<times.size()&&times[j]<=tn){ret[j]=val+(times[j]-start)*(rate-center);if(obs)(*obs)[j]=g.mode;++j;}
   if(j==times.size())break;
   val+=(tn-start)*(rate-center);start=t=tn;g.jump();
 }
 return ret;
}
int dynamic(int L,int n,uint64_t seed){
 Ice eq(L,seed),g(L,seed+1);
 assert(n%20==0);
 double q=2*sin(acos(-1)/L);
 double beta=1.5/(q*q);
 vector<double> times={.25/(q*q),1/(q*q)};
 vector<double> ts={times[0],times[1],times[0]+beta,times[1]+beta};
 sort(ts.begin(),ts.end());
 vector<Running> totals(12);vector<vector<Running>> groups(20,vector<Running>(12));vector<C> modes(ts.size());
 for(int j=0;j<700;++j)eq.worm();
 for(int i=0;i<n;++i){
   for(int j=0;j<12;++j)eq.worm();
   g.e=eq.e;g.reset(); C origin=g.mode;
   double a=walk(g,{beta})[0];
   g.e=eq.e;g.reset();auto b=walk(g,ts,&modes);
   for(int j=0,k=0;j<2;++j){
     // Here beta is greater than both t values.
     double y=real(conj(origin)*modes[j]);double z=norm(origin);
     for(double d:{0.,.003,.01,.02,.03,.05}){
       double lw=d*(a+b[j+2]);
       totals[k].add(lw,y,z);groups[i/(n/20)][k].add(lw,y,z);++k;
     }
   }
 }
 cout<<setprecision(9);
 for(int j=0,k=0;j<2;++j)for(double d:{0.,.003,.01,.02,.03,.05}){
    auto a=totals[k];vector<double> drop;
    for(int in=0;in<20;++in){Running t;for(int m=0;m<20;++m)if(in!=m)t.append(groups[m][k]);drop.push_back(t.yy/t.sw);}
    double mean=0,var=0;for(double xx:drop)mean+=xx/20;for(double xx:drop)var+=(xx-mean)*(xx-mean)*19/20;
    cout<<L<<" "<<seed<<" "<<beta<<" "<<times[j]<<" "<<d<<" "<<a.yy/a.sw<<" "<<sqrt(var)<<" "<<a.zz/a.sw<<" "<<a.sw*a.sw/a.sw2<<"\n";
    ++k;
 }
 return 0;
}
int main(int argc,char**argv){
 assert(argc>=4);
 int L=atoi(argv[1]),n=atoi(argv[2]);uint64_t seed=stoull(argv[3]);assert(n%20==0);if(argc>4)return dynamic(L,n,seed);
 Ice eq(L,seed),g(L,seed+1);
 assert(eq.x[L*L]==1); // x varies slowest in the original site indexing.
 double q=2*sin(acos(-1)/L);
 vector<double> tau={.5/(q*q),1.5/(q*q),3/(q*q)},d={0,.0025,.005,.01,.02,.04,.08,.1};
 const int K=d.size()*tau.size();
 vector<vector<Running>> groups(20,vector<Running>(K));
 vector<Running> totals(K);
 for(int i=0;i<1000;++i)eq.worm();
 for(int i=0;i<n;++i){
  for(int j=0;j<10;++j)eq.worm();
  double obs=measure(eq,1),obs2=L>=6?measure(eq,2):0;
  g.e=eq.e;g.reset();auto a=walk(g,tau);
  g.e=eq.e;g.reset();auto b=walk(g,tau);
  for(int j=0,k=0;j<(int)tau.size();++j)for(auto de:d){
    auto lw=de*(a[j]+b[j]);
    totals[k].add(lw,obs,obs2);groups[i/(n/20)][k].add(lw,obs,obs2);++k;
  }
  if(i%500==0)eq.verify();
 }
 cout<<setprecision(9);
 for(int j=0,k=0;j<(int)tau.size();++j)for(auto de:d){
    auto tot=totals[k];
    double s=tot.yy/tot.sw,s2=tot.zz/tot.sw,ess=tot.sw*tot.sw/tot.sw2,var=0;
    vector<double> drop;
    for(int b=0;b<20;++b){Running z;for(int c=0;c<20;++c)if(c!=b)z.append(groups[c][k]);drop.push_back(z.yy/z.sw);}
    double mean=0;for(auto x:drop)mean+=x/20;
    for(auto x:drop)var+=(x-mean)*(x-mean)*19/20;
    cout<<L<<" "<<seed<<" "<<tau[j]<<" "<<de<<" "<<s<<" "<<sqrt(var)<<" "<<s2<<" "<<ess<<" "<<(s2>0?s/s2:0)<<"\n";++k;
 }
}
