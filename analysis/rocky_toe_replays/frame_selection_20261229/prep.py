"""Exact optimal determinant streaming statistics, CG branches and memory obstruction."""
import numpy as np
from scipy.linalg import eigh
from fractions import Fraction as F
from math import factorial,comb,log2,sqrt
from itertools import combinations,permutations,product
import json
def parts(n,d,cap=None):
 if n==0:yield ();return
 if d==0:return
 for x in range(min(n,cap or n),1-1,-1):
  for r in parts(n-x,d-1,x):yield (x,)+r
def spec(l,D):
 a=list(l)+[0]*(D-len(l));q=F(1)
 for i in range(D):
  for j in range(i+1,D):q*=F(a[i]-a[j]+j-i,j-i)
 assert q.denominator==1
 return int(q)
def tableaux(l):
 n=sum(l); h=1
 for i,row in enumerate(l):
  for j in range(row):h*=row-j+sum(x>j for x in l[i+1:])
 return factorial(n)//h
def det(A):
 A=[list(r) for r in A];n=len(A);ret=F(1)
 for i in range(n):
  k=next((k for k in range(i,n) if A[k][i]),None)
  if k is None:return F(0)
  if k!=i:A[i],A[k]=A[k],A[i];ret=-ret
  v=A[i][i];ret*=v
  for j in range(i+1,n):
   c=A[j][i]/v
   for k in range(i+1,n):A[j][k]-=c*A[i][k]
 return ret
def hpoly(p,N):
 h=[F(1)]+[F(0)]*N
 for x in p:
  for k in range(1,N+1):h[k]+=x*h[k-1]
 return lambda k:h[k] if k>=0 else F(0)
def stats(p,N):
 d=len(p);h=hpoly(p,N+d);q=[F(0)]*(d+1);q[0]=1;cnt=0;rows=[]
 for n in range(N+1):
  failure=sum(F(tableaux(l))*det([[h(l[i]-i+j) for j in range(len(l))] for i in range(len(l))]) for l in parts(n,d-1))
  assert failure==1-q[d],(n,failure,q[d]);cnt+=1
  if n in [0,1,d,2*d,N]:rows.append(dict(n=n,failure=float(failure)))
  if all(x==F(1,d) for x in p):assert failure==sum(F(comb(n,k))*(F(1,d)**k)*(F(d-1,d)**(n-k)) for k in range(min(d,n+1)))
  t=[F(0)]*(d+1);t[d]=q[d]
  for i in range(d):
   x=p[d-1-i];t[i]+=q[i]*(1-x);t[i+1]+=q[i]*x
  q=t
 return dict(d=d,p=[str(x) for x in p],mean=float(sum(1/x for x in p)),variance=float(sum((1-x)/(x*x) for x in p)),identities=cnt,rows=rows)
def children(l,D):
 a=list(l)+[0]*(D-len(l))
 for i in range(D):
  if i==0 or a[i]<a[i-1]:
   b=a.copy();b[i]+=1
   yield tuple(x for x in b if x),a[i]-i
def entropy(d,N):
 states={():1.};stopped={};H=0.;ET=0.
 for n in range(N):
  out={};ET+=sum(states.values())
  for l,p in states.items():
   for m,_ in children(l,d):
    q=spec(m,d)/(d*spec(l,d));H-=p*q*log2(q)
    if len(m)==d:stopped[m]=stopped.get(m,0.)+p*q
    else:out[m]=out.get(m,0.)+p*q
  states=out
 residual=sum(p*log2(spec(l,d)) for l,p in list(states.items())+list(stopped.items()))
 assert abs(H+residual-ET*log2(d))<1e-8
 return dict(d=d,N=N,expected_steps=ET,failure=sum(states.values()),transcript_bits=H,residual_bits=residual,total_bits=H+residual)
def memories(D,d,n):
 z=[(spec(l,D),l) for l in parts(n,d-1)]
 q,l=max(z);return dict(D=D,d=d,n=n,dimension=q,shape=l,qubits=int(np.ceil(log2(q))),classical_shapes=len(z))
# Full CG isometries using content operator and one selected Young path per shape.
def cg(D,target):
 V=np.eye(D);E=np.zeros((D,D,D,D))
 for i,j in product(range(D),repeat=2):E[i,j,i,j]=1
 path=[];l=()
 for i,row in enumerate(target):
  for a in range(row):path.append(tuple(list(target[:i])+[a+1]))
 assert path[0]==(1,)
 l=(1,); checks=[]
 F0=E.copy()
 for m in path[1:]:
  e=E.shape[-1];X=sum(np.kron(E[i,j],F0[j,i]) for i,j in product(range(D),repeat=2))
  ev,U=eigh(X);child=dict(children(l,D))
  assert m in child
  for x,c in child.items():assert np.count_nonzero(abs(ev-c)<1e-7)==spec(x,D)
  Z=U[:,abs(ev-child[m])<1e-7];assert Z.shape[1]==spec(m,D)
  E=np.array([[Z.T@(np.kron(E[i,j],np.eye(D))+np.kron(np.eye(e),F0[i,j]))@Z for j in range(D)] for i in range(D)])
  V=np.kron(V,np.eye(D))@Z
  checks.append(float(np.linalg.norm(V.T@V-np.eye(Z.shape[1]))));l=m
 return V,E,checks
