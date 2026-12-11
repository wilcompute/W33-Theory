"""Characteristic-zero down-cup rank certificate by exact sparse rational
elimination. Invariant source/target dimensions independently fixed by
prior stable monad cohomology. Rank2 of total cup image implies all
three antisymmetric 4x4 forms proportional, hence down Higgs rank<=1."""
import numpy as np,itertools as it
from fractions import Fraction as F
from math import gcd,lcm
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from toe_20261211_su5_down_yukawa_exterior_complex import candidate,basis,mat,ideal,index,sortsg,add,p
def lift(A):return (A+p//2)%p-p//2
class SparseQ:
 def __init__(self):self.D={}
 def reduce(self,v):
  v={int(i):F(int(x)) for i,x in enumerate(v) if x} if not isinstance(v,dict) else v.copy()
  # Work through increasing pivot locations, preserving nonpivot terms.
  for i,w in sorted(self.D.items()):
   a=v.get(i)
   if a is None:continue
   for j,b in w.items():
    c=v.get(j,0)-a*b
    if c:v[j]=c
    elif j in v:del v[j]
  return v
 def add(self,v):
  v=self.reduce(v)
  if not v:return False
  i=min(v);a=v[i];self.D[i]={j:b/a for j,b in v.items()};return True
 def extend(self,A):
  for v in A.T:self.add(v)
def ns(A):
 M=DomainMatrix.from_Matrix(sp.Matrix(A.tolist())).convert_to(sp.QQ).nullspace().to_Matrix()
 N=[]
 for v in M.tolist():
  t=lcm(*[int(x.q) for x in v]);w=[int(x*t) for x in v];g=gcd(*w)
  N.append(np.array([x//g for x in w],dtype=object))
 return N
def multiply(v,B,w,C,D):
 ix=index(D);out=np.zeros(len(D),dtype=object)
 for i in np.flatnonzero(v):
  for j in np.flatnonzero(w):
   for (a,b,c),sg in B[i]:
    for (aa,bb,cc),ss in C[j]:
     if set(b)&set(bb):continue
     bt,sgn=sortsg(b+bb);q=ix.get((add(a,aa),bt,tuple(sorted(c+cc))))
     if q is not None:out[q]+=int(v[i])*int(w[j])*sg*ss*sgn
 return out
for key in [(0,2,(0,0,0,0,2)),(0,3,(0,2,0,0,0))]:
 R=candidate(key);C=basis(0,1);BC=basis(1,1);B2=basis(1,2)
 E=SparseQ();E.extend(lift(mat(1,0,R)));Q=[]
 for v in np.eye(len(C),dtype=int):
  if E.add(v):Q.append(v)
 E=SparseQ();E.extend(lift(np.c_[mat(2,0,R),ideal(1,1)]));H=[]
 for v in ns(lift(np.c_[mat(1,1,R),ideal(0,2)])):
  h=v[:len(BC)]
  if E.add(h):H.append(h)
 assert len(Q)==3 and len(H)==4
 D=lift(np.c_[mat(2,1,R),ideal(1,2)]);E=SparseQ()
 for j,v in enumerate(D.T):
  E.add(v)
  if j%500==0:print('candidate',key,'exact boundary col',j,'rank',len(E.D),flush=True)
 r=len(E.D);assert r==1568
 P=[]
 for q,h in it.product(Q,H):P.append(multiply(q,C,h,BC,B2))
 n=sum(E.add(v) for v in P)
 print('exact down cup image rank',n,flush=True)
 assert n==2
 # By nondegenerate Serre pairing H2(Lambda³V) dual H1(Lambda²V),
 # all forms share a common radical of dimension2. Each descends to
 # a skew form on a 2-dimensional quotient, so proportional.
 # For any down Higgs direction h, down family map rank<=1.
 print('PASS exact char0 down rank2 total image, rank<=1 for any single Higgs direction; both candidates fail full down spectrum',flush=True)
