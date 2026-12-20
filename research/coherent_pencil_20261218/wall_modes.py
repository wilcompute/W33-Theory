"""Resolve the full wall Jacobi operator directly from graph Clifford data."""
import numpy as np
import itertools,json
from scipy.linalg import eigh_tridiagonal
from vacuum_landscape import geometry,cart,cx

def run():
    _,_,_,C,chi=geometry()
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    def force(z):
        m=L@z
        return (6*np.vdot(z,z).real-2)*z-2*(m@z.conj()).conj()@m
    def jac(z):
        def delta(h):
            return np.array([cart(force(z+h*cx(e))-force(z-h*cx(e)))/(2*h) for e in np.eye(32)])
        return (4*delta(.5)-delta(1))/3
    pairs=[(a+1j*b)/np.sqrt(2) for a,b in itertools.combinations(np.eye(16),2)]
    l,r=[next(z for z in pairs if np.allclose(chi@z,s*z) and np.linalg.norm(force(z))<1e-8) for s in (1,-1)]
    def H(t):return jac(((1-t)*l+(1+t)*r)/2)
    def U(t):return [4,6*t*t-2,2*t*(t+1),2*t*(t-1),2+4*t*t-2*t,2+4*t*t+2*t]
    d,B=np.linalg.eigh(H(.37))
    ids=np.argmin(abs(d[:,None]-np.array(U(.37))),axis=1)
    counts=np.bincount(ids).tolist()
    assert counts==[1,1,9,9,6,6]
    err=max(np.max(abs(B.T@H(t)@B-np.diag(np.array(U(t))[ids]))) for t in np.linspace(-1,1,25))
    assert err<1e-10
    A=(np.sqrt(17)-1)/2
    E=6-A*A-A**-2
    rows=[]
    for R,h in [(16,.04),(32,.02),(48,.01)]:
        x=np.arange(-R+h,R,h)
        values=[eigh_tridiagonal(u+np.full(len(x),2/h**2),np.full(len(x)-1,-1/h**2),select='i',select_range=(0,2),eigvals_only=True).tolist() for u in U(np.tanh(x))]
        rows.append(dict(radius=R,h=h,low=values))
    assert np.allclose(values[1][:2],[0,3],atol=.0001)
    assert abs(values[4][0]-E)<.0001
    return dict(multiplicities=counts,error=float(err),normal_mass_squared=E,boxes=rows)

if __name__=='__main__':print(json.dumps(run(),indent=2))