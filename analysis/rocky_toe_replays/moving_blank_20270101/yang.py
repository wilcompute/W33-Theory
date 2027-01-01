"""Topological charge of the actual two-tick unitary on parameter four-spheres."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.stats import qmc
from scipy.special import ndtri
p=Path(__file__).resolve().parent
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
A=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
E=1j*A*(1+X.T[:,:,None]*X.T[:,None,:])/2
G=X.T[:,:,None]*E
n=np.ones(3)/np.sqrt(3)
L=np.array([[1,-1,0],[1,1,-2]])/np.sqrt([[2],[6]])
def dot(a,b):return np.einsum('...i,ijk->...jk',a,b)
C=dot(n,E)
gam=np.concatenate((G@C,1j*C@dot(L,E)))
I=np.eye(4)
for i,j in it.product(range(5),repeat=2):
    assert np.allclose(gam[i]@gam[j]+gam[j]@gam[i],2*I*int(i==j))
orient=np.trace(np.linalg.multi_dot(list(gam))).real/4
assert abs(abs(orient)-1)<1e-12
def adj(a):return a.conj().swapaxes(-1,-2)
def H(z):
    k=z[:,:3]*np.sqrt(3)
    y=z[:,3:]@L
    r=np.sqrt(1+(y*y).sum(1))[:,None]
    a,b=(n-y)/r,(n+y)/r
    D=np.exp(-1j*k@X.T)[:,:,None]
    W=(D*dot(a,E))@(D*dot(b,E))
    return 1j*(W-adj(W))/4
def projector(z):
    t=H(z)
    mag=np.linalg.norm(t,axis=(1,2))/2
    return (I+t/mag[:,None,None])/2
def comm(a,b):return a@b-b@a
def integrate(N,r,seed):
    y=ndtri(qmc.Sobol(5,scramble=True,seed=seed).random_base2(N))
    y/=np.linalg.norm(y,axis=1)[:,None]
    # Oriented orthogonal completion. First column y, other columns tangent.
    v=y-np.eye(5)[0]
    T=np.eye(5)-2*v[:,:,None]*v[:,None,:]/(v*v).sum(1)[:,None,None]
    T[:,:,1]*=-1
    h=1.e-5
    P=projector(r*y)
    assert np.max(abs(P@P-P))<1.e-11
    d=[(projector(r*(y+h*t))-projector(r*(y-h*t)))/(2*h) for t in T.transpose(2,0,1)[1:]]
    u=0
    for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
        a,b=comm(d[0],d[i]),comm(d[j],d[k])
        u+=a@b+b@a
    return float(np.trace(P@u,axis1=1,axis2=2).real.mean()/3)
for e,g in zip(np.eye(5),gam):
    assert np.allclose(H(e[None]*1e-6)[0]/1e-6,g,atol=3e-6)
rows={str(r):[integrate(12,r,j) for j in (11,112)] for r in (.03,.18,.35)}
print(orient,rows)
assert max(abs(x-orient) for a in rows.values() for x in a)<.01
(p/'yang.json').write_text(json.dumps(dict(orientation=orient,charge=rows),indent=1)+'\n')
