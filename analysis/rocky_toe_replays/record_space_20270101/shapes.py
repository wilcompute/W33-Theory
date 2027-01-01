"""Shape map from four complex readout rays, and a reciprocal two-tick realization."""
import numpy as np,json
from pathlib import Path
from scipy.linalg import null_space
I=np.eye(4)
s=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def adj(A):return A.conj().T
def effects(V):
    return np.array([np.outer(row.conj(),row) for row in V])
def decode(C):
    # reconstruct G using transition intensities and the diagonal signs of reflection
    P=(I+C)/2
    t=P.diagonal().real
    tr=s.T@t
    G=(s.T@abs(P)**2@s-np.outer(tr,tr)/2)/2
    return G,tr/2
def build(B):
    # B is a test target, not an input in the forward map
    A=np.linalg.cholesky(B)
    r=np.linalg.norm(s@A,axis=1)
    c=4/r.sum()
    A=c*A
    t=c*r
    b=s.T@t/4
    E=(t[:,None,None]*np.eye(2)+np.einsum('ia,ajk->ijk',s@A,pauli))/4
    w,Q=np.linalg.eigh(E)
    V=Q[:,:,1].conj()*np.sqrt(w[:,1,None])
    assert np.allclose(adj(V)@V,np.eye(2)) and np.allclose(effects(V),E)
    W=V.conj()@(1j*pauli[1])
    R=np.column_stack([W,null_space(adj(W))])@adj(np.column_stack([V,null_space(adj(V))]))
    C=2*V@adj(V)-I
    assert np.allclose(R@V,W) and np.allclose(adj(R)@R,I)
    G,y=decode(C)
    assert np.allclose(G,c*c*B) and np.allclose(b,y)
    return V,W,R,C,G,b,A
def run():
    rng=np.random.default_rng(965)
    errors=[]
    for j in range(96):
        F=rng.normal(size=(3,3))
        B=F@F.T+.03*np.eye(3)
        V,W,R,C,G,b,A=build(B)
        assert np.isclose(G.trace(),1+b@b)
        assert np.allclose(G[[1,2,0],[2,0,1]],b+b[[1,2,0]]*b[[2,0,1]])
        for k in np.eye(3):
            D=np.diag(s@k)
            H=(adj(V)@D@V-adj(W)@D@W)/2
            assert np.allclose(H,np.einsum('a,aij->ij',k@A,pauli))
            assert np.allclose(H@H,k@G@k*np.eye(2))
        k=rng.normal(size=3);k/=np.linalg.norm(k)
        delta=1e-7
        shift=np.diag(np.exp(-1j*delta*(s@k)))
        U=adj(R)@adj(shift)@R@shift@C
        assert np.allclose(adj(U)@U,I)
        speeds=np.sort(abs(np.angle(np.linalg.eigvals(U))))[:2]/(2*delta)
        errors.append(float(max(abs(speeds-np.sqrt(k@G@k)))))
    print(max(errors)); assert max(errors)<1.e-6
    # All five traceless directions, rank test of actual inverse under perturbation.
    basis=[np.diag([1,-1,0]),np.diag([0,1,-1])]
    for a,b in [(0,1),(0,2),(1,2)]:
        E=np.zeros((3,3)); E[a,b]=E[b,a]=1
        basis.append(E)
    def normalized(B):
        G=decode(build(B)[3])[0]
        return G/G.trace()
    d=1.e-5
    tangent=np.array([(normalized(I[:3,:3]+d*H)-normalized(I[:3,:3]-d*H))/(2*d) for H in basis])
    assert np.linalg.matrix_rank(tangent.reshape(5,9))==5
    modes=0
    for v in np.ndindex(8,8,8):
        if sum(v)==0:continue
        q=np.sin(np.pi*np.array(v)/8);q/=np.linalg.norm(q)
        H=np.eye(3)-np.outer(q,q)
        TT=np.array([H@g@H-H*np.trace(H@g)/2 for g in tangent])
        assert np.linalg.matrix_rank(TT.reshape(5,9),tol=1.e-8)==2
        modes+=1
    out=dict(shape_trials=len(errors),max_error=max(errors),tangent_rank=5,transverse_modes=modes)
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
