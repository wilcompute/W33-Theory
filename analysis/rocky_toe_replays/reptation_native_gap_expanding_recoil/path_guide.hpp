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
