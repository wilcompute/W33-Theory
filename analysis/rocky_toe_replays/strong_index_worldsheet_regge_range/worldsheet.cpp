// Whole imaginary-time plaquette Gibbs update using auxiliary Poisson null marks.
#define main spin1_rk_aux_main
#include "spin1_qlm.cpp"
#undef main
#include <random>
using V5=array<double,5>;
using Local=array<int,4>;
using Mode=array<complex<double>,6>;
struct Mark{double t;int a;}; // a=-1 is auxiliary/selected-plaquette mark
struct HT:Ice{
 double T,mu,alpha;const double null_rate=2.;
 vector<vector<Mark>> stream;
 vector<vector<pair<int,Local>>> nbr;
 vector<Mode> change;
 vector<int> p;
 std::mt19937_64 rng;
 int acc=0,att=0,center=0,span=0,changedStart=0;
 HT(int L,uint64_t seed,double t,double mu_,double a):Ice(L,seed),T(t),mu(mu_),alpha(a),stream(pe.size()),nbr(pe.size()),change(2*pe.size()),p(pe.size()),rng(seed+257){
  for(int i=0;i<(int)p.size();++i){
   p[i]=i;
   for(int a:affected[i])if(a>=0&&a/2!=i){
     Local d{};
     for(int k=0;k<4;++k)for(int j=0;j<4;++j)if(pe[i][k]==pe[a/2][j])d[k]=dsign(a,j);
     nbr[i].push_back({a,d});
   }
  }
  const double v=1/sqrt(double(V));
  for(int a=0;a<int(change.size());++a)for(int j=0;j<4;++j){
   int u=pe[a/2][j]/3,l=pe[a/2][j]%3;int ijk[]={u/(L*L),(u/L)%L,u%L};
   for(int dir=0;dir<3;++dir)if(dir!=l){int ch=(l-dir+3)%3-1;change[a][2*dir+ch]+=phase[ijk[dir]]*(v*dsign(a,j));}
  }
 }
 int sq(const Local&b,int k) const {int z=0;for(int j=0;j<4;++j){int n=b[j]+dsign(0,j)*(k-2);if(abs(n)>1)return -1;z+=n*n;}return z;}
 V5 diag(const Local&b,double u)const{V5 r{};for(int k=0;k<5;++k){int z=sq(b,k);if(z>=0)r[k]=exp(-u*z);}return r;}
 int sample(const V5 &w){double s=0;for(double x:w)s+=x;assert(s>0&&isfinite(s));double x=s*uni();for(int k=0;k<5;++k){x-=w[k];if(x<0)return k;}for(int k=4;k>=0;--k)if(w[k]>0)return k;abort();}
 void initialize(bool hot){
    if(hot)for(int k=0;k<12000;++k)worm();
    // A fully valid (initially zero-event) trajectory. Whole-path heat baths equilibrate.
    verify();
 }
 void update(int i){
   struct Item{double t;Local d;bool free;int orig;};
   vector<Item> m; const auto &old=stream[i];
   // Merge all marks neighboring the four links, plus old real and new null marks.
   for(auto z:old)m.push_back({z.t,Local{},true,z.a%2?-1:1});
   std::poisson_distribution<int> pois(null_rate*T);
   for(int k=pois(rng);k>0;--k)m.push_back({T*uni(),Local{},true,0});
   for(auto [a,d]:nbr[i])for(auto z:stream[a/2])if(z.a==a)m.push_back({z.t,d,false,0});
   sort(m.begin(),m.end(),[](auto a,auto b){return a.t<b.t;});
   Local b{};for(int j=0;j<4;++j)b[j]=e[pe[i][j]];
   double last=0.;V5 w=diag(b,alpha);
   vector<V5> before;before.reserve(m.size());
   for(auto z:m){
     V5 q=diag(b,mu*(z.t-last));last=z.t;
     for(int k=0;k<5;++k)w[k]*=q[k];
     before.push_back(w);
     if(z.free){
       V5 v{};
       for(int j=0;j<4;++j)b[j]+=dsign(0,j)*z.orig;
       for(int k=0;k<5;++k){
         if(sq(b,k)<0)continue;
         for(int d=-1;d<=1;++d){int prior=k+z.orig-d;if(prior>=0&&prior<5)v[k]+=(d==0?null_rate:1.)*w[prior];}
       }
       w=v;
     }else{
       for(int j=0;j<4;++j)b[j]+=z.d[j];
       for(int k=0;k<5;++k)if(sq(b,k)<0)w[k]=0.;
     }
     double norm=0;for(auto f:w)norm+=f;assert(norm>0);
     for(auto &f:w)f/=norm;
   }
   V5 wx=diag(b,mu*(T-last)+alpha);for(int k=0;k<5;++k)w[k]*=wx[k];
   int fin=sample(w),after=fin;
   vector<Mark> out;
   for(int j=int(m.size())-1;j>=0;--j)if(m[j].free){
     V5 p{};
     for(int k=0;k<5;++k){int d=abs(after-k+m[j].orig);if(d==0)p[k]=null_rate*before[j][k];if(d==1)p[k]=before[j][k];}
     int prev=sample(p);
     int d=after-prev+m[j].orig;
     if(d)out.push_back({m[j].t,2*i+(d<0)});
     after=prev;
   }
   reverse(out.begin(),out.end());
   int kin_new=after-2,kin_old=0;
   for(auto z:out)if(z.t<T/2)kin_new+=(z.a%2?-1:1);
   for(auto z:old)if(z.t<T/2)kin_old+=(z.a%2?-1:1);
   ++att;center+=kin_new!=kin_old;changedStart+=after!=2;span+=(after!=2&&fin!=2);
   bool same=after==2&&out.size()==old.size();
   if(same)for(int j=0;j<int(out.size());++j)same=same&&out[j].a==old[j].a&&out[j].t==old[j].t;
   acc+=!same;
   for(int j=0;j<4;++j){e[pe[i][j]]+=dsign(0,j)*(after-2);assert(abs(e[pe[i][j]])<=1);}
   stream[i].swap(out);
 }
 void sweep(){shuffle(p.begin(),p.end(),rng);for(int i:p)update(i);}
 vector<Mark> collect()const{vector<Mark> a;for(auto &l:stream)a.insert(a.end(),l.begin(),l.end());sort(a.begin(),a.end(),[](auto a,auto b){return a.t<b.t;});return a;}
 void validate(){vector<int> old=e;verify();for(auto z:collect()){assert(can(z.a));for(int j=0;j<4;++j)e[pe[z.a/2][j]]+=dsign(z.a,j);}verify();e.swap(old);}
 Mode get_mode()const{
   Mode w{};double v=1/sqrt(double(V));
   for(int u=0;u<V;++u){int ijk[]={u/(L*L),(u/L)%L,u%L};for(int l=0;l<3;++l)for(int dir=0;dir<3;++dir)if(dir!=l){int ch=(l-dir+3)%3-1;w[2*dir+ch]+=phase[ijk[dir]]*(v*e[3*u+l]);}}
   return w;
 }
 array<double,17> observe(double q,double s,double h){
   auto a=collect();array<double,17> z{};auto w=get_mode();
   const int nc=getenv("WORLD_CENTERS")?7:1;
   vector<pair<double,int>> times;
   for(int k=0;k<nc;++k){
     double c=T/2+(k-(nc-1)/2)*(.3/q);
     times.emplace_back(c,19*k+18);
     for(int j=0;j<3;++j)for(int m=0;m<3;++m){
       double t=((2+m)*s+j*h)/q;times.push_back({c-t/2,19*k+2*(3*j+m)});times.push_back({c+t/2,19*k+2*(3*j+m)+1});
     }
   }
   sort(times.begin(),times.end());
   assert(times.front().first>0&&times.back().first<T);
   vector<Mode> obs(19*nc);size_t at=0;
   for(auto [t,i]:times){while(at<a.size()&&a[at].t<t){for(int j=0;j<6;++j)w[j]+=change[a[at].a][j];++at;}obs[i]=w;}
   for(int k=0;k<nc;++k){
     for(int j=0;j<3;++j)for(int m=0;m<3;++m)for(int d=0;d<3;++d){
       auto &l=obs[19*k+2*(3*j+m)],&r=obs[19*k+2*(3*j+m)+1];double f=(m==1?-2.:1.)/(q*3.*nc);
       z[3*j]+=f*real(conj(l[2*d])*r[2*d]);z[3*j+1]+=f*real(conj(l[2*d+1])*r[2*d+1]);
       z[3*j+2]+=f*.5*real(conj(l[2*d])*r[2*d+1]+conj(l[2*d+1])*r[2*d]);
       if(j==0)z[10+m]+=(real(conj(l[2*d])*r[2*d])+real(conj(l[2*d+1])*r[2*d+1]))/(6.*nc);
     }
     for(auto v:obs[19*k+18])z[9]+=norm(v)/(6.*nc);
   }
   double lo=T/2-s/q,hi=T/2+s/q;int nj=0;for(auto v:a)nj+=v.t>lo&&v.t<hi;
   z[13]=nj/(6.*V*(hi-lo)); // each p contributes to two axial transverse channels
   z[14]=a.size()/(T*V); // jumps/site/time
   for(auto v:e)z[15]+=v*v/double(V); // endpoint
   z[16]=norm(obs[18][0]);
   return z;
 }
};
#ifndef WORLDSHEET_LIBRARY
int main(int argc,char**argv){
 if(argc!=9){cerr<<"L warm draws stride blocks tail_scaled alpha seed\n";return 1;}
 int l=atoi(argv[1]),warm=atoi(argv[2]),draws=atoi(argv[3]),stride=atoi(argv[4]),blk=atoi(argv[5]);
 double tail=atof(argv[6]),alpha=atof(argv[7]);auto seed=stoull(argv[8]);assert(draws%blk==0&&seed);
 const double q=2*sin(acos(-1.)/l),s=.3,h=.5,T=(4*s+2*h+2*tail)/q;
 HT g(l,seed,T,.02,alpha);g.initialize(seed%2==0);
 for(int k=0;k<warm;++k){g.sweep();if(k%100==0)g.validate();}
 g.att=g.acc=g.center=g.span=g.changedStart=0;
 vector<array<double,17>> z(blk);
 for(int k=0;k<draws;++k){for(int j=0;j<stride;++j)g.sweep();if(k%100==0)g.validate();
    auto obs=g.observe(q,s,h);for(int j=0;j<17;++j)z[k/(draws/blk)][j]+=obs[j]/(draws/blk);
 }
 cout<<setprecision(10)<<"L "<<l<<" seed "<<seed<<" q "<<q<<" T "<<T<<" centers "<<(getenv("WORLD_CENTERS")?7:1)<<" alpha "<<alpha<<" attempts "<<g.att<<" changed "<<double(g.acc)/g.att<<" center_changed "<<double(g.center)/g.att<<" initial_changed "<<double(g.changedStart)/g.att<<" both_ends_changed "<<double(g.span)/g.att<<" draws "<<draws<<" warm "<<warm<<" stride "<<stride<<" blocks "<<blk<<"\n";
 for(int j=0;j<blk;++j){cout<<"B "<<j;for(double s:z[j])cout<<" "<<s;cout<<"\n";}
}
#endif

