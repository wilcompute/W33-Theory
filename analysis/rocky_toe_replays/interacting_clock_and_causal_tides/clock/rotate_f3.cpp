// Exact +1/-1 Floquet mode census on the side-17 characteristic-three torus.
#include <array>
#include <cstdint>
#include <cassert>
#include <iostream>
#include <algorithm>
using V=uint32_t;
constexpr V one=1,two=65536,mask=65535;
V neg(V a){return (a<<16)|(a>>16);}
V add(V a,V b){
    V a1=a&mask,a2=a>>16,b1=b&mask,b2=b>>16,a0=mask^(a1|a2),b0=mask^(b1|b2);
    return ((a1&b0)|(a0&b1)|(a2&b2))|(((a2&b0)|(a0&b2)|(a1&b1))<<16);
}
V shift(V a){
    V out=(a<<1)&0xfffefffe;
    if(a&(1u<<15))out=add(out,mask<<16);
    if(a&(1u<<31))out=add(out,mask);
    return out;
}
V mul(V a,V b){
    V out=0;
    while(b){
        if(b&1)out=add(out,a);
        if(b&two)out=add(out,neg(a));
        b=(b>>1)&0x7fff7fff;
        if(b)a=shift(a);
    }
    return out;
}
V powv(V a,uint64_t k){
    V out=1; for(;k;k>>=1,a=mul(a,a))if(k&1)out=mul(out,a);return out;
}
using Mat= std::array<std::array<V,4>,4>;
Mat mm(Mat a,Mat b){
    Mat r{};for(int i=0;i<4;++i)for(int j=0;j<4;++j)for(int k=0;k<4;++k)
    r[i][j]=add(r[i][j],mul(a[i][k],b[k][j]));
    return r;
}
int rank(Mat a){
    int r=0;
    for(int j=0;j<4;j++){
        int p=r;while(p<4&&!a[p][j])p++;
        if(p==4)continue;
        std::swap(a[p],a[r]);
        for(int i=r+1;i<4;i++) if(a[i][j]) {
            V ai=a[i][j];
            for(int k=j+1;k<4;k++)
                a[i][k]=add(mul(a[r][j],a[i][k]),neg(mul(ai,a[r][k])));
            a[i][j]=0;
        }
        r++;
    }
    return r;
}
int main(){
    constexpr int n=17;
    std::array<V,n> z{},ds{},l{},il{},m{},l3{};
    assert(powv(2,n)==1 && powv(2,n-1)!=1);
    for(int i=0;i<n;i++)z[i]=powv(2,i);
    for(int i=0;i<n;i++){
        ds[i]=add(z[i],two);
        l[i]=mul(ds[i],add(z[(n-i)%n],two));
        il[i]=l[i]?powv(l[i],43046719):0;
        assert(!i||mul(l[i],il[i])==1);
        m[i]=add(1,mul(l[i],l[i]));l3[i]=mul(mul(l[i],l[i]),l[i]);
    }
    int extra[2]={},cnt=0; std::array<int,3> first[2]={};
    for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z0=0;z0<n;z0++)if(x||y||z0){
        std::array<int,3> p={x,y,z0};
        int g=x?0:y?1:2;
        int o[2],oi=0; for(int i=0;i<3;i++)if(i!=g)o[oi++]=i;
        Mat u{}; for(int i=0;i<4;i++)u[i][i]=1;
        for(int a=0;a<3;a++){
            V ma=m[p[a]], L=add(add(add(l[x],l[y]),l[z0]),l3[p[a]]);
            assert(ma && L);
            V e[3]={ma,ma,ma},h[3]={1,1,1};e[a]=1;h[a]=ma;
            Mat stage{};
            for(int i=0;i<2;i++)for(int j=0;j<2;j++){
                V dprod=mul(ds[p[o[i]]],ds[(n-p[o[j]])%n]);
                V ne=add(i==j?e[o[i]]:0,mul(e[g],mul(il[p[g]],dprod)));
                V kb=add(i==j?mul(L,h[o[i]]):0,neg(mul(mul(h[o[i]],h[o[j]]),dprod)));
                stage[i][j+2]=mul(two,ne);
                stage[i+2][j]=kb; // -delta = 1 in F3.
            }
            for(int i=0;i<2;i++)for(int j=0;j<2;j++){
                // For one stage N_eff K_eff = ma L I on the physical quotient.
                assert(add(mul(stage[i][2],stage[2][j]),mul(stage[i][3],stage[3][j]))==
                       (i==j?mul(two,mul(ma,L)):0));
                stage[i][j]=i==j?add(one,neg(mul(ma,L))):0;
                stage[i+2][j+2]=i==j?1:0;
            }
            u=mm(stage,u);
        }
        for(int s=0;s<2;s++){
            auto v=u; for(int i=0;i<4;i++)v[i][i]=add(v[i][i],s?one:two);
            if(rank(v)<4){if(!extra[s])first[s]=p;extra[s]++;}
        }
        cnt++;
    }
    for(int s=0;s<2;s++)
        std::cout<<(s?"-1":"+1")<<" exceptional "<<extra[s]<<"/"<<cnt<<" first "
                 <<first[s][0]<<","<<first[s][1]<<","<<first[s][2]<<"\n";
}
