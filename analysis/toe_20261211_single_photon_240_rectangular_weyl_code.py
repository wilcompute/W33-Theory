"""One-photon 240-mode rectangular finite Weyl code: logical dimension16,
15 orthogonal structured displacement syndromes. Exact algebra + numerical
native E8 processor replay. Not protection against arbitrary photon loss."""
import numpy as np,itertools as it
from toe_20261211_w33_partition_so16_algebra import T
d,r,s=16,3,5;N=d*r*s
j=np.arange(N);z=np.exp(2j*np.pi*j/N)
V=np.zeros((N,d),complex)
for l in range(d):
 for t in range(r):V[s*(l+d*t),l]=1/np.sqrt(r)
def err(V,a,b):return np.roll(z[:,None]**b*V,a,axis=0)
labels=list(it.product(range(-2,3),range(-1,2)))
U=np.hstack([err(V,a,b) for a,b in labels])
assert np.allclose(U.conj().T@U,np.eye(N),atol=1e-12)
zero=labels.index((0,0))
# Pairwise KL exact: X differences <s; if nonzero residues mod s,
# supports disjoint. If a=a', b differences <r, phase sum over t zero.
# Logical shift/clock from X^5,Z^3; four-qubit binary gates arbitrary U16.
assert np.allclose(err(V,s,0),np.roll(V,-1,axis=1))
assert np.allclose(err(V,0,r),V*np.exp(2j*np.pi*np.arange(d)/d))
# Native 120 rotations implemented on all 15 syndrome copies.
# In syndrome basis, recover by discard syndrome after measurement.
rng=np.random.default_rng(12011);psi=rng.normal(size=d)+1j*rng.normal(size=d);psi/=np.linalg.norm(psi)
G=[]
for t in T:
 g=(np.eye(d)+t)/np.sqrt(2);assert np.allclose(g.conj().T@g,np.eye(d));G.append(g)
for g in G:
 Gphys=U@np.kron(np.eye(len(labels)),g)@U.conj().T
 assert np.allclose(Gphys@U,U@np.kron(np.eye(len(labels)),g),atol=1e-12)
# Replay eight arbitrary native generators plus magic rotation;
# actual minimal Weyl simple roots handled by prior compiler.
for i in rng.integers(0,120,8):
 psi=G[i]@psi
 for a,b in labels:
  recovered=(U.conj().T@err(V@psi[:,None],a,b)).reshape(len(labels),d)
  assert np.allclose(recovered[labels.index((a,b))],psi)
  assert np.isclose(np.linalg.norm(recovered),1)
P=1j*T[0];g=np.cos(np.pi/8)*np.eye(d)-1j*np.sin(np.pi/8)*P
assert np.allclose(g.conj().T@g,np.eye(d))
# Coherent combination of correctable errors also factorizes.
e=rng.normal(size=15)+1j*rng.normal(size=15);e/=np.linalg.norm(e)
x=U@np.kron(e,g@psi);assert np.allclose((U.conj().T@x).reshape(15,d),e[:,None]*(g@psi))
# Stochastic displacements beyond range alias into logical shifts or
# clock phases. Exact entanglement fidelity for independent Gaussian
# integer displacement distributions and chosen syndrome correction.
def fidelity(sigx,sigz):
 a=np.arange(-40,41);b=a.copy()
 pa=np.exp(-a*a/(2*sigx**2));pa/=pa.sum();pb=np.exp(-b*b/(2*sigz**2));pb/=pb.sum()
 ax=np.array([((v+2)%5-2) for v in a]);bz=np.array([((v+1)%3-1) for v in b])
 return float(pa[(a-ax)%(s*d)==0].sum()*pb[(b-bz)%(r*d)==0].sum())
for sx,sz in [(.5,.3),(1,.5),(1.5,.8),(2,1)]:
 print('displacement sigma',sx,sz,'entanglement fidelity',fidelity(sx,sz))
# Complete photon loss maps every code vector to vacuum: impossible
# recover unknown logical state. Individual mode projectors rank1;
# KL P E_j P scalar on d>1 implies zero for all j, contradiction.
# Heralded uniform loss is erasure; postselection success eta,
# mode-dependent attenuation not necessarily corrected.
print('PASS 240 modes =16 logical x15 syndrome; 120 native gates preserve syndrome tensor; no arbitrary loss/dephasing correction')
