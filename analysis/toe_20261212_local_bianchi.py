"""Exact local nonabelian cube holonomy identity and linear BF mode count."""
from fractions import Fraction as F
from itertools import product,permutations
import json
import numpy as np
from toe_20261212_exceptional_observability import modular_rank
def mul(a,b):
 w,x,y,z=a;v,p,q,r=b
 return (w*v-x*p-y*q-z*r,w*p+x*v+y*r-z*q,w*q-x*r+y*v+z*p,w*r+x*q-y*p+z*v)
def inv(a):return (a[0],-a[1],-a[2],-a[3])
I=(F(1),F(0),F(0),F(0))
def run():
 rng=np.random.default_rng(1212);V=list(product(range(2),repeat=3));directions={}
 for v in V:
  for i in range(3):
   if v[i]==0:directions[v,i]=list(map(int,rng.integers(-2,3,3)))
 perm=[(0,1,2),(1,0,2),(1,2,0),(2,1,0),(2,0,1),(0,2,1)]
 rows=[]
 for t in map(F,['1/10','1/20','1/40','1/80']):
  links={}
  for k,v in directions.items():
   norm=sum(a*a for a in v);den=1+t*t*norm
   links[k]=((1-t*t*norm)/den,*(2*t*a/den for a in v))
   assert mul(links[k],inv(links[k]))==I
  def path(p):
   x=[0,0,0];a=I
   for i in p:a=mul(a,links[tuple(x),i]);x[i]=1
   return a
  P=list(map(path,perm));faces=[mul(P[i],inv(P[(i+1)%6])) for i in range(6)]
  z=I
  for h in faces:z=mul(z,h)
  assert z==I
  naive=[sum(h[i] for h in faces) for i in (1,2,3)]
  assert any(naive)
  rows.append(dict(t=str(t),transported_Bianchi_exact=True,additive_curvature_residual=float(max(abs(v) for v in naive))))
 # At trivial flat connection, linearized Gauss and plaquette maps
 # are tensor product of scalar coboundary with Lie algebra.
 ranks=[]
 for n in (2,3,4):
  V=list(product(range(n),repeat=3));idx={v:i for i,v in enumerate(V)};m=len(V)
  def shift(v,i):
   z=list(v);z[i]=(z[i]+1)%n;return tuple(z)
  D=np.zeros((3*m,m),int);C=np.zeros((3*m,3*m),int)
  for v in V:
   a=idx[v]
   for i in range(3):D[3*a+i,a]-=1;D[3*a+i,idx[shift(v,i)]]+=1
   for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
    r=3*a+k;C[r,3*a+i]+=1;C[r,3*idx[shift(v,i)]+j]+=1
    C[r,3*idx[shift(v,j)]+i]-=1;C[r,3*a+j]-=1
  assert not (C@D).any()
  r0=modular_rank(D);r1=modular_rank(C)
  assert r0==m-1 and r1==2*m-2
  ranks.append(dict(n=n,vertices=m,gauss_rank_SU2=3*r0,flatness_rank_SU2=3*r1,
    linearized_global_canonical_pairs=3*(3*m-r0-r1),local_propagating_pairs=0))
 return dict(holonomy_tests=rows,linearized_BF=ranks,
  scope='exact local group-valued Bianchi identity and SU2 BF constraint rank at trivial flat connection; topological comparator, not nonlinear spin-two gravity or generic moduli count')
if __name__=='__main__':print(json.dumps(run(),indent=2))
