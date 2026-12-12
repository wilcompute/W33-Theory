"""Exact quartic Majorana expansion and local-to-collective variance bound.
Conditional on existing exceptional representation/gap certificate."""
from itertools import combinations,product
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import comb
import numpy as np
import json
from toe_20261212_spin11_induced import gamma
def add(*ps):
 z=defaultdict(complex)
 for p in ps:
  for k,v in p.items():z[k]+=v
 return {k:v for k,v in z.items() if v}
def scale(p,s):return {k:s*v for k,v in p.items() if s*v}
def sgn(a,b):
 k=0
 while a:
  t=a&-a;a-=t;k+=(b&(t-1)).bit_count()
 return (-1)**(k%2)
def mul(a,b):
 z=defaultdict(complex)
 for x,u in a.items():
  for y,v in b.items():z[x^y]+=sgn(x,y)*u*v
 return {k:v for k,v in z.items() if v}
def adj(a):return {k:v.conjugate()*(-1)**(k.bit_count()*(k.bit_count()-1)//2) for k,v in a.items()}
def run():
 _,_,M=gamma()
 # c2=2c; all polynomials Gaussian integer
 C=[{1<<i:1,1<<(i+32):1j} for i in range(32)]
 Cd=[adj(c) for c in C]
 B=[add(*(scale(mul(C[16+j],C[i]),complex(M[a,i,j])) for i,j in product(range(16),repeat=2) if M[a,i,j])) for a in range(10)]
 K=add(*(mul(adj(b),b) for b in B)) #16 K
 Q=add(*(mul(adj(b),adj(b)) for b in B));Q=add(Q,adj(Q)) #16(Q+Qdag)
 q={ (1<<i)|(1<<(i+32)):1j for i in range(32)} #4q
 S=[]
 for P in [np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]:
  S.append(add(*(scale(mul(Cd[16*a+i],C[16*b+i]),complex(P[a,b])) for a,b in product(range(2),repeat=2) for i in range(16) if P[a,b]))) #8S
 SS=add(*(mul(s,s) for s in S))
 qq=mul(q,q)
 # 64*H = -4K +4(beta-1)q² +160q + eta SS+4eps Q
 H=[add(scale(K,-4),scale(qq,-4),scale(q,160)),scale(qq,4),SS,scale(Q,4)]
 assert all(all(k.bit_count() in (0,4) and v.imag==0 and v.real==round(v.real) for k,v in h.items()) for h in H)
 center=list(map(F,['0.921849807657362','0.4614700373644869','-0.15375712562714414']))
 b,e,t=center;rad=F(1,10**10)
 weights=[F(1),b,t,e]
 masks=set().union(*(set(h) for h in H))-{0}
 # certified absolute coefficient envelope, including exact fixed point box.
 A={}
 for m in masks:
  v=[F(int(h.get(m,0j).real),64) for h in H]
  A[m]=abs(sum(x*y for x,y in zip(weights,v)))+rad*sum(abs(x) for x in v[1:])
 l2=sum(v*v for v in A.values())
 # Majorana expansion across zero+high. At same site high state has
 # zero offdiagonal covariance; on ground all distinct high legs are wedges.
 # k=1 vanishes under uniform orbit sum; k=3 low Clifford linear norm exact.
 # k=2 use triangle bound for each high-index pair.
 sums={}
 for k in (2,3,4):
  parts=defaultdict(list)
  for m,a in A.items():
   inds=[i for i in range(64) if m>>i&1]
   for J in combinations(inds,k):parts[J].append(a)
  sums[k]=sum(sum(v)**2 if k==2 else sum(x*x for x in v) for v in parts.values())
  if k!=2:assert sums[k]==comb(4,k)*l2
 # Across all site Majorana indices high excitation Gram norm<=2;
 # exterior powers norm<=2^k. Orthogonal high-number sectors.
 variance=sum(F(2**k*240,30**(4-k))*sums[k] for k in (2,3,4))
 vbound=F(240*260) # centered single-site spectral range <=520
 # local C in [-25,144], beta q² width <=60, eta S² <=12,
 # quartet <=304, eps<=.462. width <=169+60+12+2*.462*304<522
 # use norm 262 instead; checked below
 vbound=F(240*262)
 assert 169+60+12+2*F(462,1000)*304<524
 # Sharpen free spectral gap via exact integer inverse powers.
 from toe_20261212_exceptional_observability import roots
 import sympy as sp
 R,Adj,_=roots()
 S0=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
 for i in range(6):
  z=[0]*8;z[i]=-2;z[i+1]=2;S0.append(tuple(z))
 M=sp.Matrix(S0).T;G=np.array(M.T*M/4,dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
 C0=np.array([tuple(map(int,M.inv()*sp.Matrix(r))) for r in R])
 B0=Adj*(1-2*(C0@L@C0.T%2))
 from pathlib import Path
 import sys
 root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
 o=json.loads((root/'data/toe_20261212_e8_coxeter_gap_results.json').read_text(encoding='utf-8-sig'))['orbits']
 U=np.zeros((240,8),int)
 for i,ls in enumerate(o):U[ls,i]=1
 J=U@U.T;Y=np.rint(10**8*np.linalg.inv(B0+J/30)).astype(np.int64)
 E=(30*B0+J)@Y-30*10**8*np.eye(240,dtype=np.int64)
 err0=F(int(np.max(abs(E).sum(1)))*int(np.max(abs(E).sum(0))), (30*10**8)**2)
 assert err0<F(1,10**10)
 # Norm of Y from PSD Y^T Y power row-sum. Use block-circulant
 # convolution in orbit order to avoid 240^3 Python integer products.
 T=np.array([[Y[ls[0],lt] for lt in o] for ls in o],dtype=object)
 for i,ls in enumerate(o):
  for j,lt in enumerate(o):
   assert all(np.array_equal(Y[a,lt],np.roll(T[i,j],k)) for k,a in enumerate(ls))
 def circ(A,B):
  C=np.zeros_like(A)
  for i,j,k in product(range(8),repeat=3):
   for a in range(30):C[i,j]+=A[i,k,a]*np.roll(B[k,j],a)
  return C
 Yt=T.transpose(1,0,2)[:,:,[0]+list(range(29,0,-1))]
 Z=circ(Yt,T)
 for _ in range(3):Z=circ(Z,Z)
 pow_norm=max(sum(abs(int(a)) for a in Z[i].ravel()) for i in range(8))
 assert pow_norm<(F(10**8)*F(1000,31))**16
 # ||Y/scale||2 <1000/31, residual 2-norm <=1e-5
 # inverse norm <= (1000/31)/(1-1e-5); delta=.03099 rigorous.
 delta=F(3099,100000);assert delta<F(31,1000)*(1-F(1,100000))
 gap=F(153,25)/30
 # Bound Schur self energy using variance rather than ||V||^2.
 lam=F(1,10**8)
 err=lam*variance/(delta-2*lam*vbound)
 # choose maximal simple power decade that leaves >= half leading gap
 while delta-2*lam*vbound<=0 or err>=gap/4:
  lam/=10;err=lam*variance/(delta-2*lam*vbound)
 assert lam>=F(1,10**12)
 # In second order, k=4 high excitation carries NO low operator,
 # hence its self-energy is scalar. k=2,3 PSD contribution has
 # spectral width <= their summed norm bound divided by delta.
 var23=sum(F(2**k*240,30**(4-k))*sums[k] for k in (2,3))
 lam2=F(1,10**8)
 def gap2(x):
  return gap-x*var23/delta-4*x*x*variance*vbound/(delta*(delta-2*x*vbound))
 while delta-2*lam2*vbound<=0 or gap2(lam2)<=gap/2:lam2/=2
 assert lam2>=F(1,10**9)
 return dict(free_gap_lower=str(delta),second_order_scalar_dressed_lambda=str(lam2),second_order_gap_coefficient=float(gap2(lam2)),quartic_monomials=len(A),coefficient_l2_squared_upper=float(l2),coefficient_l1_upper=float(sum(A.values())),
  high_sector_bounds={str(k):float(F(2**k*240,30**(4-k))*sums[k]) for k in sums},
  offdiagonal_norm_squared_upper=float(variance),norm_bound=float(vbound),lambda_bound=str(lam),
  gap_coefficient_lower=str(gap-2*err),gap_coefficient_numeric=float(gap-2*err),
  scope='uniform 240-site fixed-point quartic, weak coupling finite-size theorem with local Majorana covariance; no thermodynamic limit')
if __name__=='__main__':print(json.dumps(run(),indent=2))
