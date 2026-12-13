"""Gauge-covariant improved BCC Wilson fermion and flat-link speed comparator."""
from pathlib import Path
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,kron,block_diag
B=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
dirs=np.vstack([np.eye(3,dtype=int),-np.ones((1,3),int)])
sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
alpha=[np.kron(sig[0],a) for a in sig];beta=np.kron(sig[2],np.eye(2))
assert all(np.allclose(a@beta+beta@a,0) for a in alpha)
sites=list(it.product(range(3),repeat=3));ix={x:i for i,x in enumerate(sites)}
om=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3))
R=[om**c*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b,c in it.product(range(3),repeat=3)]
def shift(a,links):
 S=np.zeros((81,81),complex)
 for i,x in enumerate(sites):
  j=ix[tuple((np.array(x)+dirs[a])%3)];S[3*i:3*i+3,3*j:3*j+3]=links[i]
 return csr_matrix(S)
I=eye(81,format='csr')
def model(U):
 S=[shift(a,U[a]) for a in range(4)]
 q=[sum(B[a,i]*(S[a]-S[a].getH())/(8j) for a in range(4)) for i in range(3)]
 W=sum((2*I-T-T.getH())/4 for T in S)
 L=[]
 for i in range(3):
  a,b=[a for a in range(4) if B[a,i]==1]
  T=(S[a]@S[b]+S[b]@S[a])/2
  L.append((2*I-T-T.getH())/4)
 Q=[q[i]+sum((q[i]@L[j]+L[j]@q[i])/8 for j in range(3) if j!=i) for i in range(3)]
 H=sum(kron(csr_matrix(alpha[i]),Q[i]) for i in range(3))+kron(csr_matrix(beta),W/2)
 return H.tocsr(),W.tocsr()
rng=np.random.default_rng(291)
free=np.tile(np.eye(3),(4,27,1,1));H0,W0=model(free)
assert np.linalg.norm((H0-H0.getH()).data)<1e-12
# Actual finite-grid spectrum equals explicit improved free symbol.
es=[]
for t in it.product(2*np.pi*np.arange(3)/3,repeat=3):
 k=np.linalg.solve(B[:3],t);w=np.sum(np.sin(B@k/2)**2)
 q=np.array([np.sin(k[i])*np.prod([np.cos(k[j]) for j in range(3) if j!=i])*(1+sum(np.sin(k[j])**2 for j in range(3) if j!=i)/4) for i in range(3)])
 e=np.sqrt(q@q+w*w/4);es.extend([-e]*6+[e]*6)
err=float(np.max(abs(np.linalg.eigvalsh(H0.toarray())-np.sort(es))))
assert err<1e-12
# Flat uniform commuting links with fourth inverse product, phases shift
# all four theta by consistent primitive reciprocal twist.
Uflat=np.array([np.tile(np.linalg.matrix_power(Z,a),(27,1,1)) for a in [1,0,1,1]])
Hf,Wf=model(Uflat);assert np.linalg.norm((Hf-Hf.getH()).data)<1e-12
# Random H27 gauge covariance, including ordered path average.
U=np.array([[R[rng.integers(27)] for i in sites] for a in range(4)])
H,W=model(U);g=np.array([R[rng.integers(27)] for x in sites]);Ug=U.copy()
for a,i in it.product(range(4),range(27)):
 j=ix[tuple((np.array(sites[i])+dirs[a])%3)];Ug[a,i]=g[i]@U[a,i]@g[j].conj().T
Hg,Wg=model(Ug);G=kron(eye(4),block_diag(list(g),format='csr')).tocsr()
cov=float(np.linalg.norm((Hg-G@H@G.getH()).data));assert cov<1e-10
# Chirality breaking at finite spacing: Wilson mass anticommutes alpha but
# not axial generator. Noncommuting covariant shifts introduce curvature.
diff0=H0@H0-kron(eye(4),W0)
diff=H@H-kron(eye(4),W)
out=dict(free_spectrum_residual=err,free_zero_multiplicity=int(np.sum(abs(np.linalg.eigvalsh(H0.toarray()))<1e-9)),gauge_covariance_residual=cov,free_squared_dispersion_difference_norm=float(np.linalg.norm(diff0.data)),interacting_squared_dispersion_difference_norm=float(np.linalg.norm(diff.data)),flat_link_spectrum_difference=float(np.max(abs(np.linalg.eigvalsh(Hf.toarray())-np.linalg.eigvalsh(H0.toarray())))),scope='Four-component finite-range improved Wilson Hamiltonian with explicit H27 gauge transport; 12 free zero components include color3, one Dirac species per color. Uniform commuting flat links on size3 are gauge-equivalent to free for chosen Z twists. Random gauge background not a renormalized dispersion or chiral gauge theory.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_gauge_covariant_Wilson.json').write_text(json.dumps(out,indent=2))
