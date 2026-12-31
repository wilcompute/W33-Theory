"""Exact dimension law for combined quantum metric and U(1) phase curvature;
unitary Choi and hidden-environment counterexamples."""
import json,numpy as np
from scipy.linalg import eigh,expm
rng=np.random.default_rng(29)
def invsqrt(g):
 e,v=eigh(g);return (v/e**.5)@v.T
def analyze(J):
 Q=J.conj().T@J; g=Q.real; W=invsqrt(g); B=W@Q.imag@W
 return np.linalg.matrix_rank(Q,tol=1e-9),np.linalg.svd(B,compute_uv=False),float(np.linalg.det(g)),float(np.linalg.norm(g))
rows=[]
for d,m in [(2,1),(2,2),(3,3),(3,4),(4,3),(4,4),(5,6),(7,6)]:
 r=d-1
 for z in range(64):
  J=rng.normal(size=(r,m))+1j*rng.normal(size=(r,m))
  rank,s,det,norm=analyze(J)
  sat=int(sum(abs(s[::2]-1)<2e-8))
  assert rank==m-sat and rank<=r and max(s)<1+1e-8
  if d==3 and m==3: assert abs(s[0]-1)<1e-9
  if d==3 and m==4: assert min(s)>.99999999
  rows.append(dict(d=d,m=m,rank=int(rank),saturated_pairs=sat,singular_values=s.tolist(),det_metric=det))
# Construct every feasible metric/curvature pair via horizontal derivative factorization.
construct=[]
for m in [2,3,4,5,6,8]:
 for trial in range(20):
  R,_=np.linalg.qr(rng.normal(size=(m,m)))
  B=np.zeros((m,m));vals=[]
  for j in range(m//2):
   s=1 if trial%3==0 and j%2==0 else rng.uniform(0,.99);vals.append(s);B[2*j,2*j+1]=s;B[2*j+1,2*j]=-s
  A=rng.normal(size=(m,m));g=A@A.T+np.eye(m);e,v=eigh(g);g12=(v*e**.5)@v.T
  Q=g12@(np.eye(m)+1j*R@B@R.T)@g12
  e,v=eigh(Q);support=e>1e-9;J=(v[:,support]*np.sqrt(e[support])).conj().T
  res=np.linalg.norm(J.conj().T@J-Q);assert res<1e-9
  construct.append(dict(m=m,min_state_dimension=1+int(sum(support)),saturated=int(sum(np.isclose(vals,1))),residual=float(res)))
# Unitary qutrit Choi state: derivative = vec(i H)/sqrt(d); centered H Hermitian -> real Gram.
unitary=[]
for trial in range(64):
 d=3; hs=[]
 for j in range(5):
  H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(H+H.conj().T)/2;H-=np.trace(H)*np.eye(d)/d;hs.append(H)
 J=np.column_stack([(1j*H).reshape(-1)/np.sqrt(d) for H in hs]);Q=J.conj().T@J
 assert np.max(abs(Q.imag))<1e-12
 unitary.append(dict(rank=int(np.linalg.matrix_rank(Q)),max_curvature=float(np.max(abs(Q.imag)))))
# Two isometric dilations of identity: V=env state tensor I. Env geometry arbitrary, channel exactly identity.
# Canonical H-space dim 4, m=3; same Euclidean metric but arbitrary normalized curvature C.
env=[]
for sigma in [0,.25,.5,.75,1.]:
 B=np.array([[0,sigma,0],[-sigma,0,0],[0,0,0]])
 e,v=eigh(np.eye(3)+1j*B);sel=e>1e-10
 J=(v[:,sel]*np.sqrt(e[sel])).conj().T
 # normalized environment ray at parameter x, channel Choi traced environment exactly |I><I|.
 for x in [np.array([.07,-.11,.08]),np.zeros(3),np.array([.4,.2,-.15])]:
  y=J@x;psi=np.r_[1,y];psi=psi/np.linalg.norm(psi)
  ch=np.kron(psi,np.eye(3).reshape(-1)/np.sqrt(3)).reshape(len(psi),9)
  r=ch.T@ch.conj();r0=np.outer(np.eye(3).reshape(-1),np.eye(3).reshape(-1))/3
  assert np.linalg.norm(r-r0)<1e-12
  env.append(dict(sigma=sigma,environment_dim=len(psi),channel_residual=float(np.linalg.norm(r-r0)),metric_residual=float(np.linalg.norm((J.conj().T@J).real-np.eye(3))),curvature_residual=float(np.linalg.norm((J.conj().T@J).imag-B))))
print(json.dumps(dict(random_controls=rows,constructive=construct,unitary_choi=unitary,hidden_environment=env),indent=2))
