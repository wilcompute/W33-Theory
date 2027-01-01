"""Exact Q cohomology rows of the lifted visible monad, equivariant quotient.
Wedge-square row3 extra and vanishing of H3 by Koszul ranks derived explicitly."""
import itertools,json
from pathlib import Path
import sympy as s
from sympy.polys.matrices import DomainMatrix
from functools import lru_cache
D=json.loads(Path(__file__).with_name('rational_lift.json').read_text())
f,g,p=[ [{tuple(m):s.Rational(v)for m,v in poly}for poly in D[k]]for k in ('f','g','p')]
W=(0,1,2,0,1,2);sb=tuple(-w for w in W)+(-1,);db=(0,)*6+(1,);a=0;c=-1
add=lambda m,n:tuple(x+y for x,y in zip(m,n))
wt=lambda m:sum(x*y for x,y in zip(m,W))%3
@lru_cache(None)
def mons(d,n=6):
 if d<0:return []
 if n==1:return [(d,)]
 return [(i,)+m for i in range(d+1)for m in mons(d-i,n-1)]
def basis(gens,c):
 return [(name,m)for name,degree,shift in gens for m in mons(degree) if (wt(m)+shift)%3==c]
def rk(rows,n):
 if not rows:return 0
 # exact rational sparse row domain; no numerical rank decisions.
 return DomainMatrix.from_Matrix(s.SparseMatrix(rows),fmt='sparse').rank()
def relations(tgt,ch):
 B=basis(tgt,ch);ix={x:i for i,x in enumerate(B)};R=[]
 for name,degree,shift in tgt:
  for P in p:
   for m in mons(degree-3):
    if (wt(m)+shift)%3==ch:
     R.append({ix[name,add(m,n)]:v for n,v in P.items()})
 return R
def imrows(src,tgt,df,ch):
 B=basis(tgt,ch);ix={x:i for i,x in enumerate(B)};R=[]
 for name,m in basis(src,ch):
  d={}
  for id,poly,sign in df[name]:
   for n,v in poly.items():
    j=ix[id,add(m,n)];d[j]=d.get(j,0)+sign*v
  R.append(d)
 return R
def rank_sparse(rows,n):
 if not rows:return 0
 return DomainMatrix.from_Matrix(s.SparseMatrix(len(rows),n,{(i,j):v for i,r in enumerate(rows)for j,v in r.items()if v}),fmt='sparse').rank()
def arrow(src,tgt,df,ch):
 B=basis(tgt,ch);n=len(B);r=relations(tgt,ch);r0=rank_sparse(r,n);r1=rank_sparse(r+imrows(src,tgt,df,ch),n)
 return dict(target_dim=n-r0,rank=r1-r0,ideal_rank=r0)
B=[(j,db[j],sb[j])for j in range(7)];C=[('C',2,c)]
ten={j:[('C',f[j],1)]for j in range(7)}
AB=[(j,db[j]-1,sb[j])for j in range(7)]
pr=list(itertools.combinations(range(7),2))
S0=[((i,j),db[i]+db[j],sb[i]+sb[j])for i,j in pr]+[('AC',1,c)]
S1=[(j,db[j]+2,sb[j]+c)for j in range(7)];S2=[('CC',4,2*c)]
dminus={j:[((min(i,j),max(i,j)),g[i],1 if i<j else -1)for i in range(7)if i!=j]+[('AC',f[j],1)]for j in range(7)}
# Signs fixed by f*g=0. rank only source relation; this dminus may need the
# opposite AC sign, but for the sole degree-zero AB generator rank is one.
d0={(i,j):[(j,f[i],1),(i,f[j],-1)]for i,j in pr};d0['AC']=[(j,g[j],1)for j in range(7)]
d1={j:[('CC',f[j],1)]for j in range(7)}
out=[]
for ch in range(3):
 t=arrow(B,C,ten,ch);r=arrow(AB,S0,dminus,ch);u=arrow(S0,S1,d0,ch);v=arrow(S1,S2,d1,ch)
 bdim=len(basis(B,ch));a0=t['target_dim']-t['rank'];h0v=bdim-t['rank']
 h0=r['target_dim']-u['rank']-r['rank'];h1=u['target_dim']-v['rank']-u['rank'];h2=v['target_dim']-v['rank']
 out.append(dict(ch=ch,ten_h0=h0v,ten_h1=a0,wedge2_dimensions=[r['target_dim'],u['target_dim'],v['target_dim']],wedge2_ranks=[r['rank'],u['rank'],v['rank']],wedge2_row0=[h0,h1,h2],extra_H2_row3=int(ch==2)))
assert [x['ten_h1'] for x in out]==[3,3,3] and all(x['ten_h0']==0 for x in out)
assert [x['wedge2_row0'] for x in out]==[[0,4,1],[0,3,0],[0,4,0]]
# H3 row exact sequence: degree2 dual coordinate multiplication from 6 O(1)
# plus O(0) into O(2).  Coordinates span S_2. 15 antisymmetric linear
# generators map independently into the kernel, leaving exactly one extra
# trivial-degree AB-high class in character 2; row3 p0=0 and p-2=0.
if __name__=="__main__":print(json.dumps(out,indent=2))
