"""Nonlinear polynomial Ashtekar constraint bracket in exact spectral arithmetic.
Euclidean densitized-lapse convention; no Lorentzian reality or full finite closure."""
import json
from itertools import product
import numpy as np
import sympy as sp
def run():
 eps=np.zeros((3,3,3),dtype=np.int64)
 for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:eps[i,j,k]=1;eps[i,k,j]=-1
 rows=[]
 for N in (5,7,9,13,17):
  p=next(x for x in range(1000,5000) if (x-1)%N==0 and sp.isprime(x))
  z=next(x for x in range(2,p) if pow(x,N,p)==1 and all(pow(x,N//q,p)!=1 for q in range(2,N+1) if N%q==0))
  inv=pow(N,-1,p);D=np.array([[inv*sum(k*pow(z,((i-j)*k)%N,p) for k in range(-(N//2),N//2+1))%p for j in range(N)] for i in range(N)],dtype=np.int64)
  grid=np.array(list(product(range(N),repeat=3)))
  rng=np.random.default_rng(1412);errors=[]
  for rep in range(3):
   def field(shape):
    X=np.zeros((N,N,N)+shape,dtype=np.int64)
    for k in product((-1,0,1),repeat=3):
     f=np.array([pow(z,int(v)%N,p) for v in grid@np.array(k)]).reshape((N,N,N)+(1,)*len(shape))
     X=(X+f*rng.integers(0,p,size=shape))%p
    return X
   A,E=field((3,3)),field((3,3));n,m=field(()),field(())
   def derivative(a,axis):
    return np.moveaxis(np.tensordot(D,np.moveaxis(a,axis,0),axes=1)%p,0,axis)
   dA=np.stack([derivative(A,i) for i in range(3)],axis=-3)
   F=(dA-dA.swapaxes(-3,-2)+np.einsum('kij,...ai,...bj->...abk',eps,A,A))%p
   V=np.einsum('...bi,...abi->...a',E,F)%p
   Q=np.einsum('...ai,...bi->...ab',E,E)%p
   U=np.einsum('ijk,...ai,...bj->...abk',eps,E,E)%p
   W=np.einsum('ijk,...bj,...abk->...ai',eps,E,F)%p
   def grad(lapse):
    X=lapse[...,None,None,None]*U%p
    da=-sum(derivative(X[...,a,:,:],a) for a in range(3))
    da-=np.einsum('kij,...ai,...abj->...bk',eps,A,X)
    de=lapse[...,None,None]*W
    return da%p,de%p
   an,en=grad(n);am,em=grad(m)
   lhs=int((an*em-en*am).sum())%p
   S=np.einsum('...ab,...b->...a',Q,np.stack([(n*derivative(m,i)-m*derivative(n,i))%p for i in range(3)],axis=-1))%p
   rhs=-int((S*V).sum())%p
   err=(lhs-rhs)%p;errors.append(err)
   if N>=9:assert err==0,(N,rep,lhs,rhs)
  rows.append(dict(grid=N,prime=p,HH_defects=errors))
 # exact first-class linearization at nonzero k in Euclidean A,E phase space.
 # Paired +/- momentum coordinates, Gauss gradient of E plus commutator A.
 lin=[]
 for k in [(1,0,0),(1,2,3),(0,2,-1),(3,4,5)]:
  def mat(k):
   G=np.zeros((3,18),int);V=np.zeros((3,18),int);H=np.zeros((1,18),int)
   for i,a,j in product(range(3),repeat=3):
    G[i,3*a+j]+=eps[i,j,a];G[i,9+3*a+j]+=k[a]*int(i==j)
   for a,b,j in product(range(3),repeat=3):
    V[a,3*b+j]+=k[a]*int(j==b)-k[b]*int(j==b)*0 # subtract k_b A_a^b separately
    V[a,3*a+b]-=k[b]*int(j==0)
    H[0,3*b+j]+=eps[a,b,j]*k[a]
   return np.vstack([G,V,H])
  C=mat(k);Cminus=mat(tuple(-i for i in k));J=np.block([[np.zeros((9,9),int),np.eye(9,dtype=int)],[-np.eye(9,dtype=int),np.zeros((9,9),int)]])
  assert not (C@J@Cminus.T).any(),C@J@Cminus.T
  rank=sp.Matrix(C).rank();assert rank==7
  lin.append(dict(momentum=k,constraint_rank=rank,physical_canonical_pairs=9-rank))
 return dict(nonlinear_HH=rows,linearized=lin,scope='polynomial continuum Euclidean Ashtekar constraints sampled with alias-free low modes; exact finite-field bracket check, not nonlinear full finite lattice first-class algebra or Lorentzian GR')
if __name__=='__main__':print(json.dumps(run(),indent=2))
