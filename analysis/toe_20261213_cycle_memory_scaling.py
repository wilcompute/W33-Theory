"""Exact scaling of interacting two-particle boundary memory on even cycles."""
import sympy as s,itertools as it,json,numpy as np
from pathlib import Path
from sympy.polys.matrices import DomainMatrix
def run(n,U):
 # retain both particles at sites 0,n/2; reflection fixes these sites.
 pairs=list(it.product(range(n),repeat=2));I=[(a,b) for a,b in it.product([0,n//2],repeat=2)]
 Q=[p for p in pairs if p not in I]
 # Reachable subspace lies in reflection-even orbit basis. At U=0 independent reflections commute.
 def orbit(p):
  a,b=p
  if U==0:return tuple(sorted(set(it.product([a,-a%n],[b,-b%n]))))
  return tuple(sorted({p,(-a%n,-b%n)}))
 obs=sorted({orbit(p) for p in Q});ix={p:i for i,o in enumerate(obs) for p in o}
 C=s.zeros(len(obs));B=s.zeros(len(obs),4)
 for i,o in enumerate(obs):
  a,b=o[0];C[i,i]=U*int(a==b)
  for p in [((a-1)%n,b),((a+1)%n,b),(a,(b-1)%n),(a,(b+1)%n)]:
   if p in I:B[i,I.index(p)]-=1
   else:C[i,ix[p]]-=1
 # Integer Krylov columns, exact rational rank via DomainMatrix over QQ.
 # The moment dimension is invariant under nonorthonormal orbit basis.
 D=DomainMatrix.from_Matrix(C).convert_to(s.QQ);Y=DomainMatrix.from_Matrix(B).convert_to(s.QQ)
 W=Y;prev=0
 for k in range(len(obs)+1):
  _,pivot=W.rref();rank=len(pivot)
  if rank==prev:break
  prev=rank;W=W.extract(range(len(obs)),list(pivot));Y=D*Y;W=W.hstack(Y)
 assert k<=len(obs)
 return dict(n=n,U=U,full_dimension=n*n,retained_dimension=4,eliminated_dimension=n*n-4,symmetry_reduced_eliminated_dimension=len(obs),exact_auxiliary_rank=rank,closure_order=k)
rows=[]
for n,U in it.product([4,6,8,10,12],[0,1,3]):
 row=run(n,U);rows.append(row);print(row,flush=True)
out=dict(rows=rows,scope='Exact rational Krylov rank in reflection-even subspace of supplied two-species Hubbard cycle with opposite two-site boundary. No general formula inferred from finite sample; not a quantum channel or universal spacetime memory.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_cycle_memory_scaling.json').write_text(json.dumps(out,indent=2))
