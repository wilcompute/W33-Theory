"""Quadratic exact boundary-memory lower bound on dyadic cycles."""
import sympy as s,itertools as it,json
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_cycle_memory_scaling.py').read_text().split('rows=[]')[0])
# n=4r power of two. Cyclotomic relation z^(n/2)=-1.
# 2 cos(2pi k/n) represented exactly in Z[z]/(z^(n/2)+1).
def cosvec(k,n):
 v=[0]*(n//2)
 for a in [k,-k]:
  a%=n;v[a%(n//2)]+=1 if a<n//2 else -1
 return tuple(v)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def count(n):
 m=n//2;r=n//4
 V=[cosvec(k,n) for k in range(m+1)]
 # positive independent cosines k=0..r-1, midpoint zero.
 assert s.Matrix(V[:r]).rank()==r
 assert not any(V[r]) and all(V[m-k]==tuple(-x for x in V[k]) for k in range(r))
 # boundary overlaps of reflection-even 1-particle eigenvectors:
 # v_k proportional to (1,(-1)^k). Each parity pair gives independent
 # boundary direction in 4-dimensional P; distinct sums each contribute1.
 counts=[]
 for a,b in it.product(range(2),repeat=2):
  vals={add(V[i],V[j]) for i in range(a,m+1,2) for j in range(b,m+1,2)}
  counts.append(len(vals))
 rank=sum(counts)-4
 assert rank==3*r*r+3*r-2
 return dict(n=n,r=r,parity_spectral_counts=counts,free_auxiliary_rank=rank,full_reachable_rank=rank+4)
rows=[count(n) for n in [4,8,16,32,64,128]]
checks=[run(n,u) for n,u in it.product([4,8,16],[0,1,3])]
assert all(q['exact_auxiliary_rank']==count(q['n'])['free_auxiliary_rank'] for q in checks if q['U']==0)
# For every fixed n, a nonzero free controllability minor is a polynomial
# in U with nonzero constant term; rank >= free outside finitely many roots.
out=dict(dyadic_rows=rows,exact_krylov_checks=checks,formula='d_free=3(n/4)^2+3n/4-2 for n=2^k,k>=2',generic_interacting_lower_bound='For fixed n, outside finitely many real roots of a nonzero Krylov minor polynomial, d(U)>=d(0). Union over dyadic n countable, hence almost every common U gives quadratic lower bound.',scope='Exact free Hubbard-cycle boundary spectral count and polynomial-minor generic interacting lower bound; not a universal bound for every nonzero U or a spacetime entropy law.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_dyadic_memory_theorem.json').write_text(json.dumps(out,indent=2))
