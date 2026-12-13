"""Higher leading Yukawa obstructions in the necessary quadratic ideal (exact Q)."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_cubic_yukawa_ideal.py').read_text(encoding='utf-8').split('# Build necessary quadratic ideal')[0])
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
import sys
d=int(next((x.split('=')[1] for x in sys.argv if x.startswith('--d=')),2));assert d in (2,3)
n=d+2
# Coordinates a_i f_{j1}...f_{jd} r_k.
fs=list(combinations_with_replacement(range(6),d));coords=list(it.product(range(4),fs,range(9)));idx={k:i for i,k in enumerate(coords)}
# Quadratic obstruction equations as sparse polynomial maps.
qgroups=[]
for U,V,i,j in [(aa,ff,0,1),(aa,rr,0,2),(ff,rr,1,2)]:
 tab={(u,v):pmat(mixed(a,b)) for u,a in enumerate(U) for v,b in enumerate(V)}
 keys=sorted(set().union(*(x.keys() for x in tab.values())))
 qgroups.append([{(u,v):Fraction(tab[u,v][key]) for u,v in tab if tab[u,v].get(key,0)} for key in keys])
basis={}
def reduce0(row,add=False):
 row={k:Fraction(v) for k,v in row.items() if v}
 while row:
  p=min(row);c=row[p]
  if p not in basis:
   if add:basis[p]={k:v/c for k,v in row.items()}
   return row
  for k,v in basis[p].items():
   w=row.get(k,0)-c*v
   if w:row[k]=w
   else:row.pop(k,None)
 return {}
# Multiply by complementary monomials; no factorial multiplicity.
for q in qgroups[0]:
 for rest,k in it.product(combinations_with_replacement(range(6),d-1),range(9)):
  reduce0({idx[u,tuple(sorted((v,)+rest)),k]:c for (u,v),c in q.items()},True)
for q in qgroups[1]:
 for rest in fs:reduce0({idx[u,rest,k]:c for (u,k),c in q.items()},True)
for q in qgroups[2]:
 for u,rest in it.product(range(4),combinations_with_replacement(range(6),d-1)):
  reduce0({idx[u,tuple(sorted((v,)+rest)),k]:c for (v,k),c in q.items()},True)
print('degree',n,'monomials',len(coords),'ideal rank',len(basis),flush=True)
entry=[(0,2),(1,2)] if d==2 else [(2,2)]
def leading(A):
 As=[{},A]
 for k in range(2,n+1):
  o=addmat(*[(1,productmat(As[i],As[k-i])) for i in range(1,k)])
  As.append(rawprim(o,lambda q:line(*q)))
 mods=[([dual(a) for a in As],s,dK) for s in starts]+[([liftw(a) for a in As],h0,deg2)]
 jets=[]
 for Ws,s,K in mods:
  jj=[s]
  for k in range(1,n+1):
   o=addmat(*[(1,ob(Ws[i],jj[k-i],K)) for i in range(1,k+1)])
   jj.append(rawprim(o,K))
  jets.append(jj)
 ans=[]
 for i,j in entry:
  o=({}, {})
  for a in range(n+1):
   for b in range(n+1-a):o=plus((1,o),(1,cup(jets[i][a],jets[j][b],jets[3][n-a-b])))
  ans.append(sum(P(o,(0,0,0,0))[1].values()))
 return tuple(map(Fraction,ans))
def addvec(*terms):return tuple(sum(c*v[i] for c,v in terms) for i in range(len(entry)))
coeffs=[{} for _ in entry]
for u,k in it.product(range(4),range(9)):
 def ev(*f):
  A=addmat((1,aa[u]),(1,rr[k]),*[(c,ff[j]) for j,c in f])
  return leading(A)
 diag=[ev((i,1)) for i in range(6)]
 tab={(i,)*d:diag[i] for i in range(6)}
 sums={}
 for i,j in it.combinations(range(6),2):
  s=ev((i,1),(j,1));sums[i,j]=s
  a=addvec((1,s),(-1,diag[i]),(-1,diag[j]))
  if d==2:tab[i,j]=a
  else:
   t=ev((i,1),(j,-1));b=addvec((1,t),(-1,diag[i]),(1,diag[j]))
   tab[i,i,j]=addvec((Fraction(1,2),a),(Fraction(-1,2),b))
   tab[i,j,j]=addvec((Fraction(1,2),a),(Fraction(1,2),b))
 if d==3:
  for i,j,l in it.combinations(range(6),3):
   tab[i,j,l]=addvec((1,ev((i,1),(j,1),(l,1))),(-1,sums[i,j]),(-1,sums[i,l]),(-1,sums[j,l]),(1,diag[i]),(1,diag[j]),(1,diag[l]))
 assert set(tab)==set(fs)
 for f,v in tab.items():
  for i,c in enumerate(v):
   if c:coeffs[i][idx[u,f,k]]=c
 print('block',u,k,'nz',[len(c) for c in coeffs],flush=True)
rest=[reduce0(c) for c in coeffs]
out=dict(order=n,entries=entry,monomials=len(coords),quadratic_ideal_rank=len(basis),quotient_dimension=len(coords)-len(basis),
 nonzero_polynomial_coefficients=list(map(len,coeffs)),remainder_nonzero_coefficients=list(map(len,rest)),
 ideal_membership=[not r for r in rest],coefficients=[{str(k):str(v) for k,v in c.items()} for c in coeffs],
 remainder=[{str(k):str(v) for k,v in c.items()} for c in rest],
 scope='minimal charge-required order for entries with one/two matter3 classes; exact shifted component independent of F, no extra middle arrows at minimum. Necessary quadratic ideal membership proves vanishing at this order only.')
print({k:v for k,v in out.items() if k not in ('coefficients','remainder')},flush=True)
(Path(__file__).resolve().parents[1]/'data'/('toe_20261213_yukawa_ideal_order'+str(n)+'.json')).write_text(json.dumps(out,indent=2),encoding='utf-8')
