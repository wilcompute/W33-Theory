#include <cstdint>
#include <cassert>
// Integer path sums for eight labels with no proper closure.
extern "C" void calc(int n,int64_t *G,int64_t *X,int64_t *Y){
 for(int m=0;m<n;m++,X+=8){
   int64_t l[256]={100000000000000000LL},u[256]={100000000000000000LL},d[256]={};
   for(int s=1;s<=255;s++){
     int i=__builtin_ctz(s),p=s&(s-1);
     int64_t a=l[p],b=u[p],g=d[p]+G[8*i+i]*X[i]*X[i];
     for(int t=p;t;t&=t-1){
       int j=__builtin_ctz(t);g+=2*G[8*i+j]*X[i]*X[j];
       a+=l[s^(1<<j)];b+=u[s^(1<<j)];
     }
     d[s]=g;
     if(s==255){assert(!g);*Y++=a;*Y++=b;break;}
     assert(g>=46);l[s]=4*a/g;u[s]=(4*b+g-1)/g;
   }
 }
}
