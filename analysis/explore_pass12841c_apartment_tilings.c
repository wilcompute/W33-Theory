#include <stdio.h>
#include <stdint.h>
#include <time.h>
#define NA 1620
uint64_t P[NA], L[NA]; int byc[80][200], nbyc[80];
uint64_t FULL = (1ULL<<40)-1; unsigned long long cnt=0, nodes=0;
void dfs(uint64_t pm, uint64_t lm){
  nodes++;
  if(pm==FULL){ if(lm==FULL) cnt++; return; }
  int bestc=-1, bestn=1000;
  for(int c=0;c<80;c++){
    if(c<40){ if(pm>>c&1) continue; } else { if(lm>>(c-40)&1) continue; }
    int n=0;
    for(int i=0;i<nbyc[c];i++){ int k=byc[c][i]; if(!(P[k]&pm) && !(L[k]&lm)) n++; }
    if(n<bestn){bestn=n;bestc=c; if(n==0) return;}
  }
  for(int i=0;i<nbyc[bestc];i++){ int k=byc[bestc][i]; if(!(P[k]&pm) && !(L[k]&lm)) dfs(pm|P[k], lm|L[k]); }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r");
  for(int k=0;k<NA;k++){ unsigned long long a,b; fscanf(f,"%llu %llu",&a,&b); P[k]=a; L[k]=b;
    for(int c=0;c<40;c++){ if(a>>c&1) byc[c][nbyc[c]++]=k; if(b>>c&1) byc[40+c][nbyc[40+c]++]=k; } }
  clock_t t=clock();
  dfs(P[0], L[0]);  /* tilings containing apartment 0 */
  printf("N_A %llu nodes %llu seconds %.1f total %llu\n", cnt, nodes, (double)(clock()-t)/CLOCKS_PER_SEC, cnt*162ULL);
  return 0;
}
