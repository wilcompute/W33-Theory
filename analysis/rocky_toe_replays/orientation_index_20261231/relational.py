"""Full-slab equivalence, mass test and exact finite tick dynamics."""
import numpy as np
from matter import X,Z,G,I,triad,kron


def evolve(H,t):
    e,U = np.linalg.eigh(H)
    return (U*np.exp(-1j*e*t))@U.conj().T


def test():
    rng = np.random.default_rng(316)
    residuals = []
    C,Q = triad()
    # In the Q eigenbasis C has distinct roots, and X interchanges the two.
    rot = -.5*I+1j*np.sqrt(3)*Z/2
    assert not np.allclose(X@rot,rot@X)
    for L in [1,3,7]:
        A = np.eye(L)
        R = kron(A,G[3])
        flip = kron(X,R)
        for _ in range(5):
            # arbitrary spatial Hermitian hoppings including disorder
            def random_op():
                b = rng.normal(size=(L,L))+1j*rng.normal(size=(L,L))
                return (b+b.conj().T)/2
            h = sum(kron(random_op(),g) for g in G[:3]+G[4:])
            d = kron(random_op(),G[3])
            plus,minus = h+d,h-d
            assert np.allclose(minus,-R@plus@R)
            full = kron(I,h)+kron(Z,d)
            assert np.allclose(full@flip+flip@full,0)
            assert min(abs(np.linalg.eigvalsh(full+.25*flip)))>=.25-1e-10
            for n in (1,3,8):
                residuals.append(float(np.linalg.norm(evolve(plus,n)-R@evolve(minus,-n)@R)))
    assert max(residuals)<1e-10
    # Scalar potential independent of orientation breaks the equality.
    assert not np.allclose(minus+np.eye(4*L),-R@(plus+np.eye(4*L))@R)
    return dict(comparisons=len(residuals),maximum_error=max(residuals),mixing_gap_bound=.25)

if __name__=='__main__':
    print(test())
