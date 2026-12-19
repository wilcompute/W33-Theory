#include <vector>
#include <iostream>
#include <algorithm>
using namespace std;
int main(){
 vector<int> O;
 auto wt=[](int m){return __builtin_popcount(m);};
 for(int m=0;m<4096;m++){
    int x=0;
    for(int j=0;j<12;j++) if(m>>j&1)x^=0xae3<<j;
    x|=(wt(x)%2)<<23;
    if(wt(x)==8) O.push_back(x);
 }
 sort(O.begin(),O.end());
 long long total=0;
 int pairs=0;
 for(int a:O) for(int b:O) if(a<b && !(a&b)){
    vector<int> pool;
    for(int d:O) if(wt(d&a)==2 && wt(d&b)==2)pool.push_back(d);
    int count=0;
    for(int d:pool) for(int e:pool) if(d<e && !(d&e)){
        int z=a^b^d^e;
        if(wt(z)!=16)continue;
        for(int f:pool) if(f>d && (z&f)==f && wt(f&d)==2 && wt(f&e)==2){
            int h=z^f;
            if(h>f && binary_search(pool.begin(),pool.end(),h) && wt(h&d)==2 && wt(h&e)==2) count++;
        }
    }
    if(count!=1680){cout<<a<<" "<<b<<" "<<count<<endl;return 1;}
    total+=count;pairs++;
 }
 cout<<pairs<<" "<<total/3<<endl;
}
