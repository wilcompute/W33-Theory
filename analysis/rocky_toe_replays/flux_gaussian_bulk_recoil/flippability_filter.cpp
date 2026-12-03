// Path-space forward walking with flippability endpoint conjugation.
// Continuous-time importance-sampled population projector, H=mu E2-A.
// Build beside copy of prior spin1_qlm.cpp; see reproduction notes.
#define main rk_original_main
#include "spin1_qlm.cpp"
#undef main
struct Guide: Ice {
  array<int,5> count{}; array<double,5> rates{}; double rmax;
  Guide(int L,uint64_t seed,double a):Ice(L,seed),rmax(exp(4*abs(a))) {
    for(int i=0;i<5;++i)rates[i]=exp(-a*(2*i-4));
  }
  int bin(int i) const {int d=4;for(int j=0;j<4;++j)d+=dsign(i,j)*e[pe[i/2][j]];assert(d>=0&&d<5);return d;}
  void init() {reset();count={};for(int i:act)++count[bin(i)];}
  void verifyGuide() const {verify();array<int,5>b{};for(int i=0;i<int(pos.size());++i)if(can(i)){assert(pos[i]>=0&&act[pos[i]]==i);++b[bin(i)];}else assert(pos[i]==-1);assert(b==count);}
  double exitrate()const {double a=0; for(int i=0;i<5;++i)a+=count[i]*rates[i];return a;}

};
using CM=array<double,3>;
struct Tagged{Obs e{};array<int,3> n{};int id=0;};
struct PathWalker{
 vector<int> e,act,pos;int E;
 Obs mode;array<int,5> bc;
 vector<Tagged> history;int ancestor;
 void swap(Guide& g){e.swap(g.e);act.swap(g.act);pos.swap(g.pos);std::swap(E,g.E2);std::swap(mode,g.mode);std::swap(bc,g.count);}
};
struct PathGuide: Guide{
 double nu;
  bool jumpguide=false;
  struct Entry {vector<int> actions;vector<double> prefix;};
  unordered_map<uint64_t,Entry> memo;
  array<uint64_t,24> tern{};
  void initMemo(){assert(L==2);tern[0]=1;for(int i=1;i<24;++i)tern[i]=3*tern[i-1];memo.reserve(150000);}
  uint64_t key()const{uint64_t k=0;for(int i=0;i<24;++i)k+=(e[i]+1)*tern[i];return k;}
  int deltaD(int i){
    auto &p=pe[i/2];auto &aff=affected[i/2];
    for(int j=0;j<4;++j)e[p[j]]+=dsign(i,j);
    int out=0;
    for(int a:aff)if(a>=0)out+=int(can(a))-int(pos[a]>=0);else break;
    for(int j=0;j<4;++j)e[p[j]]-=dsign(i,j);
    return out;
  }
  const Entry& rateTable(){
    auto [j,fresh]=memo.try_emplace(key());
    if(fresh){
      auto &z=j->second;z.actions=act;
      sort(z.actions.begin(),z.actions.end());double r=0;
      for(int a:z.actions){r+=rates[bin(a)]*exp(nu*deltaD(a));z.prefix.push_back(r);}
    }
    return j->second;
  }
 PathGuide(int l,uint64_t seed,double a,double v):Guide(l,seed,a),nu(v){}
 int event(int i=-1){
  if(i<0)do{i=act[rnd()%act.size()];}while(uni()*rmax>rates[bin(i)]);
  auto p=pe[i/2];auto &aff=affected[i/2];
  for(int a:aff)if(a>=0){if(pos[a]>=0)--count[bin(a)];}else break;
  double vn=1/sqrt(double(V));
  for(int j=0;j<4;++j){int l=p[j],d=dsign(i,j);E2+=2*d*e[l]+1;e[l]+=d;int pol=l%3;if(!pol)continue;int x=(l/3)/(L*L);mode[pol-1]+=vn*phase[x]*double(d);mode[pol+1]+=vn*phase[2*x%L]*double(d);}
  for(int a:aff)if(a>=0){bool b=can(a);set(a,b);if(b)++count[bin(a)];}else break;
  return (i/2)%3;
 }
 double advancePath(double dt,double mu,double offset,array<int,3>&nj){
  double t=0,I=0;int start=act.size();
  while(t<dt){
    const Entry* cache = jumpguide?&rateTable():nullptr;
    double r=cache?(cache->prefix.empty()?0.:cache->prefix.back()):exitrate(),tn=r?t-log(uni())/r:1e100;
    I+=(min(dt,tn)-t)*(r-mu*E2+offset);
    if(tn>=dt)break;
    t=tn;int a=-1;
    if(cache){auto j=upper_bound(cache->prefix.begin(),cache->prefix.end(),uni()*r)-cache->prefix.begin();a=cache->actions[j];}
    ++nj[event(a)];
  }
  return I+(jumpguide?0:nu*(int(act.size())-start));
 }
};
int main(int argc,char**argv){
 if(argc!=11&&argc!=12){cerr<<"L n total burn mu alpha nu seed steps_per_s tail_s_units\n";return 1;}
 int L=atoi(argv[1]),n=atoi(argv[2]);double total=atof(argv[3]),burn=atof(argv[4]),mu=atof(argv[5]),alpha=atof(argv[6]),nu=atof(argv[7]);uint64_t seed=stoull(argv[8]);int m=atoi(argv[9]), h=atoi(argv[10]);
 assert(L>=2&&n>0&&seed&&m>1&&h>0);
 const double q=2*sin(acos(-1.)/L),s=.3,dt=s/(q*m);
 const int lag=(4+h)*m,mod=lag+1,nb=lround(burn/dt),nt=lround(total/dt);
 assert(nb+lag<nt);
 PathGuide g(L,seed,alpha,nu);g.jumpguide=argc==12;if(g.jumpguide)g.initMemo();Ice eq(L,seed+427); vector<PathWalker> pop(n),next(n);vector<int> perm(n);
 for(int k=0;k<10000;++k)eq.worm();
 for(int i=0;i<n;++i){
   for(int k=0;k<24;++k)eq.worm();
   g.e=eq.e;g.init();g.verifyGuide();
   pop[i]={g.e,g.act,g.pos,g.E2,g.mode,g.count,vector<Tagged>(mod),i};perm[i]=i;
 }
 vector<double> ll(n),cw(n);array<CM,4> corr{};CM first{};
 double es=0,ess=0,desc=0,descMax=0;int ns=0;
 for(int k=0;k<nt;++k){
    double peak=-1e99;int ring=k%mod;
    for(int i=0;i<n;++i){
      pop[i].swap(g);array<int,3> nj{};ll[i]=g.advancePath(dt,mu,-1.4*g.V,nj);
      if(i==0&&k%50==0)g.verifyGuide();
      pop[i].swap(g);peak=max(peak,ll[i]);pop[i].history[ring]={pop[i].mode,nj,i};if(k==nb)pop[i].ancestor=i;
    }
    // Random order before systematic resampling avoids a fixed arbitrary population ordering.
    for(int i=0;i<n-1;++i)std::swap(perm[i],perm[i+g.rnd()%(n-i)]);
    double W=0,W2=0;
    for(int i=0;i<n;++i){double w=exp(ll[perm[i]]-peak);W+=w;W2+=w*w;cw[i]=W;}
    int p=0;double z=g.uni();
    for(int i=0;i<n;++i){double x=(i+z)*W/n;while(p<n-1&&cw[p]<x)++p;next[i]=pop[perm[p]];}
    if(k>=nb+lag){
      ++ns;ess+=W*W/W2/n;es+=-(log(W/n)+peak)/dt/g.V-1.4;
      vector<int> ids(n);
      for(auto &w:next){
        const int base=(ring+1)%mod;
        auto v=w.history[base];++ids[v.id];
        for(int j=0;j<4;++j){
          auto u=w.history[(base+(j?j+1:0)*m)%mod].e;
          corr[j][0]+=real(conj(v.e[0])*u[0])/n;corr[j][1]+=real(conj(v.e[1])*u[1])/n;
          corr[j][2]+=.5*real(conj(v.e[0])*u[1]+conj(v.e[1])*u[0])/n;
        }
        // Sum all jumps between base and t=2s/q. Relative endpoint projection
        // is at least h*s/q for every such insertion.
        for(int j=1;j<=2*m;++j){
          auto z=w.history[(base+j)%mod].n;
          first[0]+=z[0]/(4.*m*g.V*dt*n);first[1]+=z[1]/(4.*m*g.V*dt*n);
        }
      }
      double c=0,ma=0;for(int a:ids){double w=double(a)/n;c+=w*w;ma=max(ma,w);}
      desc+=1/c;descMax+=ma;
    }
    pop.swap(next);
 }
 vector<char>a(n);for(auto &w:pop)a[w.ancestor]=1;
 cout<<setprecision(10)<<"L "<<L<<" N "<<n<<" total "<<total<<" burn "<<burn<<" dt "<<dt<<" q "<<q<<" mu "<<mu<<" alpha "<<alpha<<" nu "<<nu<<" jumpguide "<<g.jumpguide<<" seed "<<seed<<" tail "<<h*s/q<<" E/V "<<es/ns<<" ESS/N "<<ess/ns<<" long_anc "<<count(a.begin(),a.end(),1)<<" win_anc_ESS "<<desc/ns<<" win_maxshare "<<descMax/ns<<" windows "<<ns;
 auto out=[&](const char* label,const CM& v){cout<<" "<<label;for(auto t:v)cout<<" "<<t/ns;};
 for(int j=0;j<4;++j)out(j==0?"C0":j==1?"C2":j==2?"C3":"C4",corr[j]);
 CM F{};for(int j=0;j<3;++j)F[j]=(corr[1][j]-2*corr[2][j]+corr[3][j])/q;
 out("M",first);out("F",F);cout<<"\n";
}

