#define main spin1_old_main
#include "spin1_qlm.cpp"
#undef main
int main(){
 Ice g(2,1); array<int64_t,24> pw{}; int64_t z=0,p=1;
 for(auto &a:pw){a=p; z+=p;p*=3;}
 vector<int64_t> states={z},ofs; unordered_map<int64_t,int> idx={{z,0}};
 for(int k=0;k<(int)g.pos.size();++k){
  int64_t d=0; for(int j=0;j<4;++j)d+=g.dsign(k,j)*pw[g.pe[k/2][j]];
  ofs.push_back(d);
 }
 auto decode=[&](int64_t u){for(auto &a:g.e){a=u%3-1;u/=3;}};
 for(size_t i=0;i<states.size();++i){
  auto u=states[i];decode(u);
  for(int k=0;k<(int)ofs.size();++k)if(g.can(k)){
   auto v=u+ofs[k]; if(idx.emplace(v,states.size()).second)states.push_back(v);
  }
 }
 for(auto u:states){
  decode(u); int t=0,a[2]={0,0};
  for(int e:g.e)t+=e*e;
  for(int i=0;i<8;++i)for(int j=0;j<2;++j)a[j]+=(i<4?1:-1)*g.e[3*i+j+1];
  cout<<a[0]<<' '<<a[1]<<' '<<t;
  for(int k=0;k<(int)ofs.size();++k)if(g.can(k)){
   int vertex=k/6, pol=(k/2)%3, mag=0;
   if(pol<2){
    int j=pol+1,d=3-j;
    for(int b : {vertex,g.dest[vertex][0],g.dest[vertex][j],g.dest[g.dest[vertex][0]][j]}){
     mag+=g.e[3*b+d]*g.e[3*b+d]+g.e[g.edge[b][3+d]]*g.e[g.edge[b][3+d]];
    }
   }
   int sign=((vertex<4)?1:-1)*(k%2?-1:1);
   for(int c=1;c<3;++c){
    int delta=0;
    for(int j=0;j<4;++j){
     int e=g.pe[k/2][j]; if(e%3==c)delta+=(e/3<4?1:-1)*g.dsign(k,j);
    }
    assert(delta==(pol==c-1?-2*sign:0));
   }
   int wy=pol==0?sign*mag:0,wz=pol==1?sign*mag:0;
   cout<<' '<<idx.at(u+ofs[k])<<' '<<wy<<' '<<wz;
  }
  cout<<'\n';
 }
}
