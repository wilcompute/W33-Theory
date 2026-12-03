// Lifted reptation of reversible continuous-time spin-1 trajectories.
// Build with path_guide.hpp extracted from the prior flippability_filter.cpp.
#include "path_guide.hpp"
#include <deque>
struct Bead {
 vector<int> e,act,pos;int E;
 Obs mode;array<int,5> count;
 explicit Bead(const PathGuide& g):e(g.e),act(g.act),pos(g.pos),E(g.E2),mode(g.mode),count(g.count){}
 void into(PathGuide& g)const {g.e=e;g.act=act;g.pos=pos;g.E2=E;g.mode=mode;g.count=count;}
};
struct Gap {array<int,3> nj{};double fk=0;};
using Block=array<double,13>;
int main(int argc,char**argv){
 if(argc!=12){cerr<<"L warm draws stride blocks mu alpha nu m tail_units seed; actual mu/nu proposal at L=2, endpoints otherwise\n";return 1;}
 const int L=atoi(argv[1]),warm=atoi(argv[2]),draws=atoi(argv[3]),stride=atoi(argv[4]),blocks=atoi(argv[5]);
 const double mu=atof(argv[6]),alpha=atof(argv[7]),nu=atof(argv[8]),off=-1.4*L*L*L;
 const int m=atoi(argv[9]),h=atoi(argv[10]);const auto seed=stoull(argv[11]); const double s=.3,q=2*sin(acos(-1.)/L),dt=s/(q*m);
 assert(L>=2&&warm>0&&draws>=blocks&&draws%blocks==0&&stride>0&&m>0&&m%2==0&&h>0&&seed);
 const int n=(4+2*h)*m,c=n/2;const bool refresh=getenv("REPTATE_REFRESH")!=nullptr;
 PathGuide g(L,seed,alpha,L==2?nu:0.);
 g.jumpguide=(L==2);if(g.jumpguide)g.initMemo();
 g.init();
 // Starting state alternates cold and randomized across seeds. This is not the target.
 if(seed%2==0){Ice eq(L,seed+12);for(int i=0;i<5000;++i)eq.worm();g.e=eq.e;g.init();}
 auto getGap=[&](){Gap x;x.fk=g.advancePath(dt,mu,off,x.nj);return x;};
 deque<Bead> path;deque<Gap> gap;path.emplace_back(g);
 for(int i=0;i<n;++i){gap.push_back(getGap());path.emplace_back(g);}
 bool forward=true;int64_t accepted=0,tries=0,streak=0,maxstreak=0,bounces=0;
 double dist=0,maxdist=0,minwalk=0,maxwalk=0;
 vector<Block> res(blocks);
 auto save=[&](Block& z){
   array<double,3> filter{};
   for(int j=2;j<=4;++j){
     const auto &a=path[c-j*m/2].mode,&b=path[c+j*m/2].mode;
     array<double,3> C={real(conj(a[0])*b[0]),real(conj(a[1])*b[1]),.5*real(conj(a[0])*b[1]+conj(a[1])*b[0])};
     auto wt=(j==3?-2.:1.)/q;
     for(int k=0;k<3;++k)filter[k]+=wt*C[k];
     z[6+j]+=(C[0]+C[1])/2;
   }
   for(int k=0;k<3;++k)z[k]+=filter[k];
   const int lo=c-m,hi=c+m;
   for(int k=lo;k<hi;++k)for(int j=0;j<2;++j)z[3+j]+=gap[k].nj[j]/(2.*(hi-lo)*g.V*dt);
   z[5]+=(norm(path[c].mode[0])+norm(path[c].mode[1]))/2;
   z[6]+=path[c].E/double(g.V);
   z[7]+=path[c].act.size()/double(g.V);
 };
 auto attempt=[&](){
    ++tries;
    if(refresh&&(g.rnd()&63)==0)forward=(g.rnd()&1)!=0; // invariant direction refresh
    const auto &live=forward?path.back():path.front();
    const auto &cut=forward?path[1]:path[n-1];
    const auto &drop=forward?path.front():path.back();
    const auto &oldgap=forward?gap.front():gap.back();
    live.into(g);auto x=getGap();
    const double R=x.fk-oldgap.fk+(L==2?0.:nu)*(int(g.act.size())+int(cut.act.size())-int(live.act.size())-int(drop.act.size()));
    if(log(g.uni())<min(0.,R)){
      if(forward){path.pop_front();gap.pop_front();path.emplace_back(g);gap.push_back(x);}
      else{path.pop_back();gap.pop_back();path.emplace_front(g);gap.push_front(x);}
      ++accepted;++streak;maxstreak=max(maxstreak,streak);dist+=forward?1:-1;maxdist=max(maxdist,abs(dist));minwalk=min(minwalk,dist);maxwalk=max(maxwalk,dist);
    }else{forward=!forward;++bounces;streak=0;}
    if(tries%4096==0){path[c].into(g);g.verifyGuide();}
 };
 for(int i=0;i<warm;++i)attempt();
 tries=accepted=streak=maxstreak=bounces=0;dist=maxdist=minwalk=maxwalk=0;
 for(int i=0;i<draws;++i){
   for(int k=0;k<stride;++k)attempt();
   save(res[i/(draws/blocks)]);
 }
 cout<<setprecision(10)<<"L "<<L<<" seed "<<seed<<" warm "<<warm<<" draws "<<draws<<" stride "<<stride<<" q "<<q<<" mu "<<mu<<" alpha "<<alpha<<" nu "<<nu<<" m "<<m<<" dt "<<dt<<" tail "<<h*s/q<<" T "<<n*dt<<" accept "<<accepted/double(tries)<<" bounces "<<bounces<<" max_streak "<<maxstreak<<" max_disp "<<maxdist<<" net_disp "<<dist<<" range "<<maxwalk-minwalk<<"\n";
 for(int b=0;b<blocks;++b){
   cout<<"B "<<b<<" F_y F_z F_yz M_y M_z S U D C2 C3 C4";
   for(int i=0;i<11;++i)cout<<" "<<res[b][i]/(draws/blocks);
   cout<<"\n";
 }
}

