"""Two reversible partial swaps per fresh pair. Phase and visibility before readout."""
from records import fidelity
import numpy as np,json

def experiment(eps,m):
    A=np.eye(3);B=A+eps*np.diag([1.,.5,-.15])
    D=lambda u:np.array([[np.linalg.det(u)]])
    f,g=fidelity(A,B),fidelity(D(A),D(B))
    angle=8/(m*eps**2)
    # SWAP has eigenvalues +/-1; real cos term agrees for both signs.
    def branch(s,y):return np.cos(angle)+1j*s*y*np.sin(angle)
    c=(branch(-1,f)*branch(1,g))**m
    return dict(eps=eps,pairs=m,phase=np.angle(c),visibility=abs(c),target=8*(g-f)/eps**2)
def direct():
    # Independent finite register simulation of the single-step control-arm coherence.
    rng=np.random.default_rng(17)
    def pair(d):
        x,y=rng.normal(size=(2,d))+1j*rng.normal(size=(2,d))
        x/=np.linalg.norm(x);y/=np.linalg.norm(y)
        return np.kron(x,y),abs(np.vdot(x,y))**2
    X,f=pair(3);Y,g=pair(2)
    a=.38
    v=np.kron(X,Y).reshape(3,3,2,2)
    w=np.cos(a)*v-1j*np.sin(a)*v.swapaxes(0,1)
    w=np.cos(a)*w+1j*np.sin(a)*w.swapaxes(2,3)
    z=np.vdot(v,w)
    assert abs(z-(np.cos(a)-1j*f*np.sin(a))*(np.cos(a)+1j*g*np.sin(a)))<1e-12
    return float(abs(z))
if __name__=='__main__':
    out=[experiment(1/n,n**p) for n in (8,16,32,64) for p in (2,4)]
    assert out[-1]['visibility']>.98
    print(json.dumps(dict(finite=direct(),runs=out),indent=2))
