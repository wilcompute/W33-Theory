"""Finite-storage exact determinant collision engine; all arithmetic exact except dense CG and entropy."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb,log2,ceil
import numpy as np
from scipy.linalg import eigh
import json

@lru_cache(None)
def dim(l,D):
 a=l+(0,)*(D-len(l)); x=F(1)
 for i in range(D):
  for j in range(i+1,D):x*=F(a[i]-a[j]+j-i,j-i)
 assert x.denominator==1
 return x.numerator

def childs(l,d):
 a=l+(0,)*(d-len(l))
 for i in range(d):
  if i==0 or a[i]<a[i-1]:
   b=list(a);b[i]+=1
   yield tuple(v for v in b if v),a[i]-i

def shape_list(d,M):
 return [tuple(x for x in a if x) for a in product(range(M+1),repeat=d-1) if tuple(sorted(a,reverse=True))==a]

def moves(l,d,M):
 for mu,c in childs(l,d):
  p=F(dim(mu,d),d*dim(l,d))
  success=len(mu)==d
  clip=mu[0]>M
  yield (mu,l if clip else mu,p,success,clip)

def ceil_log(x,b):
 k=0;t=1
 while t<x:k+=1;t*=b
 return k

def failopt(n,d):
 return sum(F(comb(n,j)*(d-1)**(n-j),d**n) for j in range(min(n+1,d)))

def erasure(p,level):
 for _ in range(level):p=p*p*(3-2*p)
 return p

def calc(d,D,M,horizons=(10,22,36,50),level=3,p_loss=.1):
 S=shape_list(d,M);S.sort(key=sum,reverse=True)
 maxshape=max(S,key=lambda l:dim(l,D))
 qmax=F((d-1)*(M+d),d*(M+d-1))
 U={}; W={}; T={};H={};G={};R={}; A={}; B={};N={}
 qlog=[]
 pL=erasure(p_loss,level)
 hazard_checks=0
 for l in S:
  m=list(moves(l,d,M))
  assert sum(x[2] for x in m)==1
  selfp=sum(x[2] for x in m if x[4]);assert selfp<=qmax
  qlog.append((selfp,l))
  grow=sum(p for mu,_,p,*_ in m if len(mu)>len(l))
  ell=len(l);assert grow>=F(d-ell,d*(ell+1));hazard_checks+=1
  st=0;sv=0;sh=0;sg=0;sr=0;successful=F(0)
  # recursive quantities: T mean, W second moment, H transcript, G clipping conditional entropy,
  # R final residual entropy, N expected memory-trit exposure; A/B protected success and attempt length
  memory_trits=ceil_log(dim(l,D),3)
  surv=(1-pL)**memory_trits # memory loss at start of every attempted collision (incoming pristine)
  ps=0.;cost=0.
  for mu,new,p,success,clip in m:
   f=float(p)
   sh-=f*log2(f)
   if clip:sg+=f*log2(dim(mu,d)/dim(l,d));continue
   if success:
    sr+=f*log2(dim(mu,d));successful+=p;ps+=f
   else:
    st+=p*T[new];sv+=p*W[new];sh+=f*H[new];sg+=f*G[new];sr+=f*R[new]
    ps+=f*A[new];cost+=f*B[new]
  z=1-selfp
  T[l]=(1+st)/z
  W[l]=(2*T[l]-1+sv)/z
  H[l]=sh/float(z);G[l]=sg/float(z);R[l]=sr/float(z)
  assert abs(H[l]+G[l]+R[l]-(float(T[l])*log2(d)+log2(dim(l,d))))<1e-8
  A[l]=surv*ps/(1-surv*float(selfp))
  B[l]=surv*(1+cost)/(1-surv*float(selfp))
  N[l]=(memory_trits+sum(float(p)*N[new] for _,new,p,success,clip in m if not success and not clip))/float(z)
 assert max(qlog)[0]==qmax
 assert sum(x==qmax for x,_ in qlog)==1 and max(qlog)[1]==(M,)*(d-1)
 acc=d*(d+1)*sum(F(1,i) for i in range(1,d+1))-d*d
 assert d*d<=T[()]<=acc
 assert T[()]-d*d<=acc*failopt(M,d)
 if M==1:assert T[()]==acc
 # exact finite prefix trajectories; same law as optimal for n<=M.
 state={():F(1)};rows={}
 for n in range(max(horizons)+1):
  failure=sum(state.values())
  if n<=M:assert failure==failopt(n,d)
  assert failure>=failopt(n,d)
  if n in horizons:rows[str(n)]=float(1-failure)
  out={}
  for l,w in state.items():
   for _,new,p,success,_ in moves(l,d,M):
    if not success:out[new]=out.get(new,0)+w*p
  state=out
 return dict(d=d,D=D,M=M,states=len(S),mean=float(T[()]),mean_exact=str(T[()]),variance=float(W[()]-T[()]**2),tail_ratio=str(qmax),worst_memory_dimension=dim(maxshape,D),worst_shape=maxshape,qubits=ceil_log(dim(maxshape,D),2),qutrits=ceil_log(dim(maxshape,D),3),hazard_checks=hazard_checks,transcript_bits=H[()],clipped_conditional_entropy_bits=G[()],residual_bits=R[()],input_bits=float(T[()])*log2(d),horizons=rows,logical_erasure_probability=pL,encoded_level=level,physical_erasure_probability=p_loss,protected_success=A[()],protected_attempt_consumption=B[()],protected_restart_consumption=B[()]/A[()],ideal_memory_trit_ticks=N[()])

# A dense explicit Pieri test: construct the irrep matrices inductively by the content operator.
def initial(D):
 E=np.zeros((D,D,D,D))
 for i,j in product(range(D),repeat=2):E[i,j,i,j]=1
 return E,np.eye(D)
def grow(E,D,l,mu):
 n=E.shape[-1];F0,_=initial(D)
 X=sum(np.kron(E[i,j],F0[j,i]) for i,j in product(range(D),repeat=2))
 ev,U=eigh(X);cs=dict(childs(l,D))
 for x,c in cs.items():assert np.count_nonzero(abs(ev-c)<1e-7)==dim(x,D)
 Z=U[:,abs(ev-cs[mu])<1e-7]
 EE=np.array([[Z.T@(np.kron(E[i,j],np.eye(D))+np.kron(np.eye(n),F0[i,j]))@Z for j in range(D)] for i in range(D)])
 return EE,Z
def irrep(D,l):
 E,V=initial(D);old=(1,)
 pp=[]
 for i,row in enumerate(l):
  pp.extend(tuple(list(l[:i])+[a]) for a in range(1,row+1))
 for mu in pp[1:]:
  E,Z=grow(E,D,old,mu);V=np.kron(V,np.eye(D))@Z;old=mu
 return E,V
def dense(D,d,l,seed):
 g=np.random.default_rng(seed);E,V=irrep(D,l);mu=(l[0]+1,)+l[1:];_,Z=grow(E,D,l,mu);n=dim(l,D)
 W,_=np.linalg.qr(g.normal(size=(D,d))+1j*g.normal(size=(D,d)))
 rho=W@W.conj().T/d
 R=np.ones((1,1),complex)
 for i in range(sum(l)):R=np.kron(R,rho)
 A=V.T@R@V;A/=np.trace(A)
 C=Z.T@np.kron(A,rho)@Z;p=np.trace(C).real
 assert abs(p-float(F(dim(mu,d),d*dim(l,d))))<1e-9
 C/=p
 joint=(Z@C@Z.T).reshape(n,D,n,D)
 old=np.trace(joint,axis1=1,axis2=3)
 discarded=np.trace(joint,axis1=0,axis2=2)
 ro=np.linalg.norm(old-A);rd=np.linalg.norm(discarded-rho)
 assert max(ro,rd)<1e-8
 # verify mutual information; conditional entropy is log dim(mu,d)-log dim(l,d).
 mi=log2(dim(l,d))+log2(d)-log2(dim(mu,d))
 return dict(D=D,d=d,l=l,mu=mu,probability=p,old_memory_residual=float(ro),discarded_residual=float(rd),discard_mutual_information_bits=mi)

def main():
 data=[calc(d,D,M) for d,D,Ms in [(2,3,[1,2,4,8]),(3,4,[1,2,3,4,6,8,12]),(3,9,[1,2,3,4,6,8,12]),(4,6,[1,2,3,4,6]),(5,7,[1,2,3,4])] for M in Ms]
 densechecks=[dense(D,d,l,seed) for D,d,l in [(3,2,(1,)),(3,2,(2,)),(4,3,(1,)),(4,3,(1,1)),(4,3,(2,)),(4,3,(2,1)),(4,3,(2,2))] for seed in (11,22)]
 print(json.dumps(dict(rows=data,dense_checks=densechecks),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()
