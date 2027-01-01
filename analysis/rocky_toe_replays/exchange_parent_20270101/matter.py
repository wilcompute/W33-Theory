"""Light EFT extension of the 2+1 texture. Extra X symmetry is an input."""
from itertools import product
import numpy as np


def test():
    T=[1,1,-1]
    # Required charges of scalar 5 in TT, and of its conjugate in TF.
    up=np.array([[(-a-b)%3 for a in T] for b in T])
    down=np.array([(-a-1)%3 for a in T])
    assert set(up.flat)=={0,1,2} and set((-down)%3)=={0,2}
    rng=np.random.default_rng(115)
    def r(m,n):
        return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
    U=r(3,3)
    U+=U.T.copy()
    D=r(3,3)
    assert np.linalg.matrix_rank(U)==np.linalg.matrix_rank(D)==3
    a,b=U@U.conj().T,D@D.conj().T
    assert abs(np.linalg.det(a@b-b@a))>1e-7
    h=r(2,4)
    y=.001*r(3,4)
    M=np.vstack((y,h))
    full=np.block([[np.zeros((5,5)),M],[M.T,np.zeros((4,4))]])
    sv=np.linalg.svd(full,compute_uv=False)
    assert sv[-1]<1.e-10 and np.allclose(sv[:8:2],sv[1:8:2])
    # Dropping X allows a counterexample with unchanged invariant singlet masses.
    full[:3,3:5]=.001*r(3,2)
    full[3:5,:3]=full[:3,3:5].T
    assert np.linalg.matrix_rank(full)==9
    base=[(1,-1)]*20+[(-1,-1)]*10+[(1,3)]*15+[(1,-5)]*4+[(-1,5)]*2
    extra=[(1,-15)]*3+[(-1,10)]*2+[(-1,20)]
    def audit(L):
        return [sum(s**i*x**j for s,x in L) for i,j in
                [(1,0),(3,0),(0,1),(0,3),(1,2),(2,1)]]
    a=audit(base+extra)
    assert a[0]%3==a[1]%9==a[2]==a[3]==a[4]%3==a[5]%3==0
    assert 3*sum(T)+3==6 and -3*3+3*3==0
    # Additional singlets have no direct F-H Yukawa or bare mass with N.
    assert all(abs(x)!=5 for z,x in extra)
    survivors=[k for k in range(2,101) if 2*sum(x for _,x in extra)%k==0]
    assert survivors==[2,5,10]
    return dict(up=up.tolist(),down=down.tolist(),charged_ranks=[3,3],
                neutral_rank=[8,9],moments_before=audit(base),moments_after=a,
                residual_orders_through_100=survivors)

def parity():
    # A J'-neutral odd bilinear coupled to a hypothetical reflection-odd sector.
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    I=np.eye(2)
    S=np.kron(X,Z)
    mass=np.kron(Z,X)
    assert np.allclose(mass@S,S@mass)
    assert np.allclose(S@np.kron(I,X)@S,-np.kron(I,X))
    out=[]
    for k,mu in product([0.,.13,.51],[.03,.07]):
        H=k*np.kron(I,Z)+mu*mass
        assert np.allclose(H@H,(mu**2+k**2)*np.eye(4))
        p=np.array([1.,1.])/np.sqrt(2)
        L=np.kron(p[:,None],I)
        assert np.allclose(L.T@mass@L,0)
        out.append([k,mu,float(np.linalg.eigvalsh(H)[2])])
    return out
if __name__=='__main__':
    print(test())
