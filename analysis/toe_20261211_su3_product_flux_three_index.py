"""Three-generation product index control in SU3 family flux.
A supplied six-torus bundle, not a heterotic solution or derived vacuum."""
import numpy as np,itertools as it
from scipy.linalg import eigh
from fractions import Fraction as F
M=np.array([[1,-1,-1],[-1,2,-1],[0,-1,2]])
assert not np.any(M.sum(0)) and not np.any(M@np.array([3,2,1]))
assert np.array_equal(np.prod(M,axis=1),[1,2,0])
# Minimal bounded search for three net same-sign indices and positive slope solution.
vs=list(it.product(range(-2,3),repeat=3));solutions=[]
for a,b in it.combinations(vs,2):
 c=tuple(-np.array(a)-b)
 if c not in vs or not a<b<c:continue
 A=np.array([a,b,c]);i=np.prod(A,axis=1);s=np.cross(A[0],A[1])
 if sum(i)==3 and min(i)>=0 and (np.all(s>0) or np.all(s<0)):
  solutions.append((A,i,abs(s)))
assert any(np.array_equal(A,M[[1,2,0]]) or {tuple(x) for x in A}=={tuple(x) for x in M} for A,i,s in solutions)
print('bounded flux triples with positive slope and nonnegative net3 indices',len(solutions))
# continuum ch2/c2 on T6; nonzero slope-zero flux cannot satisfy
# integrated Bianchi without extra nonstandard ingredients.
c2={(i,j):-int(M[:,i]@M[:,j]) for i,j in it.combinations(range(3),2)}
J=[F(1,3),F(1,2),F(1)]
pair=sum(c2[i,j]*J[3-i-j] for i,j in c2)
assert pair==4
print('flux rows',M.tolist(),'indices',np.prod(M,axis=1),'inverse areas [3,2,1], c2',c2,'integral J c2',pair)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
def solve(L,q,tw):
 N=L*L;U=np.zeros((N,N),complex);V=U.copy();I=np.eye(N)
 for x in range(L):
  for y in range(L):
   i=x*L+y;U[((x+1)%L)*L+y,i]=np.exp(-2j*np.pi*q*y/L*(x==L-1)+1j*tw[0]/L)
   V[x*L+(y+1)%L,i]=np.exp(2j*np.pi*q*x/L**2+1j*tw[1]/L)
 assert np.allclose(U@V@U.conj().T@V.conj().T,np.exp(-2j*np.pi*q/L**2)*I)
 G=np.kron(Z,I)
 D=np.kron(X,(U-U.conj().T)/2)+np.kron(Y,(V-V.conj().T)/2)+np.kron(np.eye(2),I-(U+U.conj().T+V+V.conj().T)/2)
 H=G@D;assert np.allclose(H,H.conj().T)
 e,W=eigh(H);sign=(W*np.sign(e))@W.conj().T
 D=np.eye(2*N)+G@sign
 assert np.allclose(G@D+D@G,D@G@D)
 s,V=eigh(D.conj().T@D);K=V[:,s<1e-9]
 chir=np.linalg.eigvalsh(K.conj().T@G@K)
 assert np.allclose(abs(chir),1) and round(sum(chir))==q
 return len(chir),round(sum(chir)),min(abs(e))
# SU3 Wilson phases with determinant1; lift the zero-flux family row.
tw=[(.3,.4),(.2,.1),(-.5,-.5)]
for L in [4,6,8]:
 for conj in [1,-1]:
  cache={(i,q):solve(L,q,tuple(conj*t for t in tw[i])) for i in range(3) for q in [-2,-1,0,1,2]}
  counts=[];indices=[]
  for i,row in enumerate(M):
   v=[cache[i,conj*q] for q in row];counts.append(int(np.prod([a[0] for a in v])));indices.append(int(np.prod([a[1] for a in v])))
  assert counts==[1,2,0] and indices==[conj,2*conj,0]
  print('L',L,'conjugation',conj,'tensor zero modes',counts,'indices',indices,'min kernel gap',min(x[2] for x in cache.values()))
# Index multiplies under external tensor product; kernel of sum D_j†D_j
# equals tensor product of 2D kernels, not claimed a single 6D overlap.
# With supplied 10D Majorana-Weyl relation, opposite internal chirality
# in conjugate representation corresponds to CPT rather than independent mirror.
print('PASS actual product zero-mode index +/-3; no standalone 4D chiral gauge theory, Bianchi obstruction')
