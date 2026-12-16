// Dyadic intervals, denominator 2^64. Assumes no fast-math or floating point.
// Compile with -ftrapv as an extra guard. Every signed division is outward.
#include <algorithm>
#include <cassert>
#include <cstdint>
using I=__int128_t;
constexpr I one=I(1)<<64;
struct Range {I lo,hi;};
inline I down(I a,I b) {
    assert(b>0);
    return a/b-(a%b<0);
}
inline Range divout(Range x,I b) {return {down(x.lo,b),-down(-x.hi,b)};}
inline Range neg(Range x){return {-x.hi,-x.lo};}
inline void add(Range& x,Range y){x.lo+=y.lo;x.hi+=y.hi;}
inline Range times(Range x,Range y) {
    // Both factors explicitly checked to lie in [-1/2,1/2].
    I a=x.lo*y.lo,b=x.lo*y.hi,c=x.hi*y.lo,d=x.hi*y.hi;
    return divout({std::min({a,b,c,d}),std::max({a,b,c,d})},one);
}
extern "C" void certify(const int64_t *G,const int64_t *X,const int64_t *factor,
                        int n,int64_t *result){
    assert(n>=1 && n<1000000);
    int idx[64]={},prev[64]={};
    for(int s=1;s<=63;++s){idx[s]=__builtin_ctz(s);prev[s]=s&(s-1);}
    for(int j=0;j<36;++j)assert(G[j]>=-1620 && G[j]<=1620);
    Range sum={};
    for(int k=0;k<n;k++,X+=6){
        I den=1;
        int sign=-1;
        int64_t gap[64]={},q[6][6];
        for(int i=0;i<6;i++){
            assert(X[i] && X[i]>=-24 && X[i]<=24);
            den*=X[i]*X[i];
            if(X[i]%2)sign=-sign;
            for(int j=i;j<6;j++)q[i][j]=X[i]*X[j]*G[6*i+j];
        }
        Range psi[64]={},en[64]={};
        psi[0]={one,one};
        int list[64],count=0;
        for(int s=1;s<=63;++s){
            int i=idx[s];
            int64_t b=gap[prev[s]]+q[i][i];
            Range u=psi[prev[s]];
            for(int t=prev[s];t;t=prev[t]){
                b+=2*q[i][idx[t]];
                add(u,psi[s^(t^prev[t])]);
            }
            gap[s]=b;
            if(!b){
                en[s]=u;
                list[count++]=s;
            } else {
                assert(b>=30);
                u=neg(u);
                for(int j=0;j<count;++j){
                    int t=list[j];
                    if((t&s)==t)add(u,times(en[t],psi[s^t]));
                }
                u=divout(u,b);
                psi[s]=u;
            }
            assert(u.lo<=u.hi && u.lo>=-one/2 && u.hi<=one/2);
        }
        assert(!gap[63] && factor[k]>=0 && factor[k]<=100000);
        Range u=sign>0?en[63]:neg(en[63]);
        add(sum,divout({u.lo*factor[k],u.hi*factor[k]},den));
    }
    assert(sum.lo>=INT64_MIN && sum.hi<=INT64_MAX);
    result[0]=int64_t(sum.lo);result[1]=int64_t(sum.hi);
}