def signs(p):
 return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def anti(X,D,n,S):
 a=X.reshape((D,)*n+(-1,));out=np.zeros_like(a)
 for p in permutations(range(len(S))):
  axes=list(range(n+1))
  for i,j in enumerate(p):axes[S[i]]=S[j]
  out+=signs(p)*a.transpose(axes)
 return out.reshape(X.shape)/factorial(len(S))
rng=np.random.default_rng(7800)
def extract(D,d,l):
 n=sum(l);B,E,checks=cg(D,l);v=B.shape[1]
 for S in combinations(range(n),d):
  U=anti(B,D,n,S);K=B.T@U;c=np.trace(K)/v
  assert np.linalg.norm(K-c*np.eye(v))<1e-8
  if c>1e-9:break
 assert c>1e-9
 T=U/sqrt(c);assert np.linalg.norm(T.T@T-np.eye(v))<1e-8
 rows=[]
 for _ in range(3):
  W,_=np.linalg.qr(rng.normal(size=(D,d))+1j*rng.normal(size=(D,d)))
  rho=W@W.conj().T/d
  prodR=np.array([[1.]])
  for i in range(n):prodR=np.kron(prodR,rho)
  R=B.T@prodR@B;q=np.trace(R).real;assert abs(q-spec(l,d)/d**n)<1e-8
  R/=q
  C=T.reshape((D,)*n+(v,)).transpose(list(S)+[i for i in range(n) if i not in S]+[n]).reshape(D**d,D**(n-d),v)
  y=np.einsum('abi,ij,cbj->ac',C,R,C.conj(),optimize=True)
  target=np.zeros(D**d,complex)
  for p in permutations(range(d)):
   z=np.array([1.])
   for i in p:z=np.kron(z,W[:,i])
   target+=signs(p)*z/sqrt(factorial(d))
  fid=np.vdot(target,y@target).real;assert fid>1-1e-8
  rows.append(dict(probability=float(q),fidelity=float(fid)))
 return dict(D=D,d=d,l=l,n=n,dim=v,antisym_scalar=float(c),orthogonality=checks,rows=rows)
def memtest(D,d,l):
 n=sum(l);r=d-len(l);B,E,checks=cg(D,l);v=B.shape[1];w=D**r
 Z=np.kron(B,np.eye(w));A=np.zeros((v*w,v*w))
 for S in combinations(range(n+r),d):
  Y=anti(Z,D,n+r,S);A+=Z.T@Y
 ev,U=eigh(A);P=U[:,ev>1e-8]@U[:,ev>1e-8].T
 assert 0<np.trace(P)<v*w
 # Direct numerical algebra commutant: select blocks with nonzero norm, accumulate exact linear constraints.
 blocks=P.reshape(v,w,v,w).transpose(1,3,0,2).reshape(w*w,v,v)
 eye=np.eye(v);G=np.zeros((v*v,v*v));used=0
 for i in range(len(blocks)):
  a=blocks[i]
  C=np.kron(eye,a)-np.kron(a.T,eye)
  G+=C.T@C;used+=1
  if used%min(8,len(blocks))==0 or used==len(blocks):
   eig=eigh(G,eigvals_only=True);null=int(np.count_nonzero(eig<1e-8))
   if null==1:break
 assert null==1,(D,d,l,null)
 return dict(D=D,d=d,l=l,n=n,lookahead=r,dim=v,projector_rank=int(round(np.trace(P))),commutant_nullity=null,blocks_used=used,smallest_positive=float(eig[1]) if v>1 else 0.)
# Known pair determinant streaming subsets: check every permutation amplitude and intermediate Schmidt dimensions.
def known(N):
 for p in permutations(range(N)):
  S=list(range(N));sig=1
  for x in p:
   j=S.index(x);sig*=(-1)**j;S.remove(x)
  assert sig==signs(p)
 return dict(N=N,permutations=factorial(N),pair_bond_dims=[comb(N,k)**2 for k in range(N+1)],peak_qubits=int(np.ceil(2*log2(comb(N,N//2)))))
statsout=[stats([F(1,d)]*d,24) for d in [2,3,4,5,6]]+[stats(p,24) for p in [[F(1,2),F(1,3),F(1,6)],[F(4,7),F(2,7),F(1,7)],[F(1,2),F(1,4),F(1,8),F(1,8)]]]
mem=[memories(D,d,n) for D,d in [(3,2),(4,3),(9,3),(7,4)] for n in [3,10,22,29,60]]
ext=[extract(D,d,l) for D,d,l in [(3,2,(1,1)),(3,2,(2,1)),(3,2,(3,1)),(3,2,(2,2)),(4,3,(1,1,1)),(4,3,(2,1,1))]]
mt=[memtest(D,d,l) for D,d,l in [(3,2,(1,)),(3,2,(2,)),(3,2,(4,)),(4,3,(1,)),(4,3,(2,)),(4,3,(1,1)),(4,3,(2,1)),(4,3,(3,))]]
print(json.dumps(dict(stopping=statsout,entropy=[entropy(d,50) for d in [2,3,4,5]],memory=mem,extract=ext,memory_tests=mt,known=[known(N) for N in range(2,9)]),separators=(',',':')))
