"""Reversible weighted walk. Manufacture a Schwarzschild exterior and test convergence."""
from pathlib import Path
import numpy as np,sympy as s,json
t,r,u,v=s.symbols('t r theta phi',positive=True)
coords=[t,r,u,v]
A=(r-1)/(r+1);B=(1+1/r)**2
g=[-A**2,B**2,B**2*r**2,B**2*r**2*s.sin(u)**2]
from functools import lru_cache
@lru_cache(None)
def Gamma(i,j,k):
    d=lambda a,b,c:s.diff(g[a],coords[c]) if a==b else 0
    return s.factor((d(i,k,j)+d(i,j,k)-d(j,k,i))/(2*g[i]))
R=range(4)
def curvature(i,j,k,l):
    return s.factor(s.diff(Gamma(i,j,l),coords[k])-s.diff(Gamma(i,j,k),coords[l])+sum(Gamma(i,m,k)*Gamma(m,j,l)-Gamma(i,m,l)*Gamma(m,j,k) for m in R))
assert all(s.simplify(sum(curvature(i,j,i,l) for i in R))==0 for j in R for l in R)
K=s.factor(sum(4*g[i]*curvature(i,j,i,j)**2/(g[j]*g[i]*g[j]) for i in R for j in R if i<j))
assert s.simplify(K-192/(B*r)**6)==0
# The projected regular tetrahedron has covariance I/4 after rescaling.
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1],[0,0,0]])/2
def factors(x):
    r=np.linalg.norm(x,axis=-1)
    A=(r-1)/(r+1);B=(1+1/r)**2
    q=B**3/A
    return q,A*B
def test(x,h):
    q,D=factors(x+h*V/2)
    weights=np.r_[D[:4]/5,q[4]-4*D[4]/5]
    assert min(weights)>0
    w=np.sqrt(weights/weights.sum())
    C=2*np.outer(w,w)-np.eye(5)
    assert np.allclose(C@C,np.eye(5))
    f=lambda z:(z**2).sum(axis=-1)
    return 10*weights@(f(x+h*V)-f(x))/(h*h*weights.sum())
# Average both sublattices to cancel odd truncation terms.
rows=[]
for x in np.array([[2.,1.,1.],[1.3,.4,.2],[4.,1.,2.]]):
    r=np.linalg.norm(x)
    q,D=factors(x)
    target=(6*D+4/r**2)/q
    err=[abs((test(x,h)+test(x,-h))/2-target) for h in [.1,.05,.025,.0125]]
    assert 3.8<err[-2]/err[-1]<4.2
    rows.append(dict(radius=r,target=target,errors=err))
print(rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(ricci=0,kretschmann=str(K),tests=rows),indent=2)+'\n')
# Time-symmetric static isotropic restriction of Einstein-Hilbert in vacuum.
# psi and chi=N*psi, radial kinetic integrand proportional to r^2 psi' chi'.
r=coords[1]
a,b=s.symbols('a b')
psi=1+a/r;chi=1+b/r
assert all(s.diff(r**2*s.diff(f,r),r)==0 for f in (psi,chi))
g=[-(chi/psi)**2,psi**4,psi**4*r**2,psi**4*r**2*s.sin(u)**2]
Gamma.cache_clear()
rr=s.factor(sum(curvature(i,1,i,1) for i in R))
print('missing radial constraint',rr)
assert s.simplify(rr.subs(b,-a))==0
