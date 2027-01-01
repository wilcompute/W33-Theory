"""Autonomous three-address shift conditioned on a singlet orientation."""
import numpy as np
from matter import triad,I


def test():
    C,Q = triad()
    T = np.roll(np.eye(3),1,axis=0)
    D = (T-T.T)/(1j*np.sqrt(3))
    H = np.kron(Q,D)
    w,U = np.linalg.eigh(H)
    step = (U*np.exp(2j*np.pi*w/3))@U.conj().T
    target = np.kron((I+Q)/2,T)+np.kron((I-Q)/2,T.T)
    assert np.allclose(step,target) and np.allclose(H.imag,0)
    assert np.allclose(step.conj(),step.conj().T)
    # R and F initially in the permutation-invariant singlet multiplicity Bell state.
    pair = np.eye(2).ravel()/np.sqrt(2)
    assert np.allclose((np.kron(Q,I)+np.kron(I,Q))@pair,0)
    psi = np.kron(pair,[1.,0,0]).reshape(2,2,3)
    end = np.einsum('aibj,bcj->aci',step.reshape(2,3,2,3),psi)
    obs = np.diag([0,1,-1])
    corr = [np.vdot(end,np.kron(np.kron(A,B),obs)@end.ravel()).real
            for A,B in [(I,I),(Q,I),(I,Q)]]
    assert np.allclose(corr,[0,1,-1])
    # Path-space test, orientation odd, clockwise probability p conditional on q=+1.
    rows = []
    for p in [.55,.75,.95]:
        for flip in [0.,.01,.25]:
            P = np.zeros((6,6))
            rev = [3,4,5,0,1,2]
            for i in range(6):
                b,x = divmod(i,3)
                P[i,rev[i]] = flip
                for s,a in [(1,p),(-1,1-p)]:
                    P[i,3*b+(x+s*(-1)**b)%3] = a*(1-flip)
            def kl(r):
                other = P[np.ix_(r,r)].T
                ok = P>0
                return float(np.sum(P[ok]*np.log(P[ok]/other[ok]))/6)
            naive,proper = kl(range(6)),kl(rev)
            assert abs(proper)<1.e-12 and naive>0
            rows.append([p,flip,naive,proper])
    return dict(correlations=list(map(float,corr)),path_tests=rows)

if __name__=='__main__':
    print(test())
