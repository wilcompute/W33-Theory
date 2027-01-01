"""Eight primitive substeps. Local surjectivity for a general 3+1 cone."""
from shapes import *
basis=[np.diag([1,-1,0]),np.diag([0,1,-1])]
for a,b in [(1,2),(2,0),(0,1)]:
    E=np.zeros((3,3));E[a,b]=E[b,a]=1
    basis.append(E)
basis=np.array(basis)
def frame(A):return np.column_stack([A,null_space(adj(A))])
def make(x):
    # x[:5] common shear, x[5:8] antisymmetric shear, x[8] rotation
    mean=np.eye(3)+np.einsum('i,ijk->jk',x[:5],basis)
    diff=np.einsum('i,ijk->jk',x[5:8],basis[2:])
    V=build(mean+diff)[0]
    W=build(mean-diff)[1]
    theta=np.pi/3+x[8]
    H=np.zeros((3,2,2),complex)
    frames=[]
    for axis in s/np.sqrt(3):
        R=np.cos(theta/2)*np.eye(2)-1j*np.sin(theta/2)*np.einsum('i,ijk->jk',axis,pauli)
        for A,sign in [(V@R,1),(W@R,-1)]:
            H+=sign*np.einsum('ai,ajk->ijk',s,effects(A))/8
            frames.append((sign,frame(A)))
    velocity=np.trace(H,axis1=1,axis2=2).real/2
    A=np.einsum('ijk,lkj->il',H,pauli).real/2
    G=A@A.T
    return np.r_[velocity,G[np.triu_indices(3)]],H,frames
def run():
    h=1e-5
    J=np.column_stack([(make(x*h)[0]-make(-x*h)[0])/(2*h) for x in np.eye(9)])
    w=np.linalg.svd(J,compute_uv=False)
    assert w[-1]>.01
    baseline=make(np.zeros(9))[0]
    assert np.allclose(baseline,np.r_[np.zeros(3),(np.eye(3)*4/27)[np.triu_indices(3)]])
    rng=np.random.default_rng(717)
    errors=[]
    for _ in range(40):
        x=rng.normal(size=9)*.05
        m,H,frames=make(x)
        k=rng.normal(size=3); k/=np.linalg.norm(k)
        dx=1e-6
        C=np.diag([1,1,-1,-1])
        U=C.copy().astype(complex)
        for sign,F in frames:
            U=adj(F)@np.diag(np.exp(-1j*dx*sign*(s@k)))@F@U
        assert np.allclose(adj(U)@U,np.eye(4))
        ev=-np.angle(np.linalg.eigvals(U))
        observed=np.sort(ev[np.argsort(abs(ev))[:2]])/(8*dx)
        expect=np.linalg.eigvalsh(np.einsum('i,ijk->jk',k,H))
        errors.append(float(max(abs(observed-expect))))
    print('sv',w,'wave',max(errors))
    assert max(errors)<1.e-5
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(jacobian=J.tolist(),singular=w.tolist(),wave_error=max(errors)),indent=1)+'\n')
if __name__=='__main__':run()
