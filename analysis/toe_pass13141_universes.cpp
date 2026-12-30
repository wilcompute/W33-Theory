// Pass 13141a: search for closed universes.  Same growth law as toe_pass13139_invent.py (families of four, pairs with 5 or 6 families,
// rule: letters of a trio + letter behind -> letter in front, valid both ways), rules made by dice when first needed, a few forgotten
// after a contradiction.  A world that closes (no open trio) or reaches SIZE is printed with its rule table.
// usage: universes K SIZE SECONDS SEED
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef array<int,3> T3; typedef array<int,4> T4;
struct H{size_t operator()(u64 x)const{x^=x>>31;x*=0x9E3779B97F4A7C15ULL;return x^(x>>29);}};
static inline u64 k3(int a,int b,int c){if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return ((u64)a<<42)|((u64)b<<21)|c;}
static inline u64 k2(int a,int b){if(a>b)swap(a,b);return ((u64)a<<21)|b;}
mt19937_64 R; double U(){return uniform_real_distribution<double>(0,1)(R);}
struct Rule{int K; vector<int> r,d; Rule(int K=1):K(K),r(K*K*K*K,-1),d(K*K,0){}
 int id(int a,int b,int c,int e){if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);return((a*K+b)*K+c)*K+e;}
 int lim(int a,int b){if(a>b)swap(a,b);int&x=d[a*K+b];if(!x)x=5+(U()<.3);return x;}};
struct Res{int n;long fam;int how;vector<int> used;vector<int>L;bool smooth;vector<long> balls;};
vector<T4> FAM; bool KEEP=false;
Res grow(Rule&P,int size,const vector<int>&start){
 unordered_map<u64,int,H> F,cnt; unordered_map<u64,array<int,6>,H> at; // at: apexes of the two open trios at a pair
 unordered_map<u64,int,H> nat; vector<int>L=start; vector<int> used; vector<char> seen(P.r.size(),0); long fam=0; deque<T3> Q; vector<array<int,2>> todo;
 auto ask=[&](int a,int b,int c,int back){int i=P.id(L[a],L[b],L[c],L[back]);if(!seen[i])seen[i]=1;used.push_back(i);if(used.size()>4000){vector<int>v(used.end()-60,used.end());used=v;}return i;};
 auto atadd=[&](int a,int b,int c){u64 k=k2(a,b);int&m=nat[k];auto&x=at[k];if(m<6)x[m]=c;m++;};
 auto atdel=[&](int a,int b,int c){u64 k=k2(a,b);int&m=nat[k];auto&x=at[k];for(int i=0;i<m&&i<6;i++)if(x[i]==c){x[i]=x[min(m,6)-1];break;}m--;};
 if(KEEP)FAM.clear();
 auto tet=[&](T4 v)->bool{fam++;if(KEEP)FAM.push_back(v);
  for(int i=0;i<4;i++){int n=v[i],a=v[(i+1)&3],b=v[(i+2)&3],c=v[(i+3)&3];u64 k=k3(a,b,c);auto it=F.find(k);
   if(it!=F.end()){int o=it->second,i1=ask(a,b,c,o),i2=ask(a,b,c,n);int x=P.r[i1],y=P.r[i2];
     if(x<0&&y<0){P.r[i1]=L[n];P.r[i2]=L[o];}else if(x!=L[n]||y!=L[o])return false;
     F.erase(it);atdel(a,b,c);atdel(a,c,b);atdel(b,c,a);}
   else{F[k]=n;Q.push_back({a,b,c});atadd(a,b,c);atadd(a,c,b);atadd(b,c,a);}}
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){cnt[k2(v[i],v[j])]++;todo.push_back({v[i],v[j]});}
  return true;};
 auto out=[&](int how){vector<int>u;if(how==0){u=used;}else{for(size_t i=0;i<seen.size();i++)if(seen[i])u.push_back(i);}bool sm=true;
  if(how==2){ // smooth: 120..230 texts within three steps of the first texts, few finished pairs left open
   unordered_map<int,vector<int>> nb;for(auto&x:cnt){int a=x.first>>21,b=x.first&((1<<21)-1);nb[a].push_back(b);nb[b].push_back(a);}
   for(int s0=0;s0<3;s0++){set<int> S{s0},f{s0};for(int k=0;k<3;k++){set<int> g;for(int a:f)for(int b:nb[a])if(!S.count(b))g.insert(b);S.insert(g.begin(),g.end());f=g;if(S.size()>400)break;}if(S.size()<110||S.size()>240)sm=false;}
   long left=0;for(auto&x:nat)if(x.second==2&&cnt[x.first]>=P.lim(L[x.first>>21],L[x.first&((1<<21)-1)])-1)left++;if(left>.02*L.size())sm=false;}
  vector<long> B;if(getenv("BALLS")){vector<vector<int>> nb(L.size());for(auto&x:cnt){int a=x.first>>21,b=x.first&((1<<21)-1);nb[a].push_back(b);nb[b].push_back(a);}
   vector<char> edge(L.size(),0),S(L.size(),0);for(auto&x:F){edge[x.first>>42]=1;edge[(x.first>>21)&((1<<21)-1)]=1;edge[x.first&((1<<21)-1)]=1;}
   vector<int> f{0};S[0]=1;long tot=1;bool ok=true;while(ok){vector<int> g;for(int a:f)for(int b:nb[a])if(!S[b]){S[b]=1;g.push_back(b);if(edge[b])ok=false;}tot+=g.size();f=g;if(ok)B.push_back(tot);if(g.empty())break;}}
  return Res{(int)L.size(),fam,how,u,L,sm,B};};
 auto C=[&](int a,int b){auto it=cnt.find(k2(a,b));return it==cnt.end()?0:it->second;};
 if(!tet({0,1,2,3}))return out(0);
 while(true){
  while(!todo.empty()){auto e=todo.back();todo.pop_back();int a=e[0],b=e[1];u64 k=k2(a,b);
   if(nat[k]!=2)continue;int c=cnt[k],l=P.lim(L[a],L[b]);if(c<l-1)continue;if(c>l-1)return out(0);
   int p=at[k][0],q=at[k][1];if(p==q)return out(0);
   int in=0;for(auto t:{T3{a,b,p},T3{a,b,q},T3{a,p,q},T3{b,p,q}})in+=F.count(k3(t[0],t[1],t[2]));
   if(C(p,q)&&(4-in>1||nat[k2(p,q)]==0))continue;
   int v[4]={a,b,p,q};for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(C(v[i],v[j])+1>P.lim(L[v[i]],L[v[j]]))return out(0);
   if(!tet({a,b,p,q}))return out(0);}
  if(F.empty())return out(1);
  if((int)L.size()>=size)return out(2);
  bool ok=false;int tries=Q.size();vector<T3> back;
  while(tries-->0&&!Q.empty()){T3 f=Q.front();Q.pop_front();auto it=F.find(k3(f[0],f[1],f[2]));if(it==F.end())continue;
   bool g=true;for(auto e:{array<int,2>{f[0],f[1]},{f[0],f[2]},{f[1],f[2]}})if(C(e[0],e[1])+1>P.lim(L[e[0]],L[e[1]])-1)g=false;
   if(!g){back.push_back(f);continue;}
   int i=ask(f[0],f[1],f[2],it->second);int a=P.r[i];if(a<0)a=R()%P.K;int c=L.size();L.push_back(a);
   if(!tet({f[0],f[1],f[2],c})){L.pop_back();return out(0);}ok=true;break;}
  while(!back.empty()){Q.push_front(back.back());back.pop_back();}
  if(!ok)return out(3);
 }}
