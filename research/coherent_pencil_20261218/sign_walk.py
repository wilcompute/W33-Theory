"""Exact central mixing and four-port time routing for the induced 128-state walk."""
from transition_net import *
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)]
    z=y[~(y*w@y.T==7).any(1)];A=(z*w@z.T==5).astype(np.int64);I=np.eye(128,dtype=np.int64)
    G=next(actions());lut={tuple(v):i for i,v in enumerate(z)}
    K=sum(I[[lut[tuple(v)] for v in z@G[g]]] for g in (0,3,32,35))
    assert (K@K==4*K).all() and (K<=1).all()
    assert not (A@K-K@A).any()
    t=4*I-K;B=A+2*I
    assert not (t@B@(B-8*I)@(B-16*I)).any()
    # The invariant sector eigenvalues must be 2 mod 8.
    assert not (K@(A+6*I)@(A-2*I)@(A-10*I)@(A-26*I)).any()
    X=z[:,7:]
    assert not (K@X).any()
    # Site-derived orthogonal projector. No charge or seed fed to this formula.
    L=t@B@(24*I-B)
    assert np.array_equal(L,16*(X[:,:4]@X[:,:4].T)+32*(X[:,4:]@X[:,4:].T))
    assert np.array_equal(L@L,512*L)
    evals,V=np.linalg.eigh(A)
    walk=lambda u:(V*np.exp(1j*u*evals))@V.T
    P=K/4
    err=np.max(abs(walk(np.pi/4)-1j*(2*P-I)))
    assert err<1e-12
    def route(e):
        def clock(r):return walk((1+e)*np.pi*r/16)*np.exp(1j*np.pi*r/8)
        J=(I+1j*walk((1+e)*np.pi/4))/2
        vals=[clock(r) for r in range(4)]
        F=[sum((1j)**(-k*r)*a for r,a in enumerate(vals))@J/4 for k in range(4)]
        for k,Z in [(1,X[:,4:]),(2,X[:,:4])]:
            if not e:assert np.allclose(F[k],Z@Z.T/(16 if k==1 else 32))
        light=L/512
        return dict(offset=e,spin=float(np.linalg.norm(F[1]@X[:,4:])**2/256),
           higgs=float(np.linalg.norm(F[2]@X[:,:4])**2/128),
           dark_into_light=float(sum(np.linalg.norm(f@(I-light))**2 for f in F[1:3])/108))
    return dict(quarter_error=float(err),fibers=32,ports=[76,16,4,0],trivial=32,tests=[route(e) for e in [0,.001,.01,.05]])
if __name__=='__main__':print(json.dumps(run(),indent=2))
