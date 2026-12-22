"""Eighth-order reflection adjacency from a uniform single-root mixer and local orthogonality penalty."""
from fractions import Fraction as F
from itertools import permutations,combinations
import json
def amp(J,mu,L):
    tab={(0,0):F(1)}
    for depth in range(1,2*L):
        for r in range(L+1):
            s=depth-r
            if not 0<=s<=L:continue
            E=mu*(r-s)+J*(L-r)*s
            assert E>0
            tab[r,s]=(r*tab.get((r-1,s),0)+s*tab.get((r,s-1),0))/E
    return L*(tab[L-1,L]+tab[L,L-1])
def brute(J,mu,L):
    a=F(0)
    for p in permutations(range(2*L)):
        r=s=0;weight=F(1)
        for i in p[:-1]:
            if i<L:r+=1
            else:s+=1
            E=mu*(r-s)+J*(L-r)*s;assert E>0
            weight/=E
        a+=weight
    return a
out=[]
for J in [F(3,2),F(2),F(3),F(4),F(8),F(16)]:
    c=amp(J,F(1),4);assert c==brute(J,F(1),4)
    out.append({'J_over_mu':str(J),'coefficient':str(c),'float':float(c),'leading_gap_at_h_0_05':float(15*c*F(1,20)**8)})
# certify every overlap-four pair nonorthogonal across replaced tetrads using original root basis
from pathlib import Path
ns={}
exec(Path(__file__).with_name('e8_basis.py').read_text().split('B=modes(4);')[0],ns)
lines=sorted(v for v in ns['R'] if sum(v)>0);A=ns['A']
def dot(a,b):return sum(a[i]*A[i][j]*b[j] for i in range(8) for j in range(8))
orth=[sum(1<<j for j,b in enumerate(lines) if i!=j and dot(a,b)==0) for i,a in enumerate(lines)]
Fframes=[]
def dfs(cur,avail):
    if len(cur)==8:Fframes.append(sum(1<<i for i in cur));return
    while avail.bit_count()>=8-len(cur):
        l=avail&-avail;i=l.bit_length()-1;avail^=l;dfs(cur+[i],avail&orth[i])
dfs([],(1<<120)-1)
checks=0;edges=0
for x,y in combinations(Fframes,2):
    common=x&y
    if common.bit_count()!=4:continue
    edges+=1
    a=x^common;b=y^common
    for i in range(120):
        if a>>i&1:assert b&orth[i]==0;checks+=b.bit_count()
assert edges==28350 and checks==16*edges
print(json.dumps({'shortest_histories_per_edge':40320,'explicit_histories_tested':6*40320,'edges_checked':edges,'cross_conflicts_checked':checks,'data':out},indent=2))
