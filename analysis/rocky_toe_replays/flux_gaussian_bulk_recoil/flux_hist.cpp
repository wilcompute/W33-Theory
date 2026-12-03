// Reversible random-return worms across all winding sectors in the uniform hard-loop measure.
#define main base_sampler_main
#include "spin1_qlm.cpp"
#undef main
#include <map>
struct Flux : Ice {
 array<int,3> W{};
 Flux(int L,uint64_t seed):Ice(L,seed){}
 void step(){
   int a=rnd()%V,u=a;array<int,3>dW{};
   do {
     int d=rnd()%6,l=edge[u][d],s=d<3?1:-1,n=e[l]+s;
     if(abs(n)>1)continue;
     e[l]=n;u=dest[u][d];dW[d%3]+=s;
   }while(u!=a);
   for(int j=0;j<3;++j){assert(dW[j]%L==0);W[j]+=dW[j]/L;}
 }
 void check() {
   for(int u=0;u<V;++u){
      int d=0;
      for(int j=0;j<3;++j){d+=e[edge[u][j]]-e[edge[u][j+3]];assert(abs(e[edge[u][j]])<=1);}
      assert(d==0);
   }
   for(int j=0;j<3;++j)for(int a=0;a<L;++a){
      int f=0;for(int u=0;u<V;++u){int index=j==0?u/(L*L):(j==1?u/L%L:u%L);if(index==a)f+=e[3*u+j];}
      assert(f==W[j]);
   }
 }
};
int main(int argc,char**argv){
 if(argc!=4)return 2;
 int L=atoi(argv[1]),N=atoi(argv[2]);uint64_t seed=stoull(argv[3]);Flux f(L,seed);
 map<int,int> hist; double c2=0,c4=0;
 for(int k=-N/10;k<N;++k){
  f.step();
  if(k%1000==0)f.check();
  if(k<0)continue;
  for(int w:f.W){++hist[w];c2+=w*w;c4+=w*w*w*w;}
 }
 cout<<setprecision(8)<<"L "<<L<<" seed "<<seed<<" worms "<<N<<" var/L "<<c2/(3*N*L)<<" fourth/var^2 "<<(3*N)*c4/(c2*c2);
 for(auto [w,n]:hist)cout<<" "<<w<<":"<<n;
 cout<<"\n";
}
