// Jump insertion estimators for a dressed magnetic operator on the worldsheet.
#include "worldsheet_loop.hpp"
using Vec=array<C,6>;
using Pack=array<Vec,5>;
struct Run:HT {
 vector<array<int,8>> dress,far;
 Run(int l,uint64_t s,double t,double a):HT(l,s,t,.02,a),dress(pe.size()),far(pe.size()){
   for(size_t z=0;z<pe.size();++z){
     int q=0;bool has[3]={false,false,false};
     for(int k:pe[z])has[k%3]=true;
     int perp=0;while(has[perp])++perp;
     for(auto r:{pe[z][0]/3,pe[z][1]/3,pe[z][2]/3,dest[pe[z][1]/3][pe[z][1]%3]}){
       dress[z][q]=edge[r][perp];far[z][q++]=edge[dest[r][perp]][perp];
       dress[z][q]=edge[r][3+perp];far[z][q++]=edge[dest[r][3+perp]][3+perp];
     }
     auto p=dress[z];sort(p.begin(),p.end());assert(unique(p.begin(),p.end())==p.end());
     for(int i:p)for(int j:pe[z])assert(i!=j);
     auto a=far[z];sort(a.begin(),a.end());assert(unique(a.begin(),a.end())==a.end());
     for(int i:a){for(int j:pe[z])assert(i!=j);for(int j:p)assert(i!=j);}
   }
   assert(L>=4);
   // Each row comes from the same legal target xy jump in a reachable
   // divergence-free state. Exact column rank proves operator independence.
   int fixed=0; int W[4][4]{};
   auto score=[&](int r){
     assert(can(2*fixed)); verify();
     int sn=0,sf=0,sd=0;
     for(int k=0;k<8;k++){
       sn+=e[dress[fixed][k]]*e[dress[fixed][k]];
       sf+=e[far[fixed][k]]*e[far[fixed][k]];
     }
     for(int k=0;k<8;k+=2){int y=e[dress[fixed][k]]-e[dress[fixed][k+1]];sd+=y*y;}
     W[r][0]=1;W[r][1]=sn;W[r][2]=sf;W[r][3]=sd;
   };
   auto flip=[&](int u,int sig){assert(can(2*u+(sig<0)));for(int k=0;k<4;k++)e[pe[u][k]]+=sig*dsign(2*u,k);};
   const int prep=3*dest[0][4]+2, above=3*dest[dest[0][4]][2]+2,
             below=3*dest[dest[0][4]][5]+2;
   score(0);flip(prep,+1);score(1);flip(prep,-1);
   flip(above,+1);score(2);flip(above,-1);
   flip(prep,+1);flip(below,+1);score(3);flip(below,-1);flip(prep,-1);
   assert(abs(change[2*fixed][0])>1e-5);
   int det=0;
   for(int i=1;i<=3;i++){
      int j=i%3+1,k=j%3+1;
      det+=W[1][i]*(W[2][j]*W[3][k]-W[2][k]*W[3][j]);
   }
   assert(det!=0);verify();
   if(getenv("LOOP_WITNESS")){for(auto &row:W){for(auto x:row)cerr<<x<<" ";cerr<<char(10);}cerr<<"dress rank witness det "<<det<<char(10);}
 }
 vector<double> probe(double q,double w,int centers){
   auto a=collect();auto E=get_mode();auto ee=e;Vec integ{},B{},D{},F{},G{};
   constexpr array<double,4> t={.9,1.35,1.8,2.25};
   struct End{double tm;int i,j;};vector<End> ends;
   for(int c=0;c<centers;c++)for(int i=0;i<int(t.size());i++)for(int lr=0;lr<2;lr++){
      double ct=T/2+(c-(centers-1)/2.)*.36/q+(lr?1:-1)*t[i]/(2*q);
      int j=2*(c*t.size()+i)+lr;ends.push_back({ct-w/2,j,0});ends.push_back({ct+w/2,j,1});
   }
   sort(ends.begin(),ends.end(),[](auto x,auto y){return x.tm<y.tm;});
   assert(ends.front().tm>0&&ends.back().tm<T&&w<t.front()/q);
   vector<Pack> values(ends.size()/2);double last=0.;size_t at=0;
   for(auto [tm,i,j]:ends){
     while(at<a.size()&&a[at].t<tm){
       auto m=a[at++];int z=m.a/2,ss=0,sf=0,sg=0;
       for(int j=0;j<8;j++){ss+=ee[dress[z][j]]*ee[dress[z][j]];sf+=ee[far[z][j]]*ee[far[z][j]];}
       for(int j=0;j<8;j+=2){int x=ee[dress[z][j]]-ee[dress[z][j+1]];sg+=x*x;}
       for(int d=0;d<6;d++){
         integ[d]+=E[d]*(m.t-last);E[d]+=change[m.a][d];
         B[d]+=change[m.a][d]/q;D[d]+=change[m.a][d]*(ss/(8.*q));F[d]+=change[m.a][d]*(sf/(8.*q));G[d]+=change[m.a][d]*(sg/(8.*q));
       }
       for(int k=0;k<4;k++)ee[pe[z][k]]+=dsign(m.a,k);
       last=m.t;
     }
     for(int d=0;d<6;d++){
       double sg=(2*j-1)/w;
       values[i][0][d]+=sg*(integ[d]+(tm-last)*E[d]);
       values[i][1][d]+=sg*B[d];values[i][2][d]+=sg*D[d];values[i][3][d]+=sg*F[d];values[i][4][d]+=sg*G[d];
     }
   }
   vector<double> out(t.size()*15);
   for(int c=0;c<centers;c++)for(int i=0;i<int(t.size());i++){
     const auto &a=values[2*(c*t.size()+i)], &b=values[2*(c*t.size()+i)+1];
     int k=0;for(int j=0;j<5;j++)for(int h=j;h<5;h++,k++)for(int d=0;d<6;d++){
         out[15*i+k]+=.5*real(double(h==0?1:-1)*conj(a[j][d])*b[h][d]+double(j==0?1:-1)*conj(a[h][d])*b[j][d])/(6.*centers);
     }
   }
   return out;
 }
};
int main(int argc,char** argv){
 if(argc!=8){cerr<<"L warm draws blocks tail_scaled width_scaled seed\n";return 2;}
 int l=atoi(argv[1]),warm=atoi(argv[2]),draws=atoi(argv[3]),blk=atoi(argv[4]);auto seed=stoull(argv[7]);
 const double q=2*sin(acos(-1.)/l),w=atof(argv[6])/q,T=(2.25+atof(argv[6])+2*atof(argv[5]))/q;
 assert(draws%blk==0&&seed);
 Run r(l,seed,T,.22701767);r.initialize(seed%2==0);
 for(int k=0;k<warm;k++){r.sweep();if(k%100==0)r.validate();}
 vector<array<double,60>> z(blk);
 for(int k=0;k<draws;k++){r.sweep();if(k%100==0)r.validate();auto v=r.probe(q,w,5);for(size_t a=0;a<v.size();a++)z[k/(draws/blk)][a]+=v[a]/(draws/blk);}
 cout<<setprecision(12)<<"L "<<l<<" q "<<q<<" seed "<<seed<<" T "<<T<<" width "<<w<<" draws "<<draws<<" warm "<<warm<<" blocks "<<blk<<" centerchange "<<double(r.center)/r.att<<" changed "<<double(r.acc)/r.att<<'\n';
 for(int j=0;j<blk;j++){cout<<"B "<<j;for(auto v:z[j])cout<<" "<<v;cout<<'\n';}
}
