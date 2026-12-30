// Pass 13143c: between rules and chance.  As toe_pass13142_chance.cpp (random re-dealing and birth/death of a closed three-sphere, wish one: five
// or six families per pair) plus a SECOND wish: every text has 12 to 16 partners, strength L (discomfort L*(p-16)^2 above, L*(12-p) below).
// optional: start from the families in FILE and keep N texts (heat test; T goes from T0 to T1 in the second half).
// usage: wishes N T0 T1 SWEEPS SEED L [FILE]   -> summary line, then pairs with their number of families
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef array<int,4> T4;
struct H{size_t operator()(u64 x)const{x^=x>>31;x*=0x9E3779B97F4A7C15ULL;return x^(x>>29);}};
u64 k3(int a,int b,int c){if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return((u64)a<<42)|((u64)b<<21)|c;} u64 k2(int a,int b){if(a>b)swap(a,b);return((u64)a<<21)|b;}
mt19937_64 R;double U(){return (R()>>11)*(1.0/9007199254740992.0);} int I(int n){return R()%n;}
vector<T4> T; unordered_map<u64,array<int,2>,H> F; unordered_map<u64,int,H> D; vector<int> fr; vector<int> deg; long n=0,E=0;
int f(int d){return d==0||d==5||d==6?0:(d<5?(5-d)*(5-d):(d-6)*(d-6));}
double L=0,G=0;double g(int d){if(!d)return 0;double p=d/2.0+2;return p>16?L*(p-16)*(p-16):p<12?L*(12-p):0;}
void face(u64 k,int o,int w){auto&x=F[k];if(x[0]==o)x[0]=w;else x[1]=w;if(x[0]<0&&x[1]<0)F.erase(k);}
void link(int i,int on){auto&t=T[i];for(int j=0;j<4;j++){u64 k=k3(t[(j+1)&3],t[(j+2)&3],t[(j+3)&3]);if(on){auto it=F.find(k);if(it==F.end())F[k]={i,-1};else face(k,-1,i);}else face(k,i,-1);}
 for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){u64 k=k2(t[a],t[b]);int&d=D[k];E-=f(d);d+=on?1:-1;E+=f(d);if(!d)D.erase(k);}for(int a:t){G-=g(deg[a]);deg[a]+=on?1:-1;G+=g(deg[a]);}}
void add(T4 t){T.push_back(t);link(T.size()-1,1);} void del(int i){link(i,0);int l=T.size()-1;if(i!=l){link(l,0);T[i]=T[l];T.pop_back();link(i,1);}else T.pop_back();}
int nb(int i,int j){auto&t=T[i];auto&x=F[k3(t[(j+1)&3],t[(j+2)&3],t[(j+3)&3])];return x[0]==i?x[1]:x[0];}
int apex(int i,int a,int b,int c){for(int x:T[i])if(x!=a&&x!=b&&x!=c)return x;return -1;}
double Temp,mu=.6;long target;
bool swapset(vector<int> old,vector<T4> nw,int dn){ // apply, undo if refused
 long E0=E;double G0=G;double pen=mu*((n+dn-target)*(double)(n+dn-target)-(n-target)*(double)(n-target))/ (1.0);vector<T4> sv;for(int i:old)sv.push_back(T[i]);
 sort(old.rbegin(),old.rend());for(int i:old)del(i);for(auto&t:nw)add(t);double d=E-E0+G-G0+pen;
 if(d<=0||U()<exp(-d/Temp)){n+=dn;return true;}
 for(size_t i=0;i<nw.size();i++)del(T.size()-1);for(auto&t:sv)add(t);return false;}
void step(){int i=I(T.size());T4 t=T[i];double u=U();
 if(u<.45){int j=I(4);int a=t[j],x=t[(j+1)&3],y=t[(j+2)&3],z=t[(j+3)&3];int o=nb(i,j);int b=apex(o,x,y,z);if(a==b||D.count(k2(a,b)))return;swapset({i,o},{T4{a,b,x,y},T4{a,b,x,z},T4{a,b,y,z}},0);}
 else if(u<.9){int p=I(4),q=(p+1+I(3))&3;int a=t[p],b=t[q];if(D[k2(a,b)]!=3)return;int r=0;while(r==p||r==q)r++;int s=6-p-q-r;int c=t[r],d=t[s];int o1=nb(i,r),o2=nb(i,s);int e=apex(o1,a,b,d);if(e!=apex(o2,a,b,c)||o1==o2)return;if(F.count(k3(c,d,e)))return;swapset({i,o1,o2},{T4{a,c,d,e},T4{b,c,d,e}},0);}
 else if(u<.95){int v;if(fr.size()){v=fr.back();}else{v=deg.size();deg.push_back(0);fr.push_back(v);}if(swapset({i},{T4{v,t[1],t[2],t[3]},T4{t[0],v,t[2],t[3]},T4{t[0],t[1],v,t[3]},T4{t[0],t[1],t[2],v}},1))fr.pop_back();}
 else{int j=I(4);int v=t[j];if(deg[v]!=4)return;int x=t[(j+1)&3],y=t[(j+2)&3],z=t[(j+3)&3];int o1=nb(i,(j+1)&3),o2=nb(i,(j+2)&3),o3=nb(i,(j+3)&3);int w=apex(o1,v,y,z);if(w==x||F.count(k3(x,y,z))&&F.count(k3(x,y,w)))return;if(apex(o2,v,x,z)!=w||apex(o3,v,x,y)!=w)return;if(swapset({i,o1,o2,o3},{T4{x,y,z,w}},-1))fr.push_back(v);}
}
int main(int c,char**v){long N=atol(v[1]);double T0=atof(v[2]),T1=atof(v[3]);long sw=atol(v[4]);R.seed(atoi(v[5]));L=atof(v[6]);bool heat=c>7;if(heat){deg.assign(N,0);n=N;ifstream q(v[7]);T4 t;while(q>>t[0]>>t[1]>>t[2]>>t[3])add(t);}else for(int i=0;i<5;i++)deg.push_back(0);if(!heat)n=5;if(!heat)for(int i=0;i<5;i++){T4 t;int k=0;for(int j=0;j<5;j++)if(j!=i)t[k++]=j;add(t);}
 for(long s=0;s<sw;s++){double x=(double)s/sw;target=heat?N:x<.4?5+(N-5)*x/.4:N;Temp=x<.45?T0:T0*pow(T1/T0,(x-.45)/.55);long m=T.size();for(long j=0;j<m;j++)step();
  if(s%(sw/10)==0)cerr<<"sweep "<<s<<" T "<<Temp<<" n "<<n<<" fam "<<T.size()<<" E/n "<<(double)E/n<<endl;}
 long E2=0;for(auto&x:D)E2+=f(x.second);bool ok=true;for(auto&x:F)ok&=x.second[0]>=0&&x.second[1]>=0;
 cout<<n<<" "<<T.size()<<" "<<D.size()<<" "<<E<<" "<<E2<<" "<<ok<<"\n";for(auto&x:D)cout<<(x.first>>21)<<" "<<(x.first&((1<<21)-1))<<" "<<x.second<<"\n";}
