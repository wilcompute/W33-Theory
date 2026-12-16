#include <cmath>
#include <cassert>
#include <algorithm>
// Each signed link label is +/- (edge id + 1).
extern "C" double evaluate(int n,int *x,int *G){
    int g[8][8],gap[256]={},closed[256],nc=0;
    double psi[256]={1},energy[256]={};
    for(int i=0;i<n;i++)for(int j=i;j<n;j++)
        g[i][j]=G[(abs(x[i])-1)*160+abs(x[j])-1]*(x[i]*x[j]>0?1:-1);
    for(int s=1;s<(1<<n);s++){
        int i=__builtin_ctz(s),p=s&(s-1),b=gap[p]+g[i][i];
        double v=psi[p];
        for(int t=p;t;t&=t-1){
            b+=2*g[i][__builtin_ctz(t)];
            v+=psi[s^(t&-t)];
        }
        gap[s]=b;
        if(!b){energy[s]=v;closed[nc++]=s;}
        else{
            assert(b>0);
            for(int j=0;j<nc;j++){
                int t=closed[j];
                if((s&t)==t)v-=energy[t]*psi[s^t];
            }
            psi[s]=-v/b;
        }
    }
    assert(gap[(1<<n)-1]==0);
    int f=1;
    for(int i=0;i<n;i++){
        int k=1;
        for(int j=0;j<i;j++)k+=x[i]==x[j];
        f*=k;
    }
    return (n%2?2:-2)*energy[(1<<n)-1]/f;
}
extern "C" void sumwords(int *G,int *base,int size,int *kept,double *ans){
    int x[8];
    std::copy(base,base+size,x);
    ans[size]+=evaluate(size,x,G);
    if(size>6)return;
    for(int j=0;j<157;j++){
        x[size]=kept[j];x[size+1]=-kept[j];
        ans[size+2]+=evaluate(size+2,x,G);
        if(size>4)continue;
        for(int k=j;k<157;k++){
            x[size+2]=kept[k];x[size+3]=-kept[k];
            ans[size+4]+=evaluate(size+4,x,G);
        }
    }
}
