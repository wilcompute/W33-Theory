// Noncloning replica exchange for open continuous-time trajectories.
#include "path_guide.hpp"
#include <deque>
#include <cstdlib>
struct Bead {
 vector<int> e,act,pos;int E;
 Obs mode;array<int,5> count;
 explicit Bead(const PathGuide& g):e(g.e),act(g.act),pos(g.pos),E(g.E2),mode(g.mode),count(g.count){}
 void into(PathGuide& g)const{g.e=e;g.act=act;g.pos=pos;g.E2=E;g.mode=mode;g.count=count;}
};
struct Gap{array<int,3> nj{};double fk=0;};
struct Replica{
 deque<Bead> path;deque<Gap> gap;
 double sum=0;bool dir=true;int tracer=0;
 void init(PathGuide&g,int n,double dt,double mu,double off,int id){
   tracer=id;path.clear();gap.clear();sum=0;path.emplace_back(g);
   for(int j=0;j<n;++j){Gap x;x.fk=g.advancePath(dt,mu,off,x.nj);gap.push_back(x);sum+=x.fk;path.emplace_back(g);}
 }
 bool move(PathGuide&g,double l,double dt,double mu,double off){
   if((g.rnd()&63)==0)dir=(g.rnd()&1)!=0;
   (dir?path.back():path.front()).into(g);
   Gap x;x.fk=g.advancePath(dt,mu,off,x.nj);double d=x.fk-(dir?gap.front():gap.back()).fk;
   if(log(g.uni())<min(0.,l*d)){
      if(dir){path.pop_front();gap.pop_front();path.emplace_back(g);gap.push_back(x);}
      else{path.pop_back();gap.pop_back();path.emplace_front(g);gap.push_front(x);}
      sum+=d;return true;
   }
   dir=!dir;return false;
 }
};
int main(int argc,char**argv){
 if(argc!=12){cerr<<"L warm draws stride blocks mu alpha m tail_units replicas seed\n";return 1;}
 const int L=atoi(argv[1]),warm=atoi(argv[2]),draws=atoi(argv[3]),stride=atoi(argv[4]),blocks=atoi(argv[5]);
 const double mu=atof(argv[6]),alpha=atof(argv[7]),off=-1.4*L*L*L;
 const int m=atoi(argv[8]),h=atoi(argv[9]),R=atoi(argv[10]);const auto seed=stoull(argv[11]);const double s=.3,q=2*sin(acos(-1.)/L),dt=s/(q*m);
 assert(L>=2&&warm>0&&draws%blocks==0&&m>1&&m%2==0&&h>0&&R>1&&seed);
 const int n=(4+2*h)*m,c=n/2;
 PathGuide g(L,seed,alpha,0.);Ice eq(L,seed+287);vector<Replica> r(R);
 for(int i=0;i<R;++i){
   for(int j=0;j<2500;++j)eq.worm();g.e=eq.e;g.init();r[i].init(g,n,dt,mu,off,i);
 }
 vector<int64_t> pTry(R),pAcc(R),sTry(R-1),sAcc(R-1);vector<int> tagged(R),visits(R),win(R);
 int64_t rounds=0,ns=0,refreshes=0;const bool refresh=getenv("REPTEMP_REFRESH")!=nullptr;
 vector<array<double,11>> res(blocks);
 auto save=[&](array<double,11>& z){
     auto &a=r.back();
     for(int j=2;j<=4;++j){
       const auto &v=a.path[c-j*m/2].mode,&w=a.path[c+j*m/2].mode;
       array<double,3> f={real(conj(v[0])*w[0]),real(conj(v[1])*w[1]),.5*real(conj(v[0])*w[1]+conj(v[1])*w[0])};
       for(int k=0;k<3;++k)z[k]+=f[k]*((j==3?-2.:1.)/q);
       z[6+j]+=(f[0]+f[1])/2;
     }
     const int lo=c-m,hi=c+m;
     for(int k=lo;k<hi;++k)for(int j=0;j<2;++j)z[3+j]+=a.gap[k].nj[j]/(2.*(hi-lo)*g.V*dt);
     z[5]+=(norm(a.path[c].mode[0])+norm(a.path[c].mode[1]))/2;
     z[6]+=a.path[c].E/double(g.V);z[7]+=a.path[c].act.size()/double(g.V);
 };
 auto sweep=[&](){
    for(int j=0;j<R;++j){++pTry[j];pAcc[j]+=r[j].move(g,double(j)/(R-1),dt,mu,off);}
    // Checkerboard ladders every fourth elementary update; deterministic
    // alternating composition leaves the product target invariant.
    if(ns%4==0){
      for(int j=(ns/4)%2;j<R-1;j+=2){
        ++sTry[j];double a=(r[j].sum-r[j+1].sum)/(R-1);
        if(log(g.uni())<min(0.,a)){++sAcc[j];swap(r[j],r[j+1]);}
      }
      int j=r.front().tracer;
      if(tagged[j]==2){++visits[j];++rounds;}
      tagged[j]=1;
      j=r.back().tracer;
      if(tagged[j]==1)tagged[j]=2;
    }
    if(refresh&&ns%512==0){
      // Heat-bath reference path conditional on an MH-updated reference
      // endpoint. The stopping-time worm proposal is reversible under the
      // uniform current measure, so the MH factor merely adds psi_T^2.
      eq.e=r.front().path.front().e;
      int E=r.front().path.front().E;
      for(int j=0;j<32;++j){
        auto old=eq.e;eq.worm();int U=0;for(int e:eq.e)U+=e*e;
        if(log(g.uni())<min(0.,-2*alpha*(U-E)))E=U;else old.swap(eq.e);
      }
      g.e=eq.e;g.init();auto &z=r.front();z.init(g,n,dt,mu,off,z.tracer);++refreshes;
    }
    if(ns%4096==0){r[R-1].path[c].into(g);g.verifyGuide();}
    ++ns;
 };
 for(int i=0;i<warm;++i)sweep();
 fill(pTry.begin(),pTry.end(),0);fill(pAcc.begin(),pAcc.end(),0);fill(sTry.begin(),sTry.end(),0);fill(sAcc.begin(),sAcc.end(),0);fill(tagged.begin(),tagged.end(),0);fill(visits.begin(),visits.end(),0);rounds=refreshes=0;
 for(int i=0;i<draws;++i){
   for(int k=0;k<stride;++k)sweep();
   save(res[i/(draws/blocks)]);
 }
 double acc=1;for(int j=0;j<R-1;++j)acc=min(acc,sAcc[j]/double(sTry[j]));
 cout<<setprecision(10)<<"L "<<L<<" seed "<<seed<<" warm "<<warm<<" draws "<<draws<<" stride "<<stride<<" q "<<q<<" mu "<<mu<<" alpha "<<alpha<<" m "<<m<<" dt "<<dt<<" tail "<<h*s/q<<" T "<<n*dt<<" replicas "<<R<<" physical_accept "<<pAcc.back()/double(pTry.back())<<" min_swap_accept "<<acc<<" round_trips "<<rounds<<" ref_refreshes "<<refreshes<<"\n";
 for(int b=0;b<blocks;++b){
   cout<<"B "<<b<<" F_y F_z F_yz M_y M_z S U D C2 C3 C4";
   for(auto x:res[b])cout<<" "<<x/(draws/blocks);
   cout<<"\n";
 }
}

