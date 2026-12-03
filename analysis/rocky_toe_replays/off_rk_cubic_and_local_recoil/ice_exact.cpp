#define main ice_large_main
#include "ice_rk.cpp"
#undef main
#include <unordered_map>
int main(){
 Ice g(2,1);
 vector<unsigned> states; unordered_map<unsigned,int> ix;
 unsigned axis[3]={},out[8]={},in[8]={};
 for(int v=0;v<8;++v)for(int d=0;d<3;++d){
     axis[d]|=1u<<g.edge[v][d];out[v]|=1u<<g.edge[v][d];in[v]|=1u<<g.edge[v][d+3];
 }
 auto counts=[](unsigned a){return __builtin_popcount(a);};
 for(unsigned s=0;s<1u<<24;++s){
     if(counts(axis[0]&s)!=4||counts(axis[1]&s)!=4||counts(axis[2]&s)!=4)continue;
     bool valid=true;
     for(int v=0;v<8;++v) if(counts(s&out[v])!=counts(s&in[v])){valid=false;break;}
     if(valid){ix[s]=states.size();states.push_back(s);}
 }
 for(unsigned s:states){
     int f=0;for(int v=0;v<8;++v)f+=(g.x[v]==0?1:-1)*((s>>(3*v+1))&1?1:-1);
     cout<<f;
     for(const auto& p:g.pe){
       unsigned pp=(1u<<p[0])|(1u<<p[1]),mm=(1u<<p[2])|(1u<<p[3]),all=pp|mm;
       if((s&all)==pp||(s&all)==mm)cout<<" "<<ix.at(s^all);
     }
     cout<<"\n";
 }
}

