"""Six-direction Clifford complex: exact common dispersion; degree and taste obstruction."""
import numpy as np,itertools as it
from collections import Counter
R=np.array([np.eye(3,dtype=int)[i]+e*np.eye(3,dtype=int)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
A=np.rint(np.linalg.solve(B,R.T)).astype(int).T
def D(k):
 u=np.sin(R@k/2);return u*(1+u*u/6+3*u**4/40)
# Exterior/Fock basis encoded by subset masks (no assumption of physical spatial dimension six).
C=[]
for j in range(6):
 c=np.zeros((64,64))
 for b in range(64):
  if not (b>>j)&1:c[b|1<<j,b]=(-1)**((b&((1<<j)-1)).bit_count())
 C.append(c)
G=[c+c.T for c in C]
for i,j in it.product(range(6),repeat=2):
 assert np.array_equal(G[i]@G[j]+G[j]@G[i],2*np.eye(64) if i==j else np.zeros((64,64)))
# Minimal complex Clifford rep from 3 Jordan-Wigner pairs.
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
kron=lambda a:np.kron(np.kron(a[0],a[1]),a[2])
g=[kron([Z]*j+[p]+[I]*(2-j)) for j in range(3) for p in [X,Y]]
for i,j in it.product(range(6),repeat=2):assert np.allclose(g[i]@g[j]+g[j]@g[i],2*np.eye(8) if i==j else 0)
# Clifford products are independent -> full M8; no nontrivial constant invariant projector.
words=[]
for mask in range(64):
 h=np.eye(8,dtype=complex)
 for j in range(6):
  if mask>>j&1:h=h@g[j]
 words.append(h.flatten())
assert np.linalg.matrix_rank(words)==64
# The six directional harmonics are independent since their Fourier supports lie on distinct root axes.
rng=np.random.default_rng(77);ks=rng.uniform(-2,2,(60,3))
assert np.linalg.matrix_rank([D(k) for k in ks])==6
for k in ks[:12]:
 d=D(k);K=d@d;Q=sum(x*c for x,c in zip(d,C));H=Q+Q.T
 assert np.linalg.norm(Q@Q)<1e-12 and np.allclose(H@H,K*np.eye(64))
 assert np.allclose(np.linalg.eigvalsh(sum(x*c for x,c in zip(d,g))),[-np.sqrt(K)]*4+[np.sqrt(K)]*4)
 for j in range(3):
  t=(-1)**(A[:,j]%2);par=np.array([np.prod([t[l] for l in range(6) if b>>l&1]) for b in range(64)])
  d1=D(k+2*np.pi*np.linalg.solve(B.T,np.eye(3)[j]))
  assert np.allclose(d1,t*d)
  assert np.allclose(sum(x*c for x,c in zip(d1,G)),par[:,None]*H*par[None,:])
 # exact cochain dimensions: closed cochains = image at K>0.
 ranks=[]
 for p in range(6):
  a=[b for b in range(64) if b.bit_count()==p];b=[b for b in range(64) if b.bit_count()==p+1]
  ranks.append(np.linalg.matrix_rank(Q[np.ix_(b,a)],tol=1e-9))
 assert ranks==[1,5,10,10,5,1]
print('Cl6 complex irreducible dim8, full exterior dim64, cochain ranks 1,5,10,10,5,1')
print('two dispersive signs each multiplicity4 in minimal algebra; raw vector transverse dim5')
# directional velocity bound on full exterior H follows Clifford anticommutators.
# No constant rank4 projector commutes with all minimal generators.
# No claim that any nonlinear/momentum-dependent 4x4 symbol is impossible.
print('PASS exact common causal squared dispersion, staggered exterior covariance; physical polarization/taste reduction open')
