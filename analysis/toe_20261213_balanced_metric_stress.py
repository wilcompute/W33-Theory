"""Balanced metric perturbations from native E8 crystal stresses; Bloch stress projection."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import cg, LinearOperator
from fractions import Fraction
import json
n=len(X);r,v=np.where(~fixed);w=perms[r,v];sg=X[v,r]
take=v<w;r,v,w,sg=r[take],v[take],w[take],sg[take]
a=sg[:,None]*R[r]/3;E=len(v)
# Orthonormal basis of physical R8 in sum-zero R9.
Q=np.linalg.qr((np.eye(9)[:,:8]-np.eye(9)[:,8,None]))[0]
a8=a@Q
def rig(k):
 phase=np.exp(1j*(a@k))
 row=np.repeat(np.arange(E),16)
 col=np.column_stack([v[:,None]*8+np.arange(8),w[:,None]*8+np.arange(8)]).ravel()
 val=np.column_stack([-a8,a8*phase[:,None]]).ravel()
 return csr_matrix((val,(row,col)),shape=(E,n*8))
def src(F):return np.einsum('ei,ij,ej->e',a,F,a)
def vertex_mom(t):
 C=np.zeros((n,9,9),dtype=t.dtype);deg=np.zeros(n,dtype=t.dtype)
 for u in (v,w):
  np.add.at(deg,u,t)
  np.add.at(C,u,t[:,None,None]*a[:,:,None]*a[:,None,:])
 return deg,C
P=np.eye(9)-np.ones((9,9))/9
T=np.zeros((3,9));T[:,:4]=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
f=T[0];g=T[1];h=T[2]
F0=np.outer(f,f)-np.outer(g,g)
R0=rig(np.zeros(9));A=R0.conj().T
b=src(F0);z=A@b
assert np.linalg.norm(A@(R0@z)-42*z)<1e-7
t=b-R0@z/42
assert np.max(abs(t.imag))<1e-13;t=t.real
assert np.linalg.norm(A@t)<1e-8
degree,local=vertex_mom(t)
assert np.max(abs(degree))<1e-10
C=local.mean(0)
assert np.max(abs(C-(54/7)*F0))<1e-10
assert abs(np.vdot(t,t)/n-(27/7)*np.sum(F0**2))<1e-10
eps=.1/max(abs(t));weights=1+eps*t
assert min(weights)>.89
deg,loc=vertex_mom(weights)
assert np.max(abs(deg-84))<1e-10
Cw=loc.mean(0);assert np.max(abs(Cw-(21*P+eps*C)))<1e-10
# At uniform weight, scalar lazy factor p=1/8 matches the supplied spinor spectral mapping.
# Under perturbation, scalar squared speed normalized to uniform = Cw/21;
# compression of first spinor derivative onto constant sections gives (Cw/21)^2.
m=T@Cw@T.T/21
assert np.max(abs(m@ m-m))>1e-3
# Homogeneous stress susceptibility from exact elasticity, compare six strain directions.
strains=[np.outer(f,f),np.outer(g,g),np.outer(h,h),
 (np.outer(f,g)+np.outer(g,f))/np.sqrt(2),
 (np.outer(f,h)+np.outer(h,f))/np.sqrt(2),
 (np.outer(g,h)+np.outer(h,g))/np.sqrt(2)]
def predicted_zero(F,G):
 return 27/7*(np.sum(F*G)-np.trace(F)*np.trace(G)/8)+21*np.trace(F)*np.trace(G)/8
Z=np.column_stack([src(F) for F in strains])
zero=np.array([[predicted_zero(F,G) for G in strains] for F in strains])
# Relax all six homogeneous strains analytically using K eigenvalue42 on source.
U=A@Z;assert np.linalg.norm(A@(R0@U)-42*U)<1e-6
Zp=Z-R0@U/42;assert np.max(abs(Zp.conj().T@Zp/n-zero))<1e-10
# Bloch compatibility at finite k: force-balance projects out strain directions
# compatible with a displacement, in the k->0 limit.
rows=[]
for q in [.08,.025,.008]:
 B=rig(q*h);Bt=B.conj().T;K=Bt@B
 # Exact diagonal of K is 21 everywhere; scalar preconditioner unnecessary.
 Zk=Z*np.exp(.5j*q*(a@h))[:,None]
 W=[]
 for i in range(6):
  rhs=Bt@Zk[:,i]
  u,info=cg(K,rhs,rtol=2e-11,atol=1e-12,maxiter=350)
  assert info==0,info
  x=Zk[:,i]-B@u
  assert np.linalg.norm(Bt@x)<1e-6
  W.append(x)
 W=np.array(W).T
 H=W.conj().T@W/n
 ev=np.linalg.eigvalsh(H)
 rows.append(dict(k=q,gram_real=H.real.tolist(),eigenvalues=ev.tolist(),balance_residual=float(np.linalg.norm(Bt@W))))
# Continuum prediction: Schur complement over strains involving h (indices2,4,5).
keep=[0,1,3];remove=[2,4,5]
schur=zero[np.ix_(keep,keep)]-zero[np.ix_(keep,remove)]@np.linalg.inv(zero[np.ix_(remove,remove)])@zero[np.ix_(remove,keep)]
target=np.zeros((6,6));target[np.ix_(keep,keep)]=schur
assert np.max(abs(np.array(rows[-1]['gram_real'])-target))<.005
out=dict(vertices=n,edges=E,stress_dimension=65288,macro_metric_rank=36,
 exact_macro_stress_gram_trace='21',exact_macro_stress_gram_traceless='27/7',
 stress_norm_per_vertex=float(np.dot(t,t)/n),stress_degree_residual=float(max(abs(degree))),stress_balance_residual=float(np.linalg.norm(A@t)),
 perturbation_epsilon=eps,min_weight=float(min(weights)),max_weight=float(max(weights)),
 normalized_scalar_speed_squared_eigenvalues=np.linalg.eigvalsh(m).tolist(),
 normalized_constant_spinor_compressed_speed_squared_eigenvalues=np.linalg.eigvalsh(m@m).tolist(),
 metric_local_variation_RMS=float(np.sqrt(np.mean(np.sum((loc-Cw)**2,axis=(1,2))))),
 bloch_stress_gram=rows,continuum_stress_gram=target.tolist(),
 continuum_eigenvalues=np.linalg.eigvalsh(target).tolist(),
 scope='Positive degree-preserving balanced conductances give tunable anisotropic homogenized scalar metric; constant spinor compression is not full degenerate spinor band. Static stress projection has transverse trace as well as two TT modes in 3D. No kinetic law, Einstein gauge symmetry, or Newton pole derived.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_balanced_metric_stress.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
