"""No bandwidth assumption for the asymptotic complex-phase curvature, with a calibrated reference."""
import numpy as np,json
from world import build
from scipy.linalg import eigh
def test(sector):
    _,D,F=build(3,sector)
    H=(D+F+F.T).toarray()
    E,U=eigh(H)
    v=U[:,0]
    gap=E[1:]-E[0]
    w=abs(U[:,1:].T@(.5j*(F-F.T)@v))**2
    C=v@(-.25*(F+F.T)@v)
    target=C-2*sum(w/gap)
    out=[]
    for dt in (.35,17.,2*np.pi/gap[np.argmax(w/gap)]):
        n=np.arange(1,513)
        t=n*dt
        osc=np.sin(np.outer(t,gap))@(2*w/gap**2)
        predicted=target+osc.sum()/sum(t)
        bound=np.sum(2*w/gap**2*np.minimum(len(t),1/np.maximum(abs(np.sin(dt*gap/2)),1e-300)))/sum(t)
        # Recompute complex echoes by diagonalizing the perturbed Hamiltonian.
        # H(-h) is the complex conjugate of H(h) and v is real.
        def observed(h):
            z=np.exp(.5j*h)
            A=(D+z*F+z.conjugate()*F.T).toarray()
            r,P=eigh(A)
            echo=np.exp(-1j*np.outer(t,r-E[0]))@abs(v@P)**2
            assert max(abs(np.angle(echo)))<.2
            return -2*np.angle(echo).sum()/(h*h*sum(t))
        est=(4*observed(.0006)-observed(.0012))/3
        odd=n[::2]
        power=(1-np.cos(np.outer(odd*dt,gap)))@(w/gap**2)
        naive=C-8/(np.pi*dt)*sum(power/odd**2)
        assert abs(predicted-target)<=bound+1e-10 and abs(est-predicted)<1e-6
        out.append(dict(dt=dt,complex_echo=est,predicted=predicted,bound=bound,odd_magnitude_with_contact=naive))
    return dict(target=target,tests=out)
if __name__=='__main__':print(json.dumps([test(slice(0,1)),test(slice(1,6))],indent=2))
