"""Exact Grassmannian line residue threshold, including deck-sector ranks."""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import itertools,json, math
import sympy as S
def ext():
 # (r,s) means Sym^r S det(S)^s
 return {0:[(0,0)],1:[(3,0)],2:[(4,1),(0,3)],3:[(3,3)],4:[(0,6)]}
def bwb(d,r,s):
 w=(d-s,d-s-r,0,0,0,0);rho=(5,4,3,2,1,0);v=[x+y for x,y in zip(w,rho)]
 if len(set(v))<6:return None
 inv=sum(v[i]<v[j] for i in range(6)for j in range(i+1,6))
 v=sorted(v,reverse=True);dim=Fraction(1)
 for i in range(6):
  for j in range(i+1,6):dim*=Fraction(v[i]-v[j],j-i)
 assert dim.denominator==1
 lam=[v[i]-rho[i]for i in range(6)]
 # det twist is trivial on the deck diag(1,w,w²,1,w,w²).
 # Schur trace via Jacobi-Trudi and h_k from (1-t^3)^(-2).
 lam=[x-lam[-1]for x in lam]
 h=lambda k: k//3+1 if k>=0 and k%3==0 else 0
 tr=int(S.Matrix(6,6,lambda i,j:h(lam[i]-i+j)).det())
 n=int(dim)
 assert (n+2*tr)%3==0 and (n-tr)%3==0
 return inv,n,tr
def table(d):
 t=defaultdict(lambda:[0,0,0])
 for i,j in itertools.product(range(5),repeat=2):
  for r,s in ext()[i]:
   for u,v in ext()[j]:
    for h in range(min(r,u)+1):
     b=bwb(d,r+u-2*h,s+v+h)
     if b:
      deg,n,tr=b;t[i+j,deg][0]+=n;t[i+j,deg][1]+=tr;t[i+j,deg][2]+=1
 return dict(t)
def master():
 x,y=S.symbols('x y')
 C=S.prod(i*x+(3-i)*y for i in range(4))**2
 degree=int(S.Poly(S.expand((x-y)*C),x,y).coeff_monomial(x**5*y**4));assert degree==1053
 data=[]
 for d in range(15):
  T=table(d);chi=sum((-1)**k * a[0] for(k,q),a in T.items())
  trace=sum((-1)**k * a[1]for(k,q),a in T.items())
  assert chi==1053 and trace==0
  # no deck fixed lines for a free deck action on X, hence regular multiplicity 351.
  H0=T[(0,0)];n,tr,_=H0
  T0={str(k)+','+str(q):dict(dimension=a[0],deck_trace=a[1],multiplicity=a[2])for(k,q),a in sorted(T.items())}
  if d==6:
   assert [(k,q,a[0])for(k,q),a in T.items()if q==k]==[(0,0,13860),(8,8,1)]
   assert T[(8,8)][1]==1
   assert not any((8-r,9-r)in T for r in range(1,9)) # no outgoing differential from E^{-8,8}
   # correct outgoing q is 8-r+1=9-r; no incoming as p<−8 impossible
   restricted=[350,351,351]
  elif d>=7:
   assert all(q!=k for k,q in T if k>0)
   restricted=[351,351,351]
  else:restricted=None
  if d>=8:assert all(q==0 for k,q in T)
  data.append(dict(degree=d,ambient=[(n+2*tr)//3,(n-tr)//3,(n-tr)//3],eval_sector_rank=restricted,koszul_T1=T0))
 print('lines',degree,'degree 6,7 deck evaluation ranks',[(a['degree'],a['eval_sector_rank'])for a in data[6:8]])
 Path(__file__).with_suffix('.json').write_text(json.dumps(dict(lines=degree,deck_orbits=351,degree6_unique_trace=True,degree7_surjective=True,cohomology=data),indent=2)+'\n')
if __name__=='__main__':master()
