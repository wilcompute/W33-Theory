#include <initializer_list>
#include <cstdint>
#include <cassert>
// Fixed point bounds, scaled by 4 for each nonterminal gap.
extern "C" void far_sum(const int64_t *G,int K,int64_t *out){
 for(int h=1;h<=K;h++)for(int k=1;k<=K;k++)for(int sign:{1,-1}){
   int64_t l[256]={100000000000000000LL},u[256]={100000000000000000LL};
   for(int s=1;s<=255;s++){
     if(s==15||s==240)continue;
     int64_t a=0,b=0;
     for(int t=s;t;t&=t-1){int i=s^(t&-t);a+=l[i];b+=u[i];}
     if(s==255){*out++=a;*out++=b;break;}
     auto d=G[s]*h*h+G[256+s]*k*k+sign*G[512+s]*h*k;
     assert(d>=38);
     l[s]=4*a/d;u[s]=(4*b+d-1)/d;
     assert(u[s]<=u[0]);
   }
 }
}
