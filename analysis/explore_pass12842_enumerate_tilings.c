/* Pass 12842: print every apartment tiling of W(3,3) (indices into data/explore_pass12841c_apartments.txt). */
#include <stdio.h>
#include <stdint.h>
#define NA 1620
uint64_t P[NA], L[NA]; int byc[80][200], nbyc[80], sol[10]; uint64_t FULL=(1ULL<<40)-1; unsigned long long cnt=0; FILE*out;
void dfs(uint64_t pm, uint64_t lm, int d){
  if(pm==FULL){ if(lm==FULL){ cnt++; for(int i=0;i<10;i++) fprintf(out,"%d%c",sol[i],i==9?'\n':' ');} return; }
  int bestc=-1,bestn=1000;
  for(int c=0;c<80;c++){
    if(c<40){ if(pm>>c&1) continue; } else { if(lm>>(c-40)&1) continue; }
    int n=0; for(int i=0;i<nbyc[c];i++){int k=byc[c][i]; if(!(P[k]&pm)&&!(L[k]&lm)) n++;}
    if(n<bestn){bestn=n;bestc=c; if(!n) return;}
  }
  for(int i=0;i<nbyc[bestc];i++){int k=byc[bestc][i]; if(!(P[k]&pm)&&!(L[k]&lm)){ sol[d]=k; dfs(pm|P[k],lm|L[k],d+1);} }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); out=fopen(argv[2],"w");
  for(int k=0;k<NA;k++){unsigned long long a,b; if(fscanf(f,"%llu %llu",&a,&b)!=2) return 1; P[k]=a;L[k]=b;
    for(int c=0;c<40;c++){ if(a>>c&1) byc[c][nbyc[c]++]=k; if(b>>c&1) byc[40+c][nbyc[40+c]++]=k; }}
  dfs(0,0,0); fclose(out); printf("total %llu\n",cnt); return 0;
}
