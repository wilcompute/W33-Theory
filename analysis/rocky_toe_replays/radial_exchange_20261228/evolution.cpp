// Compile: c++ -O3 -std=c++17 evolution.cpp -o evolution
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using Vec=vector<double>;
struct Result { double M,N,r,S; };
struct Model {
 int n; double h; Vec E,D,B;
 Model(int n):n(n),h(32./n),E(n),D(n),B(n){}
 Result rhs(const Vec &y, Vec &z) {
   fill(z.begin(),z.end(),0.);
   double m=0,mn=1,r=0,S=1;
   int k=n+1;
   for(int i=0;i<n;++i) {
     double u=(y[i]+y[i+1])/2., d=y[i+1]-y[i], C=(i+.5)*h/2;
     double J=d*d/h+h*.5*(y[i+k]*y[i+k]+y[i+1+k]*y[i+1+k]);
     double V=h*(1-u*u)*(1-u*u)/(8*C*C);
     E[i]=exp(-J/C);
     D[i]=(1-(m+.5*V)/C)*E[i];
     B[i]=(1+E[i])*.5*h*u*(u*u-1)/(4*C*C);
     m+=(C-m-.5*V)*(-expm1(-J/C))+V;
     double f=1-2*m/((i+1)*h);
     if(f<mn){mn=f;r=(i+1)*h;}
   }
   for(int i=n-1;i>=0;--i){
     double q=2*D[i]*(y[i+1]-y[i])/h;
     z[i]+=S*D[i]*y[i+k]/2;
     z[i+1]+=S*D[i]*y[i+k+1]/2;
     z[i+k]+=S*(q-B[i])/(2*h);
     z[i+1+k]-=S*(q+B[i])/(2*h);
     S*=E[i];
   }
   z[0]=z[n]=z[k]=z[k+n]=0;
   return {m,mn,r,S};
 }
};
int main(int argc,char** argv){
 if(argc!=5) return 1;
 int n=stoi(argv[1]),k=n+1;
 double amp=stod(argv[2]),T=stod(argv[3]),f=stod(argv[4]);
 Model model(n); double h=model.h,dt=h*f;
 Vec y(2*k),a(2*k),b(2*k),c(2*k),d(2*k),tmp(2*k);
 for(int i=0;i<=n;i++){
   double r=i*h, x=(r-8), env=amp*exp(-x*x);
   y[i]=1-env; y[i+k]=2*x*env;
 }
 y[0]=y[n]=1; y[k]=y[2*k-1]=0;
 auto stage=[&](Vec& v,double s,Vec& out){
  for(int j=0;j<2*k;j++) tmp[j]=y[j]+s*dt*v[j];
  model.rhs(tmp,out);
 };
 cout<<setprecision(14)<<"t,M,min_N,r_min,S0\n";
 for(int i=0;i<=lround(T/dt);i++){
   Result z=model.rhs(y,a);
   if(!isfinite(z.M)) return 2;
   bool stop=z.N<.0001||i==lround(T/dt);
   if(i%max(1,int(round(.125/dt)))==0||stop)
     cout<<i*dt<<","<<z.M<<","<<z.N<<","<<z.r<<","<<z.S<<"\n";
   if(stop) break;
   stage(a,.5,b);stage(b,.5,c);stage(c,1.,d);
   for(int j=0;j<2*k;j++)y[j]+=dt*(a[j]+2*b[j]+2*c[j]+d[j])/6;
 }
}
