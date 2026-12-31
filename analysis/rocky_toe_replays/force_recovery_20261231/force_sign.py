"""Identical syndrome correction fields, opposite reciprocal potentials."""
import json,numpy as np
from scipy.sparse import eye,kron,csr_matrix
from scipy.sparse.linalg import spsolve
def greens(n,m2):
 k=2*np.pi*np.arange(n)/n;p=2-2*np.cos(k)
 lam=p[:,None,None]+p[None,:,None]+p[None,None,:]
 den=lam+m2
 if m2==0:den[0,0,0]=1
 g=1/den
 # zero-mode removed for neutral sources in both models
 g[0,0,0]=0
 G=np.fft.ifftn(g).real
 return G
rows=[]
for n in [16,32,64,128]:
 for m2 in [0.,.01,.25,1.]:
  G=greens(n,m2);r=list(range(1,n//2+1));cross=G[r,0,0]
  force=G[np.array(r[:-1]),0,0]-G[np.array(r[1:]),0,0]
  assert np.all(force> -1e-13)
  rows.append(dict(n=n,softness=m2,distances=r,gauss_cross=cross.tolist(),scalar_cross=(-cross).tolist(),gauss_outward_force=force.tolist(),scalar_outward_force=(-force).tolist()))
# Direct uneliminated 3D constrained minimizer. Build B via link endpoints.
tests=[]
for n in [4,5,8]:
 N=n**3;ids=np.arange(N).reshape((n,)*3);rr=[];cc=[];vv=[]
 for i in range(3):
  a=ids.flatten();b=np.roll(ids,-1,axis=i).flatten()
  rr.extend(a);cc.extend(i*N+a);vv.extend([1]*N)
  rr.extend(b);cc.extend(i*N+a);vv.extend([-1]*N)
 B=csr_matrix((vv,(rr,cc)),shape=(N,3*N));L=B@B.T
 for kappa in [.5,2.,10.,100.]:
  q=np.zeros(N);q[0]=1;q[1]=.7;q-=q.mean()
  A=L+eye(N)/kappa
  phi=spsolve(A,q);field=B.T@phi
  # independently solve link-space quadratic normal equations for finite N
  E=spsolve(eye(3*N)+kappa*B.T@B,kappa*B.T@q)
  gauss=np.dot(E,E)/2+kappa*np.linalg.norm(B@E-q)**2/2
  scalar=np.dot(phi,A@phi)/2-np.dot(q,phi)
  res=max(np.linalg.norm(E-field),abs(gauss+scalar),abs(gauss-.5*q@phi))
  assert res<1e-10
  tests.append(dict(n=n,kappa=kappa,gauss_energy=float(gauss),scalar_energy=float(scalar),same_field_residual=float(np.linalg.norm(E-field)),identity_residual=float(res)))
print(json.dumps(dict(large_lattice=rows,direct_controls=tests),indent=2))
