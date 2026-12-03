#define main spin1_sample_main
#include "spin1_qlm.cpp"
#undef main
int main(int argc,char**argv){
 int L=2;Ice g(L,1);
 uint64_t z=0;array<uint64_t,24> pw{};uint64_t p=1;
 for(auto &q:pw){q=p;z+=p;p*=3;}
 int W=argc>1?atoi(argv[1]):0;
 if(W<=2){assert(W>=0);if(W>=1)z+=pw[0]+pw[12];if(W>=2)z+=pw[6]+pw[18];}
 else { // 11,12,13: fixed +1,-1 source pair separated along 1,2,3 axes.
   assert(W>=11&&W<=13);int u=0;
   for(int d=0;d<W-10;++d){z+=pw[3*u+d];u=g.dest[u][d];}
 }
 vector<uint64_t> states={z};unordered_map<uint64_t,uint32_t> ix={{z,0}};
 vector<int64_t> offsets;
 for(int k=0;k<(int)g.pos.size();++k){
   int64_t delta=0;for(int j=0;j<4;++j)delta+=g.dsign(k,j)*int64_t(pw[g.pe[k/2][j]]);
   offsets.push_back(delta);
 }
 auto decode=[&](uint64_t z){for(auto &s:g.e){s=int(z%3)-1;z/=3;}};
 for(size_t i=0;i<states.size();++i){
   uint64_t u=states[i];decode(u);
   for(int k=0;k<(int)g.pos.size();++k)if(g.can(k)){
      uint64_t v=int64_t(u)+offsets[k];
      if(!ix.count(v)){ix[v]=states.size();states.push_back(v);}
   }
 }
 cerr<<"reachable component "<<states.size()<<"\n";
 for(auto u:states){
   decode(u);int a=0,b=0,E=0;
   for(int v=0;v<8;++v){int sg=(v<4)?1:-1;a+=sg*g.e[3*v+1];b+=sg*g.e[3*v+2];}
   for(int s:g.e)E+=s*s;
   cout<<a<<" "<<b<<" "<<E;
   for(int k=0;k<(int)g.pos.size();++k)if(g.can(k))cout<<" "<<ix.at(int64_t(u)+offsets[k]);
   cout<<"\n";
 }
}
