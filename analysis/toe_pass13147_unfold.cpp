// Pass 13147c2: helper of sphere.py.  Moves texts on the unit three-sphere, one at a time (Newton step in three directions, only accepted if the
// energy of its own families falls), until no family is folded.  Energy per family: ((sum of squared lengths)^1.5 + 20 (v^2 + 1)) / h, v = volume /
// fair share, h = (v + sqrt(v^2 + 4 eps^2)) / 2 (foldover-free recipe, Garanzha et al. 2021); eps is lowered slowly.
// usage: unfold IN OUT SECONDS    IN: n m, n lines of 4 coordinates, m lines of 4 texts (all turned the same way)
#include <bits/stdc++.h>
using namespace std; typedef array<double,4> V;
int n,m; vector<V> x; vector<array<int,4>> T; vector<vector<int>> at; double full,eps;
double dot(const V&a,const V&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];}
V cof(const V&a,const V&b,const V&c){ // vector N with det(p,a,b,c)=p.N
 auto d3=[&](int i,int j,int k){return a[i]*(b[j]*c[k]-b[k]*c[j])-a[j]*(b[i]*c[k]-b[k]*c[i])+a[k]*(b[i]*c[j]-b[j]*c[i]);};return V{d3(1,2,3),-d3(0,2,3),d3(0,1,3),-d3(0,1,2)};}
struct P{V N;V s;double q;};vector<P> loc; // N/full signed, sum of other three, constant part of squared lengths
double S;
double en(const V&p,V*g){double e=0;if(g)*g=V{0,0,0,0};for(auto&l:loc){double d=dot(l.N,p),L=S*(l.q+3*dot(p,p)-2*dot(p,l.s)),r=sqrt(d*d+4*eps*eps),h=d>0?(d+r)/2:2*eps*eps/(r-d);double num=L*sqrt(L)+20*(d*d+1),f=num/h;e+=f;
  if(g){double a=1.5*sqrt(L)/h*S,b=(40*d-f*h/r)/h;for(int i=0;i<4;i++)(*g)[i]+=a*(6*p[i]-2*l.s[i])+b*l.N[i];}}return e;}
int folded(){int c=0;for(auto&t:T)c+=dot(cof(x[t[1]],x[t[2]],x[t[3]]),x[t[0]])<=0;return c;}
int main(int c,char**v){ifstream f(v[1]);f>>n>>m;x.resize(n);T.resize(m);at.resize(n);for(auto&p:x)for(double&y:p)f>>y;for(int i=0;i<m;i++)for(int j=0;j<4;j++){f>>T[i][j];at[T[i][j]].push_back(i);}
 full=2*M_PI*M_PI*6/m;S=pow(full,-2./3);double lim=atof(v[3]);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 eps=.5;int s=0,best=1e9;vector<V> bx;cerr<<"start "<<folded()<<endl;
 for(;el()<lim;s++){if(s%10==9&&eps>.003)eps*=.9; // (loosening again and again left more folds, not fewer)
  for(int i=0;i<n;i++){loc.clear();for(int t:at[i]){int j=0;while(T[t][j]!=i)j++;V a[3];for(int k=0,q=0;k<4;k++)if(k!=j)a[q++]=x[T[t][k]];P p;p.N=cof(a[0],a[1],a[2]);double sg=(j&1?-1:1)/full;for(double&y:p.N)y*=sg;p.q=0;for(int k=0;k<4;k++)p.s[k]=a[0][k]+a[1][k]+a[2][k];
     for(int k=0;k<3;k++)p.q+=dot(a[k],a[k]);for(int k=0;k<3;k++)for(int l=0;l<k;l++)p.q+=dot(a[k],a[k])+dot(a[l],a[l])-2*dot(a[k],a[l]);loc.push_back(p);}
   V p=x[i],g;double e=en(p,&g);V B[3];{int q=0;V u[4];u[0]=p;int big=0;for(int k=1;k<4;k++)if(fabs(p[k])>fabs(p[big]))big=k;for(int k=0;k<4;k++)if(k!=big){V w{0,0,0,0};w[k]=1;for(int r=0;r<=q;r++){double z=dot(w,u[r]);for(int y=0;y<4;y++)w[y]-=z*u[r][y];}double z=sqrt(dot(w,w));for(double&y:w)y/=z;u[++q]=w;}for(int k=0;k<3;k++)B[k]=u[k+1];}
   auto put=[&](const double*a){V w=p;for(int k=0;k<3;k++)for(int y=0;y<4;y++)w[y]+=a[k]*B[k][y];double z=sqrt(dot(w,w));for(double&y:w)y/=z;return w;};
   double G[3],H[3][3];double hh=1e-5;for(int k=0;k<3;k++)G[k]=dot(g,B[k]);double rad=dot(g,p);
   for(int k=0;k<3;k++){V w=p,gg;for(int y=0;y<4;y++)w[y]+=hh*B[k][y];en(w,&gg);for(int l=0;l<3;l++)H[k][l]=(dot(gg,B[l])-G[l])/hh;H[k][k]-=rad;}
   for(int k=0;k<3;k++)for(int l=0;l<k;l++)H[k][l]=H[l][k]=(H[k][l]+H[l][k])/2;
   double tr=fabs(H[0][0])+fabs(H[1][1])+fabs(H[2][2]),lam=0,a[3];bool ok=false;
   for(int tr2=0;tr2<12&&!ok;tr2++){double A[3][3];memcpy(A,H,sizeof A);for(int k=0;k<3;k++)A[k][k]+=lam;double d1=A[0][0],d2=A[0][0]*A[1][1]-A[0][1]*A[0][1];
     double d3=A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[1][2])-A[0][1]*(A[0][1]*A[2][2]-A[1][2]*A[0][2])+A[0][2]*(A[0][1]*A[1][2]-A[1][1]*A[0][2]);
     lam=lam?lam*4:tr*1e-2;if(d1<=0||d2<=0||d3<=0)continue;
     double b[3]={-G[0],-G[1],-G[2]};auto D=[&](int q){double M[3][3];memcpy(M,A,sizeof M);for(int k=0;k<3;k++)M[k][q]=b[k];return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);};
     for(int q=0;q<3;q++)a[q]=D(q)/d3;V w=put(a);if(en(w,0)<e){x[i]=w;ok=true;}}
  }
  if(s%5==0){int z=folded();if(s%100==0)cerr<<s<<" eps "<<eps<<" folded "<<z<<" "<<el()<<endl;if(z<best){best=z;bx=x;}if(!z&&s>40)break;}}
 cerr<<"end "<<s<<" best "<<best<<endl;ofstream o(v[2]);o.precision(15);for(auto&p:bx)o<<p[0]<<" "<<p[1]<<" "<<p[2]<<" "<<p[3]<<"\n";}
