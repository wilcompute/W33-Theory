"""Spectral linearized metric trial on the K4 acoustic branch. Tests at finite resolution."""
from crystal_walk import steps
import numpy as np,json
from itertools import product,combinations_with_replacement
from collections import Counter
def symbol(q):
    if np.linalg.norm(q)==0:return q
    D=np.exp(1j*(steps()@q))/3
    np.fill_diagonal(D,0)
    x=np.linalg.eigvalsh(D)[-1]
    return q*np.sqrt(3*(1-x*x))/np.linalg.norm(q)
eta=np.diag([-1,1,1,1])
def einstein(p,h):
    # Twice the linearized Einstein symbol, indices down.
    k=eta@p
    z=h@k
    t=np.trace(eta@h)
    return (p@k)*h+np.outer(p,p)*t-np.outer(p,z)-np.outer(z,p)+eta*(z@k-(p@k)*t)
def check(p):
    I=np.eye(4)
    basis=[(np.outer(I[i],I[j])+np.outer(I[j],I[i]))/(1+(i==j))
           for i,j in combinations_with_replacement(range(4),2)]
    E=np.array([einstein(p,h) for h in basis])
    gauge=[np.outer(p,v)+np.outer(v,p) for v in I]
    err=max(np.max(abs(E@(eta@p))),max(np.max(abs(einstein(p,h))) for h in gauge))
    return int(10-np.linalg.matrix_rank(E.reshape(10,-1),tol=1e-9)-np.linalg.matrix_rank(np.reshape(gauge,(4,16)))),float(err)
def grid(n):
    t=np.arange(-(n//2),n//2+1)
    B=np.array([[-2,-2,-2],[2,-2,2],[-2,2,2]])
    return 2*np.pi*np.linalg.inv(B)/n,t
def defect(n):
    Q,t=grid(n)
    axis=Q[:,0]/np.linalg.norm(Q[:,0])
    # Two low Fourier modes, a product rule would require additivity.
    d=lambda m:symbol(Q[:,0]*m)@axis
    return abs(d(1)+d(2)-d(3))/abs(d(3))
def main():
    Q,t=grid(7)
    ranks=Counter()
    err=0.
    for v in product(t,repeat=3):
        if not any(v):continue
        d=symbol(Q@v)
        D=np.linalg.norm(d)
        assert 0<D<2
        on,a=check(np.r_[D,d])
        off,b=check(np.r_[0.,d])
        ranks[str((on,off))]+=1
        err=max(a,b,err)
        assert on==2 and off==0
    # Canonical linearized scalar and vector brackets vanish since
    # (d d^T - d^2 I)d=0. Test the nonlinear vector-field bracket.
    Q,t=grid(13)
    direction=Q[:,0]/np.linalg.norm(Q[:,0])
    d=lambda a:symbol(Q[:,0]*a)@direction
    def comm(a,b):return d(b)-d(a)
    def term(a,b,c):return comm(b,c)*comm(a,b+c)
    jac=sum(term(*v) for v in [(1,2,3),(2,3,1),(3,1,2)])
    assert abs(jac)>1e-8
    print(json.dumps(dict(wave_static_nullities=ranks,gauge_bianchi_error=err,
        product_errors=[defect(n) for n in (13,25,49,97,193)],nonlinear_jacobi=float(jac))))
if __name__=='__main__':main()