int main(int c,char**v){
 if(c==3&&string(v[1])=="replay"){int K,size=atoi(v[2]);cin>>K;Rule P(K);vector<int> st(4);for(int&x:st)cin>>x;int m;cin>>m;while(m--){int a,b,d,e,f;cin>>a>>b>>d>>e>>f;P.r[P.id(a,b,d,e)]=f;}cin>>m;while(m--){int a,b,f;cin>>a>>b>>f;if(a>b)swap(a,b);P.d[a*K+b]=f;}
  KEEP=getenv("FAMS");Res q=grow(P,size,st);cout<<"how "<<q.how<<" n "<<q.n<<" families "<<q.fam<<" smooth "<<q.smooth<<" rules "<<q.used.size()<<" balls";for(long b:q.balls)cout<<" "<<b;cout<<endl;if(KEEP){for(int x:q.L)cout<<x<<' ';cout<<endl;for(auto&t:FAM)cout<<t[0]<<' '<<t[1]<<' '<<t[2]<<' '<<t[3]<<'\n';}return 0;}
 int K=atoi(v[1]),size=atoi(v[2]);double secs=atof(v[3]);R.seed(atoi(v[4])*1000+K);auto t0=chrono::steady_clock::now();
 auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};long rough=0,worlds=0,tries=0;set<string> S;map<string,int> tally;
 while(el()<secs){worlds++;Rule P(K);vector<int> st(4);for(int&x:st)x=R()%K;int n=0;vector<int> used;
  for(int it=0;it<2500&&el()<secs;it++){Rule Q=P;if(it){vector<int>u;for(int i=used.size()-1;i>=0&&u.size()<30;i--)if(find(u.begin(),u.end(),used[i])==u.end())u.push_back(used[i]);
     int m=1+poisson_distribution<int>(1.5)(R);for(int j=0;j<m&&!u.empty();j++){int x=u[R()%u.size()];int w=Q.r[x];if(w>=0){Q.r[x/K*K+w]=-1;Q.r[x]=-1;}}
     if(U()<.3){int j=R()%Q.d.size();Q.d[j]=0;}}
   tries++;Res q=grow(Q,2400,st);
   if(q.how==2&&!q.smooth){rough++;break;}
   if(q.how==2&&q.n<size){long s=q.n; q=grow(Q,size,st);} // smooth so far: go on
   if((q.how==1&&q.n>50)||(q.how==2&&q.smooth)){set<int> l(q.L.begin(),q.L.end());ostringstream k;k<<(q.how==1?"closed ":"open ")<<q.n<<" families "<<(q.how==1?q.fam:0)<<" letters "<<l.size()<<" rules "<<q.used.size();tally[k.str()]++;
     if(S.insert(k.str()).second){cout<<k.str()<<" | start";for(int x:st)cout<<" "<<x;cout<<" | table";for(int i:q.used)cout<<" "<<i<<":"<<Q.r[i];cout<<" | pairs";for(int x:Q.d)cout<<" "<<x;cout<<endl;}
     break;}
   if(q.how==1)continue;
   if(q.n>=n){n=q.n;P=Q;used=q.used;}}}
 cout<<"# K "<<K<<" worlds "<<worlds<<" tries "<<tries<<" crumpled "<<rough;for(auto&x:tally)cout<<" ; "<<x.second<<" x "<<x.first;cout<<endl;}
