"""Resolve the full wall Jacobi operator directly from graph Clifford data."""
import numpy as np
import itertools,json
from scipy.linalg import eigh_tridiagonal
from vacuum_landscape import geometry,cart,cx

def run():
    _,_,_,C,chi=geometry()
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    k=0
    def force(z):
        m=L@z
        a=(z+chi@z)/2;b=z-a
        p=C@z
        correction=np.vdot(a,a)*b+np.vdot(b,b)*a-((p@z)@p.conj())/4
        return k*correction+(6*np.vdot(z,z).real-2)*z-2*(m@z.conj()).conj()@m
    def jac(z):
        def delta(h):
            return np.array([cart(force(z+h*cx(e))-force(z-h*cx(e)))/(2*h) for e in np.eye(32)])
        return (4*delta(.5)-delta(1))/3
    pairs=[(a+1j*b)/np.sqrt(2) for a,b in itertools.combinations(np.eye(16),2)]
    l,r=[[z for z in pairs if np.allclose(chi@z,s*z) and np.linalg.norm(force(z))<1e-8] for s in (1,-1)]
    l=l[0];r=max(r,key=lambda v:np.linalg.norm((C@v)@l))
    def H(t):return jac(((1-t)*l+(1+t)*r)/2)
    d,B=np.linalg.eigh(H(.37))
    mask=[np.isclose(d,2+4*.37**2+s*2*.37) for s in (-1,1)]
    rows=[]
    for k in range(9):
        def potential(t,s):return 2+4*t*t+s*2*t+k*(1-s*t)**2/4
        for t in np.linspace(-1,1,11):
            z=((1-t)*l+(1+t)*r)/2
            assert np.allclose(force(z),t*(1-t*t)*(l-r))
            U=H(t)
            for s,m in zip((-1,1),mask):
                assert m.sum()==6 and np.allclose(U@B[:,m],potential(t,s)*B[:,m])
        A=(np.sqrt(17+k)-1)/2
        b=1-k/4
        levels=[6+k/2-(A-j)**2-b*b/(A-j)**2 for j in range(2) if (A-j)**2>abs(b)+1e-10]
        h=.02;x=np.arange(-64,64,h)
        nums=eigh_tridiagonal(potential(np.tanh(x),1)+2/h**2,np.full(len(x)-1,-1/h**2),select='i',select_range=(0,2),eigvals_only=True)
        assert np.allclose(nums[:len(levels)],levels,atol=.0003)
        rows.append(dict(k=k,analytic=levels,box=nums.tolist()))
    return dict(scan=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))