import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,json,itertools
from scipy.linalg import eigh
from scipy.optimize import minimize
pts=np.array([v for v in itertools.product(range(3),repeat=4) if next((x for x in v if x),0)==1])
A=((pts[:,:2]@pts[:,2:].T-pts[:,2:]@pts[:,:2].T)%3==0).astype(float)-np.eye(40)
P=(A+4*np.eye(40)-.4*np.ones((40,40)))/6
assert np.linalg.norm(P@P-P)<1e-12
e,U=eigh(P);U=U[:,e>.5];assert U.shape==(40,24)
# invariant potential -1/2 ||x||^2 + quartic sum of coordinates.
# minimize in fixed irreducible; choose normalized stationary point by nonlinear optimization.
rng=np.random.default_rng(20261202);rows=[];best=None
for t in range(20):
    def fun(y):
        x=U@y
        return -.5*y@y+.25*np.sum(x**4),-y+U.T@(x**3)
    z=minimize(fun,rng.normal(size=24),jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':1000})
    x=U@z.x;H=-np.eye(24)+3*U.T@np.diag(x*x)@U
    ev=eigh(H,eigvals_only=True);row=dict(energy=float(z.fun),grad=float(np.linalg.norm(fun(z.x)[1])),min_hessian=float(ev[0]),max_hessian=float(ev[-1]),x=x.tolist())
    rows.append(row)
    if best is None or row['energy']<best[0]['energy']:best=(row,H)
# model spatial cover with local covariant nearest-neighbor difference coupling.
# No imposed tensor index; modes have internal point-module polarization.
H=best[1];s=[]
for k in ([0,0,0],[.01,0,0],[.03,.04,.05],[.05,0,0],[np.pi,0,0]):
    ev=eigh(H+2*sum(1-np.cos(k))*np.eye(24),eigvals_only=True)
    s.append(dict(k=k,omega2=ev.tolist()))
print('RESULT '+json.dumps(dict(rows=rows,best=best[0],dispersion=s,scope='W33-invariant onsite quartic on U24, supplied nearest-neighbor scalar stiffness and canonical kinetic term; numerical stationary candidates, not gravity or derived spatial cover.')),flush=True)
