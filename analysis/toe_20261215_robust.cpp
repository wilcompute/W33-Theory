// Value and reverse derivative of the simultaneous gate and gain-tangent loss.
#include <cmath>
#include <algorithm>
namespace {
constexpr int n=24,d=n*n;
struct Plane {
    const double *a,*b;
    double c,s;
    void act(const double* src,double* dst,double scale,double sign,double id)const{
        double u[n]={},v[n]={};
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            u[j]+=a[i]*src[n*i+j];v[j]+=b[i]*src[n*i+j];
        }
        for(int i=0;i<n;i++){
            const double p=scale*a[i]-sign*b[i],q=scale*b[i]+sign*a[i];
            for(int j=0;j<n;j++)dst[n*i+j]=id*src[n*i+j]+p*u[j]+q*v[j];
        }
    }
    void rot(const double *src,double *dst)const{act(src,dst,c-1,s,1);}
    void inv(double *v)const{act(v,v,c-1,-s,1);}
    void skew(const double *src,double* dst)const{act(src,dst,0,1,0);}
};
}
extern "C" double robust(int m,double reg,const double *u,const double *v,
    const double *x,const double *gain,const double *slope,const double *target,
    double *grad,double *state){
    double Y[d],Z[d],p[d],q[d];
    std::fill(state,state+2*d,0.);
    for(int i=0;i<n;i++)state[i*n+i]=1.;
    for(int i=0;i<m;i++){
        Plane A{u+i*n,v+i*n,std::cos(x[i]),std::sin(x[i])};
        double *h=state+2*i*d;
        A.rot(h,h+2*d); A.rot(h+d,h+3*d); A.skew(h+2*d,p);
        for(int j=0;j<d;j++)h[3*d+j]+=gain[i]*p[j];
    }
    double f=0;
    const double *end=state+2*m*d;
    for(int j=0;j<d;j++){
        Y[j]=end[j]-target[j];Z[j]=reg*end[d+j];
        f+=Y[j]*Y[j]+Z[j]*end[d+j];
    }
    for(int i=m-1;i>=0;i--){
        Plane A{u+i*n,v+i*n,std::cos(x[i]),std::sin(x[i])};
        const double *h=state+2*(i+1)*d;
        A.skew(h,p);A.skew(h+d,q);
        double g=0;
        for(int j=0;j<d;j++)g+=p[j]*Y[j]+(q[j]+slope[i]*p[j])*Z[j];
        grad[i]=g;
        A.skew(Z,p);
        for(int j=0;j<d;j++)Y[j]-=gain[i]*p[j];
        A.inv(Y);A.inv(Z);
    }
    return .5*f;
}
