// Direct scalar labeled recurrence from a 6 by 6 Gram matrix.
// Gap and subset arithmetic are integral. No fast-math transformations.
#include <cassert>
#include <cstdint>
extern "C" void eval6(const int64_t *G, const int64_t *X, const int64_t *w,
                      int n, double *out) {
    int prev[64]={},idx[64]={};
    for(int s=1;s<64;++s) {
        prev[s]=s&(s-1);
        idx[s]=__builtin_ctz(s);
    }
    for(int k=0;k<n;k++,X+=6) {
        int64_t gap[64]={},q[6][6];
        double f=w[k];
        for(int i=0;i<6;i++){
            for(int j=i;j<6;j++)q[i][j]=X[i]*X[j]*G[6*i+j];
            f/=(X[i]%2?-1.:1.)*X[i]*X[i];
        }
        double psi[64]={1},en[64]={};
        int list[64],count=0;
        for(int s=1;s<=63;++s){
            int i=idx[s];
            int64_t b=gap[prev[s]]+q[i][i];
            double u=psi[prev[s]];
            for(int t=prev[s];t;t=prev[t]){
                b+=2*q[i][idx[t]];
                u+=psi[s^ (t^prev[t])];
            }
            gap[s]=b;
            if(b==0){
                en[s]=u;
                list[count++]=s;
            } else {
                assert(b>0);
                u=-u;
                for(int j=0;j<count;++j){
                    int t=list[j];
                    if((t&s)==t)u+=en[t]*psi[s^t];
                }
                psi[s]=u/b;
            }
        }
        assert(gap[63]==0);
        out[k]=-f*en[63];
    }
}
