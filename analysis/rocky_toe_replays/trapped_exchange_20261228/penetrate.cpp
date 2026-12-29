#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using V=vector<double>;
struct Model{
 int n,k,lo=0; double h;
 V u,S,x,P,flux,mdot;
 double cut=3.;
 double B(double r){
    return 0.5*(1+cos(acos(-1.)*clamp(r-cut,0.,1.)));
 }
 Model(int N):n(N),k(N+1),h(24./N),u(k),S(k),x(k),P(k),flux(k),mdot(k){}
 double mprime(double m,double r,double a,double b,double z){
   double b0=B(r),u=2*m/r;
   double F=b0==1?1/(1+u):(1-u)/(1-b0*b0*u*u);
   return F*(a*a+b*b+2*b0*u*a*b)+.5*pow((1-z*z)/r,2);
 }
 void rhs(const V&y,V&d){
   fill(d.begin(),d.end(),0.);
   for(int i=1;i<n;i++) x[i]=(y[i+1]-y[i-1])/(2*h);
   x[n]=(3*y[n]-4*y[n-1]+y[n-2])/(2*h);
   double m=y[2*k];
   if(lo){
     u[lo]=2*m/(lo*h);
     x[lo]=(-3*y[lo]+4*y[lo+1]-y[lo+2])/(2*h);
   }
   for(int i=lo+1;i<=n;i++){
     double r=(i-.5)*h, a=(y[i+k]+y[i-1+k])*.5,b=(y[i]-y[i-1])/h,z=(y[i]+y[i-1])*.5;
     double mid=m+.5*h*mprime(m,r,a,b,z);
     m+=h*mprime(mid,r,a,b,z);
     u[i]=2*m/(i*h);
     double v=2*mid/r,s=B(r);
     P[i]=h/r*((s==1?0.:(1-s)*pow((a+b)/(1-s*v),2))+(1+s)*pow((a-b)/(1+s*v),2));
   }
   S[n]=1;
   for(int i=n;i>lo;i--) S[i-1]=S[i]*exp(-P[i]);
   for(int i=lo;i<=n;i++){
     double s=B(i*h),q=s*u[i],F=s==1?1/(1+u[i]):(1-u[i])/(1-q*q);
     d[i]=S[i]*F*(y[i+k]+q*x[i]);
     flux[i]=S[i]*F*(x[i]+q*y[i+k]);
     mdot[i]=2*d[i]*F*(x[i]+q*y[i+k]);
   }
   for(int i=lo+1;i<n;i++) d[i+k]=(flux[i+1]-flux[i-1])/(2*h)+S[i]*y[i]*(1-y[i]*y[i])/pow(i*h,2);
   for(int j:{0,k}) for(int i=j+lo+2;i<j+n-1;i++)
     d[i]-=.02*(y[i-2]-4*y[i-1]+6*y[i]-4*y[i+1]+y[i+2])/h;
   if(lo){
     d[lo+k]=(-3*flux[lo]+4*flux[lo+1]-flux[lo+2])/(2*h)+S[lo]*y[lo]*(1-y[lo]*y[lo])/pow(lo*h,2);
     d[2*k]=mdot[lo];
   }
   d[n]=d[0]=d[k]=d[k+n]=0;
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 int n=stoi(argv[1]),k=n+1;
 Model M(n);
 M.cut=stod(argv[5]); double h=M.h,amp=stod(argv[2]),dt=h*stod(argv[4]),T=stod(argv[3]);
 V y(2*k+1),a(2*k+1),b(2*k+1),c(2*k+1),d(2*k+1),tmp(2*k+1),prev(k),oldflux(k);
 for(int i=0;i<=n;i++){
   double x=i*h-8;
   y[i]=1-amp*exp(-x*x);y[i+k]=2*x*amp*exp(-x*x);
 }
 y[0]=y[n]=1;y[k]=y[k+n]=0;
 auto step=[&](V&v,double f,V&out){
    for(int i=0;i<=2*k;i++) tmp[i]=y[i]+dt*f*v[i];
    M.rhs(tmp,out);
 };
 cout<<setprecision(14)<<"t,m,max_u,r_peak,r_outer,Sinner,flux_defect,v_out,v_in,theta_product,root_rate,outer_slope\n";
 for(int it=0;it<=lround(T/dt);it++){
    M.rhs(y,a);
    int p=max_element(M.u.begin()+M.lo,M.u.end())-M.u.begin(),j=n;
    while(j>M.lo&&M.u[j]<1)j--;
    if(j==n||!isfinite(M.u[n])||p<M.lo||p>n)return 2;
    double root=j?h*(j+(M.u[j]-1)/(M.u[j]-M.u[j+1])):0;
    double slope=0,rate=0;
    if(j){
       double g=root/h-j;
       slope=-(M.u[j+1]-M.u[j])*root/h;
       rate=2*((1-g)*M.mdot[j]+g*M.mdot[j+1])/slope;
    }

    double err=0;
    if(it) for(int i=M.lo+1;i<n;i++)err=max(err,abs(i*h*.5*(M.u[i]-prev[i])/dt-.5*(M.mdot[i]+oldflux[i])));
    bool stop=(M.lo && M.u[M.lo]<=1)||M.S[M.lo]<1e-7;
    if(stop||it%max(1,int(round(.01/dt)))==0||it==lround(T/dt))
       cout<<it*dt<<","<<12*M.u[n]<<","<<M.u[p]<<","<<h*p<<","<<root<<","<<M.S[M.lo]<<","<<err<<","<<M.S[p]*(1-M.u[p])/(1+M.u[p]*M.B(h*p))<<","<<-M.S[p]*(M.B(h*p)==1?1:(1-M.u[p])/(1-M.u[p]*M.B(h*p)))<<","<<-4*(1-M.u[p])/pow(h*p,2)<<","<<rate<<","<<slope<<"\n";
    if(stop) break;
    if(!M.lo && M.u[p]>stod(argv[6])){
       M.lo=p;
       y[2*k]=M.u[p]*h*p/2;
       M.rhs(y,a);
    }
    prev=M.u;oldflux=M.mdot;
    step(a,.5,b);step(b,.5,c);step(c,1,d);
    for(int i=0;i<=2*k;i++)y[i]+=dt*(a[i]+2*b[i]+2*c[i]+d[i])/6;
 }
}
