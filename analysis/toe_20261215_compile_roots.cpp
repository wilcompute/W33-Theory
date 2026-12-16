// Adjoint derivative of a product of plane rotations acting on all columns.
// Inputs and outputs are row-major. Each u,v pair is orthonormal.
#include <cmath>
#include <cstring>
extern "C" double loss(int n, int m, const double* u,const double* v,
            const double* theta, const double* target,double* grad,
            double* state,double* adj){
    const int nn=n*n;
    std::memset(state,0,sizeof(double)*nn);
    for(int i=0;i<n;i++) state[i*n+i]=1;
    auto dot=[n](const double* a,const double* p,double* z){
        std::memset(z,0,sizeof(double)*n);
        for(int i=0;i<n;i++)if(a[i]!=0)
            for(int j=0;j<n;j++)z[j]+=a[i]*p[i*n+j];
    };
    auto update=[n](double* next,const double* prev,const double* a,const double* b,
                    double c,double s,const double* x,const double* y){
        for(int i=0;i<n;i++){
            const double l=(c-1)*a[i]-s*b[i], r=s*a[i]+(c-1)*b[i];
            for(int j=0;j<n;j++)next[i*n+j]=prev[i*n+j]+l*x[j]+r*y[j];
        }
    };
    double x[24],y[24],z[24],w[24];
    if(n!=24)return NAN;
    for(int k=0;k<m;k++){
        double* p=state+k*nn;const double *a=u+k*n,*b=v+k*n;
        dot(a,p,x);dot(b,p,y);
        update(p+nn,p,a,b,std::cos(theta[k]),std::sin(theta[k]),x,y);
    }
    double f=0;
    for(int j=0;j<nn;j++){adj[j]=state[m*nn+j]-target[j];f+=adj[j]*adj[j];}
    for(int k=m-1;k>=0;k--){
        const double* q=state+(k+1)*nn;
        const double *a=u+k*n,*b=v+k*n;
        dot(a,q,x);dot(b,q,y);dot(a,adj,z);dot(b,adj,w);
        double t=0;
        for(int j=0;j<n;j++)t+=z[j]*y[j]-w[j]*x[j];
        grad[k]=t;
        update(adj,adj,a,b,std::cos(theta[k]),-std::sin(theta[k]),z,w);
    }
    return 0.5*f;
}
