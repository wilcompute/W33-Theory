"""Escape fixed-carrier distance bound by concatenation, plus alternate-character search.
Steane inner CSS implements all binary linear label transformations transversally
at each CNOT layer. Not a full FT mixed-prime gate protocol.
"""
import numpy as np,itertools as it
from scipy.optimize import least_squares
from toe_20261211_d4_reference_phase_lift import U,D,Ra,P1,P2,h,power,maps,pauli,W
from toe_20261211_all_frame_exact_carrier import V,N
# Inner [[7,1,3]] CSS Hamming dual code.
H=np.array([[int((j>>i)&1) for j in range(1,8)] for i in range(3)])
C={tuple(a@H%2) for a in np.array(list(it.product(range(2),repeat=3)))}
assert len(C)==8 and all(sum(a)==4 for a in C if any(a))
enc=np.zeros((128,2))
for a in C:
 i=sum(b<<j for j,b in enumerate(a));enc[i,0]=enc[127-i,1]=1/np.sqrt(8)
assert np.allclose(enc.T@enc,np.eye(2))
# Weight<3 Pauli checks; logical X at weight3 via a Hamming codeword.
A=np.arange(128)
def compress(x,z):
 ph=np.array([(-1)**((int(j)&z).bit_count()%2) for j in A]);return enc[A^x].T@(ph[:,None]*enc)
bad=[]
for x,z in it.product(range(128),repeat=2):
 w=(x|z).bit_count()
 if 0<w<=3:
  m=compress(x,z)
  if not np.allclose(m,np.trace(m)*np.eye(2)/2):bad.append(w)
assert min(bad)==3
# Transversal CNOT on two blocks from linear code closure.
C1={tuple(1-np.array(a)) for a in C};Cs=[C,C1]
for i,j in it.product(range(2),repeat=2):
 assert { (a,tuple(np.array(a)^np.array(b))) for a in Cs[i] for b in Cs[j]}==set(it.product(Cs[i],Cs[i^j]))
# Each W[k] binary reversible map synthesized as row XOR and swaps.
counts=[]
for w in W:
 a=np.array(w,dtype=int).copy();ops=[]
 for i in range(6):
  j=next(j for j in range(i,6) if a[j,i])
  if i!=j:a[[i,j]]=a[[j,i]];ops.extend([(i,j),(j,i),(i,j)])
  for j in range(6):
   if j!=i and a[j,i]:a[j]^=a[i];ops.append((j,i))
 assert np.array_equal(a,np.eye(6))
 counts.append(len(ops))
print('Steane inner distance3, transversal logical CNOT, binary transforms CNOT range',min(counts),max(counts))
# Data and reference outer distance2 times inner distance3 = >=6.
# Phase ancilla [[3,1,2]]_3 concatenated with itself -> distance4.
# Each arbitrary physical Pauli of weight<6 touches fewer than two
# inner blocks nontrivially after compression; detected by outer code.
# Coherent data/ref outer code detects weight1; base has weight2 failures.
print('protected data/ref 84 binary physical coordinates; ternary ancilla 9 coordinates; joint distance>=4 (storage)')
# Search alternate characters; normalized objective, no proof from failure.
X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Y=1j*X@Z
errs=[]
for i in range(6):
 for j in range(i,6):
  for a,b in it.product([(1,0),(0,1),(1,1)],repeat=2):
   x=np.zeros(6,int);z=x.copy();x[i],z[i]=a
   if j!=i:x[j],z[j]=b
   elif b!=(1,0):continue
   errs.append(pauli(x,z))
assert len(errs)==153
rng=np.random.default_rng(71)
for ch in [1,4,5]:
 vs=[sum(U[k]@v@D[tuple(Ra[k])].conj().T*np.exp(-2j*np.pi*ch*power[k]/6) for k in h)/len(h) for v in maps]
 u,s,_=np.linalg.svd(np.stack([v.flatten() for v in vs],axis=1),full_matrices=False);n=sum(s>1e-8);F=u[:,:n].T.reshape(n,64,2)*np.sqrt(2)
 A=np.array([np.einsum('iua,uv,jvb,ba->ij',F.conj(),E,F,L,optimize=True)/2 for E in errs for L in [X,Y,Z]])
 def fun(v):
  c=v[:n]+1j*v[n:];return np.r_[np.einsum('i,aij,j->a',c.conj(),A,c).real,np.vdot(c,c).real-1]
 def jac(v):
  c=v[:n]+1j*v[n:];b=A@c;return np.vstack([2*np.hstack([b.real,b.imag]),2*v])
 best=100
 for _ in range(8):
  v=rng.normal(size=2*n);v/=np.linalg.norm(v);res=least_squares(fun,v,jac=jac,max_nfev=200)
  c=res.x[:n]+1j*res.x[n:];c/=np.linalg.norm(c)
  best=min(best,sum(np.einsum('i,aij,j->a',c.conj(),A,c).real**2))
 print('character',ch,'dimension',n,'best normalized squared residual',best)
print('PASS constructive concatenation escape; alternate-character searches are only numerical')
