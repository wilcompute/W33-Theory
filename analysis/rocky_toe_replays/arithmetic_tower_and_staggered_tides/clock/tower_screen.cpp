// Rotating compact-clock quadratic map, side 17 or 289, exact F_3 cyclotomic orbit census.
#include <array>
#include <cstdint>
#include <cassert>
#include <iostream>
#include <algorithm>
#include <vector>
#ifndef SIDE
#define SIDE 289
#endif
constexpr int n=SIDE,H=n/17,D=16*H,W=(D+63)/64;
struct V {
    std::array<uint64_t,W> a{},b{};
    explicit operator bool()const{for(int i=0;i<W;i++)if(a[i]||b[i])return true;return false;}
    bool operator==(const V& c)const{return a==c.a&&b==c.b;}
    bool operator!=(const V& c)const{return !(*this==c);}
};
const V zero{};
V neg(V a){return {a.b,a.a};}
void addeq(V& a,const V& b){
    for(int i=0;i<W;i++){
        uint64_t a1=a.a[i],a2=a.b[i],b1=b.a[i],b2=b.b[i],a0=~(a1|a2),b0=~(b1|b2);
        a.a[i]=(a1&b0)|(a0&b1)|(a2&b2);
        a.b[i]=(a2&b0)|(a0&b2)|(a1&b1);
    }
}
V add(V a,const V& b){addeq(a,b);return a;}
V basis(int j,int c=1){V out{};(c==1?out.a:out.b)[j/64]=1ull<<(j%64);return out;}
const V one=basis(0),two=neg(one);
const V phi=[](){V v;for(int j=0;j<D;j+=H)v.a[j/64]|=1ull<<(j%64);return v;}();
void shift(V& a){
    bool over1=(a.a.back()>>((D-1)%64))&1,over2=(a.b.back()>>((D-1)%64))&1;
    for(int i=W-1;i>=0;i--){
        a.a[i]=(a.a[i]<<1)|(i?a.a[i-1]>>63:0);
        a.b[i]=(a.b[i]<<1)|(i?a.b[i-1]>>63:0);
    }
    if constexpr (D%64){a.a.back()&=(1ull<<(D%64))-1; a.b.back()&=(1ull<<(D%64))-1;}
    if(over1)addeq(a,neg(phi));
    if(over2)addeq(a,phi);
}
V mul(V a,const V& b){
    if(!a||!b)return zero;
    if(a==one)return b;
    if(b==one)return a;
    if(a==two)return neg(b);
    if(b==two)return neg(a);
    V out{};
    for(int i=0;i<W;i++){
        int end=i==W-1&&D%64?D%64:64;
        uint64_t c=b.a[i],d=b.b[i];
        for(int k=0;k<end;k++,c>>=1,d>>=1){
            if(c&1)addeq(out,a);
            if(d&1)addeq(out,neg(a));
            if(i*64+k+1<D)shift(a);
        }
    }
    return out;
}
using Mat= std::array<std::array<V,4>,4>;
Mat mm(const Mat& a,const Mat& b){
    Mat r{};for(int i=0;i<4;++i)for(int j=0;j<4;++j)for(int k=0;k<4;++k)
    addeq(r[i][j],mul(a[i][k],b[k][j]));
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
            a[i][j]=zero;
        }
        r++;
    }
    return r;
}
void crosscheck_arithmetic(){
    uint32_t state=71821;
    auto digit=[&](){state=1664525*state+1013904223;return int((state>>8)%3);};
    for(int trial=0;trial<64;trial++){
        V a{},b{},expected{};
        std::array<int,D> x{},y{};
        std::array<int,2*D-1> c{};
        for(int i=0;i<D;i++){
            x[i]=digit();y[i]=digit();
            if(x[i])addeq(a,basis(i,x[i]));
            if(y[i])addeq(b,basis(i,y[i]));
        }
        for(int i=0;i<D;i++)for(int j=0;j<D;j++)c[i+j]=(c[i+j]+x[i]*y[j])%3;
        for(int j=2*D-2;j>=D;j--)for(int l=0;l<D;l+=H)c[j-D+l]=(c[j-D+l]+2*c[j])%3;
        for(int j=0;j<D;j++)if(c[j])addeq(expected,basis(j,c[j]));
        assert(mul(a,b)==expected);
    }
}

