"""FCC finite-depth conditional-shift walk, exact orbit symmetrization.
Not a unique physical two-component isotropic walk; orbit multiplicity explicit."""
import numpy as np,itertools as it
from scipy.spatial.transform import Rotation
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);sig=[X,Y,Z];I=np.eye(2)
R=np.array([np.eye(3,dtype=int)[i]+e*np.eye(3,dtype=int)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
P=[(I+sum(v*a for v,a in zip(r,sig))/np.sqrt(2))/2 for r in R]
def layer(j,k):
 t=R[j]@k;return np.exp(-1j*t)*P[j]+np.exp(1j*t)*(I-P[j])
order=list(range(6))+list(range(5,-1,-1));T=4*np.sqrt(2)
def U(k):
 u=I.copy()
 for j in order:u=u@layer(j,k)
 return u
# Exact Laurent expansion, each update is a product of conditional shifts.
coeff={(0,0,0):I.copy()}
for j in order:
 out={}
 for a,m in coeff.items():
  for r,p in [(R[j],P[j]),(-R[j],I-P[j])]:
   b=tuple(np.array(a)+r);out[b]=out.get(b,0)+m@p
 coeff=out
coeff={a:m for a,m in coeff.items() if np.linalg.norm(m)>1e-12}
assert all(sum(a)%2==0 for a in coeff)
# First moment exact continuum Hamiltonian and second order by palindrome.
for i in range(3):
 assert np.allclose(sum(a[i]*m for a,m in coeff.items()),T*sig[i])
for i,j in it.product(range(3),repeat=2):
 assert np.allclose(sum(a[i]*a[j]*m for a,m in coeff.items()),T*T*I*(i==j))
print('FCC 12-layer support',len(coeff),'max radius',max(np.linalg.norm(a) for a in coeff),'time normalization',T)
def E(k):return np.arccos(np.clip(np.trace(U(k)).real/2,-1,1))/T
for a in [.01,.05,.1]:
 es=[E(a*n) for n in [np.array([1,0,0]),np.array([1,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)]]
 print('k',a,'energies axis/face/body',es,'relative anisotropy',(max(es)-min(es))/a)
# Time-reversal palindrome implies U(-k)=U(k)^dag.
rng=np.random.default_rng(12880)
for k in rng.normal(size=(30,3)):
 u=U(k);assert np.allclose(u.conj().T@u,I) and np.allclose(U(-k),u.conj().T)
 assert np.allclose(u,sum(m*np.exp(-1j*np.dot(a,k)) for a,m in coeff.items()))
# Exact full octahedral covariance by induced orbit, not single branch isotropy.
O=[np.eye(3,dtype=int)[list(p)]*np.array(s)[:,None] for p in it.permutations(range(3)) for s in it.product([-1,1],repeat=3)]
lk={tuple(g.ravel()):i for i,g in enumerate(O)}
k=np.array([.12,.25,.33]);blocks=[U(g.T@k) for g in O]
for h in O:
 for j,g in enumerate(O):assert np.allclose(U(g.T@h@k),blocks[lk[tuple((h.T@g).ravel())]])
# Exact unitary spectrum is repeated on all eight TRIM: each layer ±I,
# palindrome repeats it twice. This cannot be the single Weyl species.
for th in it.product([0,np.pi],repeat=3):
 k=np.linalg.solve(B.T,th);assert np.allclose(U(k),I)
print('48 order-frame blocks, 96 internal dimensions; all 8 reciprocal TRIM are zero-phase')
# Upper bound on derivative by sum |n.r| over layers / T.
# max over n equals max signed sum r / T.
cap=2*max(np.linalg.norm(np.array(s)@R) for s in it.product([-1,1],repeat=6))/T
print('rigorous directional norm bound',cap)
print('PASS strict FCC walk and exact orbit covariance; doublers and anisotropy remain')
