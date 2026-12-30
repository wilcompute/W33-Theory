// Pass 13146a: a heavy lump.  As toe_pass13144_seed.cpp (mode ramp with M = N: fixed number of texts), but pairs whose two ends are both among the first
// texts of the list LUMP wish for W families more or less (W = -1: four or five, more curved).  usage: lump M N T0 T1 SWEEPS SEED FILE LUMPFILE W FORCE
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef array<int,4> T4;
struct H{size_t operator()(u64 x)const{x^=x>>31;x*=0x9E3779B97F4A7C15ULL;return x^(x>>29);}};
u64 k3(int a,int b,int c){if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return((u64)a<<42)|((u64)b<<21)|c;} u64 k2(int a,int b){if(a>b)swap(a,b);return((u64)a<<21)|b;}
mt19937_64 R;double U(){return (R()>>11)*(1.0/9007199254740992.0);} int I(int n){return R()%n;}
vector<T4> T; unordered_map<u64,array<int,2>,H> F; unordered_map<u64,int,H> D; vector<int> fr; vector<int> deg; long n=0,E=0;
int f(int d){return d==0||d==5||d==6?0:(d<5?(5-d)*(5-d):(d-6)*(d-6));}
double L=0,G=0;double g(int d){if(!d)return 0;double p=d/2.0+2;return p>16?L*(p-16)*(p-16):p<12?L*(12-p):0;}
set<int> lump;int shift=0,force=1;int ff(u64 k,int d){if(!d)return 0;bool in=lump.count(k>>21)&&lump.count(k&((1<<21)-1));return in?force*f(d-shift):f(d);}
void face(u64 k,int o,int w){auto&x=F[k];if(x[0]==o)x[0]=w;else x[1]=w;if(x[0]<0&&x[1]<0)F.erase(k);}
void link(int i,int on){auto&t=T[i];for(int j=0;j<4;j++){u64 k=k3(t[(j+1)&3],t[(j+2)&3],t[(j+3)&3]);if(on){auto it=F.find(k);if(it==F.end())F[k]={i,-1};else face(k,-1,i);}else face(k,i,-1);}
 for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){u64 k=k2(t[a],t[b]);int&d=D[k];E-=ff(k,d);d+=on?1:-1;E+=ff(k,d);if(!d)D.erase(k);}for(int a:t){G-=g(deg[a]);deg[a]+=on?1:-1;G+=g(deg[a]);}}
void add(T4 t){T.push_back(t);link(T.size()-1,1);} void del(int i){link(i,0);int l=T.size()-1;if(i!=l){link(l,0);T[i]=T[l];T.pop_back();link(i,1);}else T.pop_back();}
int nb(int i,int j){auto&t=T[i];auto&x=F[k3(t[(j+1)&3],t[(j+2)&3],t[(j+3)&3])];return x[0]==i?x[1]:x[0];}
int apex(int i,int a,int b,int c){for(int x:T[i])if(x!=a&&x!=b&&x!=c)return x;return -1;}
double Temp,mu=.6,purse=-1;long target;
bool swapset(vector<int> old,vector<T4> nw,int dn){ // apply, undo if refused
 long E0=E;double G0=G;double pen=mu*((n+dn-target)*(double)(n+dn-target)-(n-target)*(double)(n-target))/ (1.0);vector<T4> sv;for(int i:old)sv.push_back(T[i]);
 sort(old.rbegin(),old.rend());for(int i:old)del(i);for(auto&t:nw)add(t);double d=E-E0+G-G0+pen;
 if(purse>=0?d<=purse:(d<=0||U()<exp(-d/Temp))){if(purse>=0)purse-=d;n+=dn;return true;}
 for(size_t i=0;i<nw.size();i++)del(T.size()-1);for(auto&t:sv)add(t);return false;}
void step(){int i=I(T.size());T4 t=T[i];double u=U();
 if(u<.45){int j=I(4);int a=t[j],x=t[(j+1)&3],y=t[(j+2)&3],z=t[(j+3)&3];int o=nb(i,j);int b=apex(o,x,y,z);if(a==b||D.count(k2(a,b)))return;swapset({i,o},{T4{a,b,x,y},T4{a,b,x,z},T4{a,b,y,z}},0);}
 else if(u<.9){int p=I(4),q=(p+1+I(3))&3;int a=t[p],b=t[q];if(D[k2(a,b)]!=3)return;int r=0;while(r==p||r==q)r++;int s=6-p-q-r;int c=t[r],d=t[s];int o1=nb(i,r),o2=nb(i,s);int e=apex(o1,a,b,d);if(e!=apex(o2,a,b,c)||o1==o2)return;if(F.count(k3(c,d,e)))return;swapset({i,o1,o2},{T4{a,c,d,e},T4{b,c,d,e}},0);}
 else if(u<.95){int v;if(fr.size()){v=fr.back();}else{v=deg.size();deg.push_back(0);fr.push_back(v);}if(swapset({i},{T4{v,t[1],t[2],t[3]},T4{t[0],v,t[2],t[3]},T4{t[0],t[1],v,t[3]},T4{t[0],t[1],t[2],v}},1))fr.pop_back();}
 else{int j=I(4);int v=t[j];if(deg[v]!=4)return;int x=t[(j+1)&3],y=t[(j+2)&3],z=t[(j+3)&3];int o1=nb(i,(j+1)&3),o2=nb(i,(j+2)&3),o3=nb(i,(j+3)&3);int w=apex(o1,v,y,z);if(w==x||F.count(k3(x,y,z))&&F.count(k3(x,y,w)))return;if(apex(o2,v,x,z)!=w||apex(o3,v,x,y)!=w)return;if(swapset({i,o1,o2,o3},{T4{x,y,z,w}},-1))fr.push_back(v);}
}
int main(int c,char**v){string mode="ramp";{ifstream f(v[8]);int a;while(f>>a)lump.insert(a);}shift=atoi(v[9]);if(c>10)force=atoi(v[10]);v[1]=v[1];long N=atol(v[2]);double T0=atof(v[3]),T1=atof(v[4]);long sw=atol(v[5]);R.seed(atoi(v[6]));vector<T4> q;{ifstream f(v[7]);T4 t;while(f>>t[0]>>t[1]>>t[2]>>t[3])q.push_back(t);}
 int M=0;for(auto&t:q)for(int a:t)M=max(M,a+1);deg.assign(M,0);n=M;for(auto&t:q)add(t);if(mode!="ramp")mu=0;if(mode=="purse")purse=T0*M;
 for(long s=0;s<sw;s++){double x=(double)s/sw;target=x<.7?M+(N-M)*x/.7:N;Temp=mode=="ramp"&&x>.7?T0*pow(T1/T0,(x-.7)/.3):T0;long m=T.size();for(long j=0;j<m;j++)step();
  if(s%max(1L,sw/12)==0||s==sw-1)cerr<<s<<" "<<n<<" "<<(double)E/n<<" "<<purse<<endl;if(n>4*N)break;}
 long E2=0;for(auto&x:D)E2+=ff(x.first,x.second);bool ok=true;for(auto&x:F)ok&=x.second[0]>=0&&x.second[1]>=0;
 cout<<n<<" "<<T.size()<<" "<<D.size()<<" "<<E<<" "<<E2<<" "<<ok<<"\n";for(auto&x:D)cout<<(x.first>>21)<<" "<<(x.first&((1<<21)-1))<<" "<<x.second<<"\n";}
