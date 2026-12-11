#!/usr/bin/env python3
"""Exact algebraic PPT dual certificate for distance-three obstruction.
The dual is found numerically, then converted to a rational Gram matrix
and certified positive by exact integer interval diagonal dominance.
Scope: selected H=C6 character and Pauli embedding; not every 6-qubit code.
"""
import numpy as np,itertools as it
import cvxpy as cp
from scipy.sparse import coo_matrix
from math import lcm
from toe_20261211_d4_reference_phase_lift import U,D,Ra,P1,P2,h,power,basis,lk,mult,e
# Exact Gaussian integer array operations, split real/imag; complex arrays
# only store small integers. Every matrix product here has bound <2^53.
def gi(x):
 x=np.asarray(x);assert np.allclose(x.real,np.rint(x.real),atol=1e-9) and np.allclose(x.imag,np.rint(x.imag),atol=1e-9)
 return np.rint(x.real).astype(np.int64)+1j*np.rint(x.imag).astype(np.int64)
def mul(a,b):
 # Q(sqrt3,i) arrays represented as pairs.
 return (a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def dot(a,b):
 return (a[0]@b[0]+3*a[1]@b[1],a[0]@b[1]+a[1]@b[0])
def adj(a):return tuple(x.conj().T for x in a)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def zero(a):return not any(np.any(x) for x in a)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def val(a):return a[0]+np.sqrt(3)*a[1]
P=gi(P1);Z=gi(P2)
# Recover and check the exact subgroup representation in Gaussian halves.
D2={k:gi(2*D[tuple(Ra[k])]) for k in h}
assert np.array_equal(D2[e],2*np.eye(2))
for k,l in it.product(h,repeat=2):
 assert np.array_equal(D2[k]@D2[l],2*D2[mult[k,l]])
 assert np.array_equal(np.argmax(U[k],axis=0)[np.argmax(U[l],axis=0)],np.argmax(U[mult[k,l]],axis=0))
assert np.array_equal(P@P,np.eye(64)) and np.array_equal(Z@Z,np.eye(64)) and np.array_equal(P@Z,-Z@P)
def projection(i):
 z=np.eye(64,dtype=int)[:,i]+Z[:,i];v=np.stack([z,P@z],axis=1)
 out=[np.zeros_like(v),np.zeros_like(v)]
 for k in h:
  q=gi(2*D[tuple(Ra[k])].conj().T)
  y=U[k]@v@q
  c=power[k]%3;a,b=[(2,0),(-1,-1j),(-1,1j)][c]
  out[0]+=a*y;out[1]+=b*y
 return tuple(gi(x) for x in out)
F=[projection(i) for i in [0,1,2,3,4,6,7,18,22,23]]
# Conservative intermediate integer magnitude bounds: even complex128
# stores these Gaussian integer additions/products exactly.
fmax=max(int(np.max(abs(a)))+1 for f in F for a in f)
assert 64*64*fmax*fmax<2**45
# Exact pairwise disjoint supports and projected-seed spanning.
supp=[set(np.flatnonzero(np.any((a!=0)|(b!=0),axis=1))) for a,b in F]
assert all(not a&b for a,b in it.combinations(supp,2))
for i in range(64):
 v=projection(i)
 if zero(v):continue
 sv=set(np.flatnonzero(np.any((v[0]!=0)|(v[1]!=0),axis=1)))
 j=next(j for j,s in enumerate(supp) if sv==s)
 w=F[j];k=next(k for k in range(128) if w[0].flat[k] or w[1].flat[k])
 a=(v[0].flat[k],v[1].flat[k]);b=(w[0].flat[k],w[1].flat[k])
 assert zero(sub(mul(v,b),mul(w,a)))
# Basis maps F_i / 16. Gram and compression numerators over denominator512.
G=np.zeros((2,10,10),complex)
for i,j in it.product(range(10),repeat=2):
 a=dot(adj(F[i]),F[j]);G[:,i,j]=[np.trace(x) for x in a]
 assert zero(sub(tuple(2*x for x in a),tuple(np.trace(x)*np.eye(2) for x in a)))
G=tuple(gi(a) for a in G);assert np.allclose(val(G).imag,0)
print('exact 10-dimensional character space verified from all 64 projected seeds',flush=True)
# Compute all compression matrices M_a = trace(F_i^dag E F_j L)/512.
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Zs=np.diag([1,-1])
A=[]
for x,z in it.product(range(64),repeat=2):
 if not 1<=(x|z).bit_count()<=2:continue
 # Signed permutation Pauli E.
 phase=(1j)**((x&z).bit_count())*np.array([(-1)**((j&z).bit_count()%2) for j in range(64)])
 EF=[tuple(phase[np.arange(64)^x,None]*a[np.arange(64)^x] for a in f) for f in F]
 for L in [X,Y,Zs]:
  a=np.zeros((2,10,10),complex)
  for i,j in it.product(range(10),repeat=2):
   m=dot(adj(F[i]),EF[j]);a[:,i,j]=[np.trace(v@L) for v in m]
  a=tuple(gi(v) for v in a);assert zero(sub(a,adj(a)));A.append(a)
assert len(A)==459
amax=max(int(np.max(abs(x)))+1 for a in A for x in a)
assert 459*64*amax*amax<2**52
# Objective for normalized coefficient c: sum (c^dag A c)^2,
# with c^dag G c=1 (all actual matrices divided by512).
def kron(a,b):return (np.kron(a[0],b[0])+3*np.kron(a[1],b[1]),np.kron(a[0],b[1])+np.kron(a[1],b[0]))
S=(np.zeros((100,100),complex),np.zeros((100,100),complex))
for a in A:S=add(S,kron(a,a))
GG=kron(G,G)
pairs=list(it.combinations_with_replacement(range(10),2));J=np.zeros((100,55),dtype=int)
for j,(a,b) in enumerate(pairs):J[10*a+b,j]=J[10*b+a,j]=1
T=tuple(gi(J.T@a@J) for a in S);GN=tuple(gi(J.T@a@J) for a in GG)
assert max(np.max(abs(a)) for a in T+GN)<2**45
den=512**2;Tn=val(T)/den;Gn=val(GN)/den
assert np.linalg.eigvalsh(Gn)[0]>0
m=55;D0=100
rr=cp.Variable((m,m),symmetric=True);ii=cp.Variable((m,m))
lift=lambda r,i:cp.bmat([[r,-i],[i,r]])
ids=np.arange(D0*D0).reshape(10,10,10,10).transpose(0,3,2,1).ravel()
Pmat=coo_matrix((np.ones(D0*D0),(np.arange(D0*D0),ids)),shape=(D0*D0,D0*D0)).tocsr()
PT=lambda w:cp.reshape(Pmat@cp.reshape(w,(D0*D0,),order='C'),(D0,D0),order='C')
pt=lambda w:w.reshape(10,10,10,10).transpose(0,3,2,1).reshape(100,100)
C1=lift(rr,ii)>>0;C2=lift(PT(J@rr@J.T),PT(J@ii@J.T))>>0
tr=lambda m:cp.sum(cp.multiply(m.real.T,rr))-cp.sum(cp.multiply(m.imag.T,ii))
prob=cp.Problem(cp.Minimize(tr(Tn)),[ii+ii.T==0,C1,C2,tr(Gn)==1])
prob.solve(solver='SCS',eps=2e-6,max_iters=12000,verbose=False)
print('unnormalized algebraic-basis PPT numerical optimum',prob.status,prob.value,flush=True)
assert C2.dual_value is not None
D2=C2.dual_value;P0=D2[:100,:100]+D2[100:,100:]+1j*(D2[100:,:100]-D2[:100,100:])
P0=(P0+P0.conj().T)/2
e,u=np.linalg.eigh(P0);root=u*np.sqrt(np.maximum(e,0))
# Rational Gram factor: exact PSD by construction, independent of numerical solver.
scale=10**6;br=np.rint(root.real*scale).astype(np.int64);bi=np.rint(root.imag*scale).astype(np.int64)
# Exact integer Gram numerator, ensure no overflow.
assert 2*100*max(np.max(abs(br)),np.max(abs(bi)))**2<2**62
pr=br@br.T+bi@bi.T;pi=bi@br.T-br@bi.T
def objint(a):return np.array(a,dtype=object)
# Realification of exact slack T - PT(P) - 1*G2.
# common denominator; P rational and T, G2 in Q(sqrt3,i).
dd=lcm(den,scale**2)
assert 4*max(np.max(abs(pr)),np.max(abs(pi)))<2**62
pR=J.T@pt(pr)@J;pI=J.T@pt(pi)@J
def realblock(r,i):return np.block([[r,-i],[i,r]])
intpart=T[0]-GN[0];radpart=T[1]-GN[1]
def rb(a):return realblock(objint(np.rint(a.real).astype(np.int64)),objint(np.rint(a.imag).astype(np.int64)))
M0=rb(intpart)*(dd//den)-realblock(objint(pR),objint(pI))*(dd//scale**2)
M1=rb(radpart)*(dd//den)
assert np.array_equal(M0,M0.T) and np.array_equal(M1,M1.T)
Mn=(np.array(M0,float)+np.sqrt(3)*np.array(M1,float))/dd
print('candidate exact slack numerical minimum',np.linalg.eigvalsh(Mn)[0],flush=True)
# Choose rounded inverse-Cholesky congruence. Exact integer products.
L=np.linalg.cholesky(Mn)
C=np.rint(np.linalg.solve(L.T,np.eye(110))*10**5).astype(np.int64).astype(object)
M0=C.T@M0@C;M1=C.T@M1@C
# Rational enclosure sqrt3 in [l/u, (l+1)/u].
u0=10**15;l0=1732050807568877;assert l0*l0<3*u0*u0<(l0+1)**2
lo=M0*u0+np.where(M1>=0,l0*M1,(l0+1)*M1)
hi=M0*u0+np.where(M1>=0,(l0+1)*M1,l0*M1)
mag=np.maximum(abs(lo),abs(hi))
margin=[lo[i,i]-sum(mag[i,j] for j in range(110) if j!=i) for i in range(110)]
assert min(margin)>0
print('EXACT certificate: T - J^T PT(P) J - G2 positive definite; interval dominance margin',min(margin),flush=True)
print('Hence normalized squared weight<=2 nonscalar compression objective > 1 in selected character space.')
# All arrays needed for independent exact replay are deterministic up to solver.
# Save rational certificate data in repo separately if desired; this script
# validates its generated certificate without trusting optimization status.
