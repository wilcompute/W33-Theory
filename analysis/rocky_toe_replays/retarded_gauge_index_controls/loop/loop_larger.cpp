// Jump insertion estimators for a dressed magnetic operator on the worldsheet.
#include "worldsheet_loop.hpp"
using Vec=array<C,6>;
using Pack=array<Vec,3>;
struct Run:HT {
 vector<array<int,8>> dress;
 Run(int l,uint64_t s,double t,double a):HT(l,s,t,.02,a),dress(pe.size()){
   for(size_t z=0;z<pe.size();++z){
     int q=0;bool has[3]={false,false,false};
     for(int k:pe[z])has[k%3]=true;
     int perp=0;while(has[perp])++perp;
     for(auto r:{pe[z][0]/3,pe[z][1]/3,pe[z][2]/3,dest[pe[z][1]/3][pe[z][1]%3]}){
       dress[z][q++]=edge[r][perp];dress[z][q++]=edge[r][3+perp];
     }
     auto p=dress[z];sort(p.begin(),p.end());assert(unique(p.begin(),p.end())==p.end());
     for(int i:p)for(int j:pe[z])assert(i!=j);
   }
   // Exact operator-independence witness on reachable flux states: the xy
   // plaquette at the origin is legal from both the vacuum and one yz flip
   // immediately behind it. Only the latter populates a spectator edge.
   int fixed=0, prep=3*dest[0][4]+2;
   assert(can(2*fixed)&&can(2*prep));
   for(int a:dress[fixed])assert(!e[a]);
   for(int j=0;j<4;j++)e[pe[prep][j]]+=dsign(2*prep,j);
   verify();assert(can(2*fixed));
   int ss=0;for(int a:dress[fixed])ss+=e[a]*e[a];
   assert(ss==(L==2?2:1) && abs(change[2*fixed][0])>1e-5);
   for(int j=0;j<4;j++)e[pe[prep][j]]-=dsign(2*prep,j);
   verify();
 }
 vector<double> probe(double q,double w,int centers){
   auto a=collect();auto E=get_mode();auto ee=e;Vec integ{},B{},D{};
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
       auto m=a[at++];int z=m.a/2,ss=0;
       for(int f:dress[z])ss+=ee[f]*ee[f];
       for(int d=0;d<6;d++){
         integ[d]+=E[d]*(m.t-last);E[d]+=change[m.a][d];
         B[d]+=change[m.a][d]/q;D[d]+=change[m.a][d]*(ss/(8.*q));
       }
       for(int k=0;k<4;k++)ee[pe[z][k]]+=dsign(m.a,k);
       last=m.t;
     }
     for(int d=0;d<6;d++){
       double sg=(2*j-1)/w;
       values[i][0][d]+=sg*(integ[d]+(tm-last)*E[d]);
       values[i][1][d]+=sg*B[d];values[i][2][d]+=sg*D[d];
     }
   }
   vector<double> out(t.size()*6);
   for(int c=0;c<centers;c++)for(int i=0;i<int(t.size());i++){
     const auto &a=values[2*(c*t.size()+i)], &b=values[2*(c*t.size()+i)+1];
     int k=0;for(int j=0;j<3;j++)for(int h=j;h<3;h++,k++)for(int d=0;d<6;d++){
         out[6*i+k]+=.5*real(double(h==0?1:-1)*conj(a[j][d])*b[h][d]+double(j==0?1:-1)*conj(a[h][d])*b[j][d])/(6.*centers);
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
 vector<array<double,24>> z(blk);
 for(int k=0;k<draws;k++){r.sweep();if(k%100==0)r.validate();auto v=r.probe(q,w,5);for(size_t a=0;a<v.size();a++)z[k/(draws/blk)][a]+=v[a]/(draws/blk);}
 cout<<setprecision(12)<<"L "<<l<<" q "<<q<<" seed "<<seed<<" T "<<T<<" width "<<w<<" draws "<<draws<<" warm "<<warm<<" blocks "<<blk<<" centerchange "<<double(r.center)/r.att<<" changed "<<double(r.acc)/r.att<<'\n';
 for(int j=0;j<blk;j++){cout<<"B "<<j;for(auto v:z[j])cout<<" "<<v;cout<<'\n';}
}
