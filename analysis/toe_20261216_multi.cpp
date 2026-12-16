// All closed insertions through degree eight at finite elementary harmonic cutoff.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>
#include <array>
#include <iomanip>
using namespace std;
constexpr int MAXK=6;
int K,G[160][160],E[160][2];
struct Part{vector<int> h;double wt;int k;};
vector<Part> parts[97][6];
void gen(vector<int>& h,int s,int first,double w,int k){
 if(h.size())parts[48+s][h.size()].push_back({h,w,k});
 if(h.size()>=5)return;
 for(int a=first;a<=K;a++)if(a){
    int m=1+count(h.begin(),h.end(),a);
    h.push_back(a);gen(h,s+a,a,w*(a%2?-1:1)/(m*a*a),max(k,abs(a)));h.pop_back();
 }
}
struct Job{
 int v[4],n=0,f[80]={},x[8],h[8],net[160]={},d=0,t[10],req[11];
 vector<int> inc;
 long double ans[MAXK+1][9][4][4]={},acc[MAXK+1][9]={};
 long long calls=0;
 double eval(int n){
    int g[8][8],gap[256]={},closed[256],nc=0;
    double psi[256]={1},energy[256]={};
    for(int i=0;i<n;i++)for(int j=i;j<n;j++)g[i][j]=G[x[i]][x[j]]*h[i]*h[j];
    for(int s=1;s<(1<<n);s++){
        int i=__builtin_ctz(s),p=s&(s-1),b=gap[p]+g[i][i];
        double z=psi[p];
        for(int a=p;a;a&=a-1){b+=2*g[i][__builtin_ctz(a)];z+=psi[s^(a&-a)];}
        gap[s]=b;
        if(!b){energy[s]=z;closed[nc++]=s;}
        else{
            assert(b>0);
            for(int j=0;j<nc;j++){int a=closed[j];if((s&a)==a)z-=energy[a]*psi[s^a];}
            psi[s]=-z/b;
        }
    }
    assert(!gap[(1<<n)-1]);calls++;
    return -2*energy[(1<<n)-1];
 }
 void extra(int start,int p,double w,int k){
    acc[k][p]+=w*eval(p);
    if(p>6)return;
    for(int e=start;e<160;e++)if(G[e][e]&&!net[e]){
        for(int m=2;m<=8-p;m++)for(auto &a:parts[48][m]){
            for(int i=0;i<m;i++)x[p+i]=e,h[p+i]=a.h[i];
            extra(e+1,p+m,w*a.wt,max(k,a.k));
        }
    }
 }
 void add(int j,int p,double w,int k){
    if(j==d){extra(0,p,w,k);return;}
    int e=t[j];
    for(int m=1;m<=min(5,8-p-req[j+1]);m++)for(auto &a:parts[48+net[e]][m]){
        for(int i=0;i<m;i++)x[p+i]=e,h[p+i]=a.h[i];
        add(j+1,p+m,w*a.wt,max(k,a.k));
    }
 }
 void values(int j){
    if(j<n){
        for(int a=(j?-8*K/3:1);a<=8*K/3;a++)if(a){f[v[j]]=a;values(j+1);}
        return;
    }
    d=0;int cost=0;
    for(int e:inc){
        int a=net[e]=f[E[e][0]]-f[E[e][1]];
        if(!a)continue;
        cost+=(abs(a)+K-1)/K;
        if(cost>8)return;
        t[d++]=e;
    }
    assert(d>=4);
    req[d]=0;
    for(int i=d-1;i>=0;i--)req[i]=req[i+1]+(abs(net[t[i]])+K-1)/K;
    add(0,0,1,0);
    for(int k=1;k<=K;k++)for(int p=4;p<=8;p++)if(acc[k][p]){
        for(int a=0;a<n;a++)for(int b=0;b<n;b++)ans[k][p][a][b]+=acc[k][p]*f[v[a]]*f[v[b]];
        acc[k][p]=0;
    }
 }
 void run(){
    for(int i=0;i<160;i++)if(G[i][i]&&(find(v,v+n,E[i][0])!=v+n||find(v,v+n,E[i][1])!=v+n))inc.push_back(i);
    values(0);
 }
};
static long double D[MAXK+1][9][80][80];
int main(){
 int count;cin>>K>>count;assert(K>=1&&K<=MAXK);
 for(auto &e:E)cin>>e[0]>>e[1];
 for(auto &r:G)for(auto &a:r)cin>>a;
 vector<int> h;gen(h,0,-K,1,0);
 vector<vector<int>> jobs(count);
 for(auto &s:jobs){int n;cin>>n;assert(n>0&&n<=4);s.resize(n);for(int &v:s)cin>>v;}
 long long calls=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:calls)
 for(int i=0;i<count;i++){
    Job a;a.n=jobs[i].size();copy(jobs[i].begin(),jobs[i].end(),a.v);a.run();calls+=a.calls;
    #pragma omp critical
    for(int k=1;k<=K;k++)for(int p=4;p<=8;p++)for(int b=0;b<a.n;b++)for(int c=0;c<a.n;c++)D[k][p][a.v[b]][a.v[c]]+=a.ans[k][p][b][c];
 }
 cerr<<calls<<" evaluations\n";
 cout<<setprecision(18);
 for(int k=1;k<=K;k++)for(int p=4;p<=8;p++)for(auto &r:D[k][p])for(auto a:r)cout<<a<<'\n';
}
