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
  void advance(){
    int i;
    do{i=act[rnd()%act.size()];}while(uni()*rmax>rates[bin(i)]);
    auto p=pe[i/2]; auto &aff=affected[i/2];
    for(int a:aff)if(a>=0){if(pos[a]>=0)--count[bin(a)];}else break;
    double vn=1/sqrt(double(V));
    for(int j=0;j<4;++j){int l=p[j],d=dsign(i,j);E2+=2*d*e[l]+1;e[l]+=d;int pol=l%3;if(!pol)continue;int x=(l/3)/(L*L);mode[pol-1]+=vn*phase[x]*double(d);mode[pol+1]+=vn*phase[2*x%L]*double(d);}
    for(int a:aff)if(a>=0){bool b=can(a);set(a,b);if(b)++count[bin(a)];}else break;
  }
  double propagate(double dt,double mu,double offset) {
    double t=0,I=0;
    while(t<dt){
      double r=exitrate(),tn=r?t-log(uni())/r:1e100;
      I+=(min(dt,tn)-t)*(r-mu*E2+offset);
      if(tn>=dt)break;
      t=tn;advance();
    }
    return I;
  }
};
using O=array<double,6>;
struct Walker {
  vector<int> e,act,pos;int E;
  Obs mode;array<int,5> count;
  vector<O> history;uint32_t ancestor;
  void swap(Guide& g){e.swap(g.e);act.swap(g.act);pos.swap(g.pos);std::swap(E,g.E2);std::swap(mode,g.mode);std::swap(count,g.count);}
};
int main(int argc,char**argv){
 if(argc!=10){cerr<<"L n beta burn dt mu alpha seed lag\n";return 1;}
 int L=atoi(argv[1]),n=atoi(argv[2]);double beta=atof(argv[3]),burn=atof(argv[4]),dt=atof(argv[5]),mu=atof(argv[6]),alpha=atof(argv[7]);uint64_t seed=stoull(argv[8]);int lag=atoi(argv[9]);
 Guide g(L,seed,alpha); Ice eq(L,seed+427); vector<Walker> pop(n),next(n);
 for(int k=0;k<10000;++k)eq.worm();
 for(int i=0;i<n;++i){
   for(int k=0;k<24;++k)eq.worm();
   g.e=eq.e;g.init();g.verifyGuide();
   pop[i]={g.e,g.act,g.pos,g.E2,g.mode,g.count,vector<O>(lag+1),uint32_t(i)};
 }
 int nt=lround(beta/dt),nb=lround(burn/dt); vector<double> ll(n),cw(n);
 O sm{},sp{},sf{};double es=0,ess=0,aParents=0;int ns=0;
 auto obs=[&](const Walker&w){return O{norm(w.mode[0]),norm(w.mode[1]),norm(w.mode[2]),norm(w.mode[3]),real(conj(w.mode[0])*w.mode[1]),double(w.E)/g.V};};
 for(int k=0;k<nt;++k){
    double peak=-1e99;int ring=k%(lag+1);
    for(int i=0;i<n;++i){pop[i].swap(g);ll[i]=g.propagate(dt,mu,-1.4*g.V);if(i==0&&k%20==0)g.verifyGuide();pop[i].swap(g);peak=max(peak,ll[i]);pop[i].history[ring]=obs(pop[i]);if(k==nb)pop[i].ancestor=i;}
    double W=0,W2=0;
    for(int i=0;i<n;++i){double w=exp(ll[i]-peak);W+=w;W2+=w*w;cw[i]=W;}
    int p=0; double z=g.uni(); vector<char> selected(n);
    for(int i=0;i<n;++i){double x=(i+z)*W/n;while(p<n-1&&cw[p]<x)++p;next[i]=pop[p];selected[p]=1;}
    if(k>=nb+lag){
      ++ns;ess+=W*W/W2/n;es+=-(log(W/n)+peak)/dt/g.V-1.4;for(int i=0;i<n;++i)aParents+=selected[i]/double(n);
      for(auto &w:next){auto o=w.history[ring],h=w.history[(ring+1)%(lag+1)];for(int j=0;j<6;++j){sm[j]+=o[j]/n;sp[j]+=h[j]/n;}if(lag>=2){auto hh=w.history[(ring+1+lag/2)%(lag+1)];for(int j=0;j<6;++j)sf[j]+=hh[j]/n;}}
    }
    pop.swap(next);
 }
 vector<char>a(n);for(auto &w:pop)a[w.ancestor]=1;
 cout<<setprecision(10)<<"L "<<L<<" N "<<n<<" beta "<<beta<<" burn "<<burn<<" dt "<<dt<<" mu "<<mu<<" alpha "<<alpha<<" seed "<<seed<<" lag "<<lag*dt<<" energy/V "<<es/ns<<" ESS/N "<<ess/ns<<" parents/N "<<aParents/ns<<" long_ancestors "<<count(a.begin(),a.end(),1);
 auto out=[&](const char* label,const O& v){cout<<" "<<label;for(auto t:v)cout<<" "<<t/ns;};out("mixed",sm);out("half",sf);out("forward",sp);cout<<"\n";
}