int main(){
    crosscheck_arithmetic();
    std::array<V,n> z{},d{},iv{},l{},il{},m{},l3{};
    z[0]=one;
    for(int i=1;i<n;i++){z[i]=z[i-1];shift(z[i]);}
    auto last=z[n-1];shift(last);assert(last==one);
    int f=3,ord=1;while(f!=1){f=(3*f)%n;ord++;}
    assert(ord==D);
    for(int i=1;i<n;i++){
        d[i]=add(z[i],two);
        // (z-1)*sum k z^k=n. Divide by n mod 3.
        for(int k=1;k<n;k++)if(k%3)addeq(iv[i],k%3==1?z[(i*k)%n]:neg(z[(i*k)%n]));
        if(n%3==2)iv[i]=neg(iv[i]);
        assert(mul(d[i],iv[i])==one);
    }
    for(int i=0;i<n;i++){
        l[i]=mul(d[i],d[(n-i)%n]); il[i]=mul(iv[i],iv[(n-i)%n]);
        assert(!i||mul(l[i],il[i])==one);
        m[i]=add(one,mul(l[i],l[i]));l3[i]=mul(mul(l[i],l[i]),l[i]);
    }
    std::vector<uint8_t> seen(n*n*n);int count=0,reps=0,extra[2]={},orbits[2]={};
    auto mark=[&](int i,int j,int k){
        int pos=(i*n+j)*n+k;if(seen[pos])return 0;seen[pos]=1;return 1;
    };
    for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z0=0;z0<n;z0++)if(x||y||z0){
        if(seen[(x*n+y)*n+z0])continue;
        std::array<int,3> p={x,y,z0},q=p; int size=0;
        // Three cyclic rotations conjugate the product; independent inversions are
        // coordinate reflections; Frobenius changes no rank over the field.
        for(int power=0;power<ord;power++){
            for(int cyc=0;cyc<3;cyc++)for(int flags=0;flags<8;flags++){
                int sl[3];
                for(int i=0;i<3;i++){
                    int a=q[(i+cyc)%3];sl[i]=(flags>>i)&1 ?(n-a)%n:a;
                }
                size+=mark(sl[0],sl[1],sl[2]);
            }
            for(int i=0;i<3;i++)q[i]=3*q[i]%n;
        }
        count+=size;reps++;
        int g=x?0:y?1:2;
        int o[2],oi=0; for(int i=0;i<3;i++)if(i!=g)o[oi++]=i;
        Mat u{};for(int i=0;i<4;i++)u[i][i]=one;
        V dprod[2][2],drel[2][2];
        for(int i=0;i<2;i++)for(int j=0;j<2;j++){
            dprod[i][j]=mul(d[p[o[i]]],d[(n-p[o[j]])%n]);
            drel[i][j]=mul(il[p[g]],dprod[i][j]);
        }
        for(int a=0;a<3;a++){
            V ma=m[p[a]], L=add(add(add(l[x],l[y]),l[z0]),l3[p[a]]);
            assert(ma&&L);
            V e[3]={ma,ma,ma},h[3]={one,one,one};e[a]=one;h[a]=ma;
            Mat stage{};
            for(int i=0;i<2;i++)for(int j=0;j<2;j++){
                V ne=add(i==j?e[o[i]]:zero,mul(e[g],drel[i][j]));
                V kb=add(i==j?mul(L,h[o[i]]):zero,neg(mul(mul(h[o[i]],h[o[j]]),dprod[i][j])));
                stage[i][j+2]=neg(ne);stage[i+2][j]=kb; // delta=-1 in F3
                stage[i][j]=i==j?add(one,neg(mul(ma,L))):zero;
                stage[i+2][j+2]=i==j?one:zero;
            }
            u=mm(stage,u);
        }
        for(int s=0;s<2;s++){
            auto v=u;for(int i=0;i<4;i++)addeq(v[i][i],s?one:two);
            auto r=rank(v);
            if(r<4){
                if(!extra[s])std::cout<<"first "<<(s?"-1":"+1")<<" rank "<<r<<" exponents "<<x<<","<<y<<","<<z0<<" orbit "<<size<<std::endl;
                extra[s]+=size;orbits[s]++;
            }
        }
    }
    assert(count==n*n*n-1);
    std::cout<<"side "<<n<<" irreducible field degree "<<D<<" reps "<<reps<<" covered "<<count<<"\n";
    for(int s=0;s<2;s++)
        std::cout<<(s?"-1":"+1")<<" exceptional "<<extra[s]<<"/"<<count<<" orbits "<<orbits[s]<<"\n";
}
