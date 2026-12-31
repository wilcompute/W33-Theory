"""Linearized TT dynamics discriminator for squared Einstein-residual action."""
import numpy as np,json
import sympy as s
from scipy.linalg import expm,eigvalsh
t,k=s.symbols('t k',real=True,positive=True)
q=t*s.sin(k*t)
L=lambda f:s.diff(f,t,2)+k*k*f
assert s.simplify(L(q)-2*k*s.cos(k*t))==0 and s.simplify(L(L(q)))==0
# Higher derivative first-order evolution has double roots and nontrivial Jordan chains.
A=s.Matrix([[0,1,0,0],[-k*k,0,1,0],[0,0,0,1],[0,0,-k*k,0]])
z=s.symbols('z')
assert s.factor(A.charpoly(z).as_expr()-(z*z+k*k)**2)==0
assert len((A-s.I*k*s.eye(4)).nullspace())==1
# Lagrangian (q''+k²q)^2/2; p1=r, p0=-r'; Hamiltonian linear in p0.
p0,p1,v,Q=s.symbols('p0 p1 v Q')
H=p0*v+p1**2/2-k*k*p1*Q
assert s.diff(H,p0)==v
# Numerical initial-value control: exact R=0 data propagate second-order,
# nonzero R drives secular mode even with source-free evolution.
controls=[]
for w in (.25,.5,1.,2.,4.):
 M=np.array(A.subs(k,w)).astype(float)
 for dur in (.23,1.,5.,20.):
  y=expm(dur*M)@np.array([0,0,2*w,0])
  # q=t sin wt, v=sin wt + wt cos wt, at t0 v=0
  exact=np.array([dur*np.sin(w*dur),np.sin(w*dur)+w*dur*np.cos(w*dur),2*w*np.cos(w*dur),-2*w*w*np.sin(w*dur)])
  assert np.max(abs(y-exact))<2e-11
  p=expm(dur*M)@np.array([1,0,0,0])
  assert np.max(abs(p-[np.cos(w*dur),-w*np.sin(w*dur),0,0]))<2e-11
  controls.append(dict(k=w,t=dur,residual=float(y[2]),q=float(y[0]),max_error=float(np.max(abs(y-exact)))))
# Passive auxiliary quadratic relaxation cannot increase O(k^4) bare stiffness.
rng=np.random.default_rng(57);rat=[];slopes=[]
W=rng.normal(size=(3,3));W=W.T@W+np.eye(3)
C=rng.normal(size=(3,4))
D=C.T@np.linalg.solve(W,C)+np.eye(4)
for n in [16,32,64,128,256,512,1024,2048]:
 ell=4*np.sin(np.pi/n)**2
 X=ell**2*W;B=ell*C
 full=np.block([[X,B],[B.T,D]])
 assert eigvalsh(full)[0]>=-1e-12
 S=X-B@np.linalg.solve(D,B.T)
 assert eigvalsh(S)[0]>=-1e-12 and eigvalsh(X-S)[0]>=-1e-12
 rat.append(dict(n=n,lattice_laplacian=float(ell),max_effective=float(eigvalsh(S)[-1]),ratio_to_laplacian=float(eigvalsh(S)[-1]/ell)))
# Positive spectral representation impossible for 1/x²: xD(x) decreases, any positive
# Stieltjes spectral measure gives xD(x)=sum_i positive*x/(x+m_i²) nondecreasing.
x=np.logspace(-4,3,1000)
for _ in range(100):
 masses=rng.uniform(0,5,10);weights=rng.uniform(0,1,10)
 xx=np.sum(weights*x[:,None]/(x[:,None]+masses[None,:]),axis=1)
 assert np.min(np.diff(xx))>=-1e-12
assert np.max(np.diff(1/x))<0
print(json.dumps(dict(symbolic_characteristic="(z^2+k^2)^2",geometric_eigenspace_dimension=1,initial_value_controls=controls,passive_auxiliary_controls=rat,positive_spectral_controls=100),indent=2))
