"""Six exchange directions carry the full symmetric spatial tensor.
Test propagation and the conditional CS endpoint response in that same basis."""
import numpy as np
from itertools import combinations
def test(b):
    a=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    d=np.array([a[i]-a[j] for i,j in combinations(range(4),2)])
    maps=np.array([np.outer(v,v).ravel() for v in d]).T
    assert np.linalg.matrix_rank(maps)==6
    assert np.allclose((maps@np.ones(6)).reshape(3,3),16*np.eye(3))
    tt=np.array([np.diag([1,-1,0]),[[0,1,0],[1,0,0],[0,0,0]]])
    weights=np.linalg.lstsq(maps,tt.reshape(2,9).T,rcond=None)[0].T
    assert np.allclose(weights@maps.T,tt.reshape(2,9)) and np.allclose(weights.sum(1),0)
    assert np.linalg.matrix_rank(weights)==2
    gaps=[]
    # Coordinates relative to a[0]-a[3], a[1]-a[3], a[2]-a[3].
    for n in [6,12,24,48]:
        p=np.indices((n,)*3).reshape(3,-1)*2*np.pi/n
        u=np.vstack([p,np.zeros(p.shape[1])])
        ev=sum(2-2*np.cos(u[i]-u[j]) for i,j in combinations(range(4),2))
        assert np.sum(ev<1e-10)==1
        gaps.append([n,float(ev[1:].min())])
    # A sign-conditioned endpoint phase with CS_2=+/- k^3 h^2/2 in helicity variables.
    # Integrating by parts gives opposite impulses when b switches from -b to b.
    delta=1.e-5
    logA=lambda t:np.log((1+b)/2*np.exp(1j*t)+(1-b)/2*np.exp(-1j*t))
    assert abs(logA(delta).imag/delta-b)<1e-8
    assert abs(2*logA(delta).real/delta**2+(1-b*b))<1e-5
    def kick(jump,k,s):
        return np.array([[1.,0],[-s*k**3*jump,1.]])
    for k in [.1,.5,1.]:
        for s in [-1,1]:
            assert np.allclose(kick(0,k,s),np.eye(2))
            assert np.allclose(kick(2*b,k,s)@kick(-2*b,k,s),np.eye(2))
    return dict(tt=weights.tolist(),wave_gaps=gaps,CS_slope=b,CS_variance=1-b*b,
        unit_jump_response=[float(kick(2*b,1,s)[1,0]) for s in [-1,1]])
