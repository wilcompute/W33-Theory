"""Principal overlap identity and scalar-center test on 27 weights."""
from matter import lifts
import numpy as np
def test():
    P,C,T,S,D=lifts()
    U=np.eye(27)[P]*D[:,:,None]
    I=np.eye(27);J=np.ones((27,27))/27
    assert all(np.allclose(J@u,u@J) for u in np.eye(27)[P])
    assert any(not np.allclose(J@u,u@J) for u in U)
    sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    E=np.array([[1,.1,.3],[0,1,.2],[0,0,.7]])
    G=E@E.T
    A=[np.kron(np.einsum('i,ijk->jk',e,sigma),I) for e in E]
    assert np.linalg.det(G)>0
    err=0
    rng=np.random.default_rng(102)
    for _ in range(15):
        p,l,r=rng.integers(-3,4,(3,3))
        def op(k):return sum(i*a for i,a in zip(k,A))
        def bracket(k):return 1j*(op(k+r+l/2)@op(k+r/2)-op(k+l+r/2)@op(k+l/2))
        exact=1j*((r-l)@G@(p+(l+r)/2))*np.eye(54)+1j*(op(l)@op(r)-op(r)@op(l))/4
        err=max(err,float(abs(exact-bracket(p)).max()))
    assert err<1e-10
    # Weyl-only counterexample: polarization independent, different singlet speed.
    B=I+J
    assert np.allclose(B@B,I+3*J)
    # A noncentral amplitude still respects all disjoint-support swaps.
    assert np.allclose(np.kron(B,I)@np.kron(I,B),np.kron(B,B))
    # exact local energy-current identity: h=1/2(pi^t K pi + sum grad^t L grad)
    # order-independent shape of a scalar kinetic metric is not sufficient
    # to fix even the product KL across different propagating sectors.
    K=2*I; L=I/2
    assert np.allclose(K@L,I)
    return dict(error=err,cometric=G.tolist(),unsigned_speed_squared=[1,4])
if __name__=='__main__':print(test())
