"""Spin(7) form on each eight-plane preserved by the Hopf transition."""
import numpy as np,itertools,json

def run():
    I=np.eye(4);Z=0*I
    j=np.kron(np.eye(2),np.array([[0,1],[-1,0]]))
    A=np.block([[Z,-I],[I,Z]])
    B=np.block([[j,Z],[Z,-j]])
    C=A@B
    def square(w):
        return (np.einsum('ij,kl->ijkl',w,w)-np.einsum('ik,jl->ijkl',w,w)
                +np.einsum('il,jk->ijkl',w,w))
    O=-square(A)+square(B)+square(C)
    def action(T):
        return np.einsum('ai,bj,ck,dl,abcd->ijkl',T,T,T,T,O,optimize=True)
    phase=np.cos(.38)*np.eye(8)+np.sin(.38)*A
    assert np.allclose(action(phase),O)
    other=np.cos(.38)*np.eye(8)+np.sin(.38)*B
    assert not np.allclose(action(other),O)
    def skew(d):
        for a,b in itertools.combinations(np.eye(d),2):yield np.outer(a,b)-np.outer(b,a)
    def derivative(T):
        W=np.einsum('ai,abcd->ibcd',T,O)
        return sum(np.transpose(W,np.roll(np.arange(4),i))*(-1)**i for i in range(4))
    def stabilizer(G):
        return len(G)-int(np.linalg.matrix_rank(np.array([derivative(g).ravel() for g in G])))
    all8=list(skew(8));fix=[g for g in all8 if not g[0].any()]
    dims=[stabilizer(x) for x in (all8,fix)]
    assert dims==[21,14]
    phi=O[0,1:,1:,1:]
    assert np.array_equal(np.einsum('ijk,ljk->il',phi,phi),6*np.eye(7))
    # contraction with the vertical vector A n obstructs a purely vertical exterior derivative
    i=np.einsum('i,ijk->jk',A[1:,0],phi)
    assert np.isclose(np.sum(i*i)/2,3)
    return dict(stabilizers=dims,norm_squared_phi=float(np.sum(phi**2)/6),mixed_curvature_factor=float(np.sum(i*i)/2),noninvariant_rotation=float(np.linalg.norm(action(other)-O)))
if __name__=='__main__':print(json.dumps(run(),indent=2))