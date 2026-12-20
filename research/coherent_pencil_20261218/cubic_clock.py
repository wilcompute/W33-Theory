"""A cyclic permutation of the three matrix slots versus a relative phase clock."""
import numpy as np,json
from itertools import product
from tangent import columns
w=np.exp(2j*np.pi/3)
def cubic(v):
    a,b,c=v.reshape(3,3,3)
    return sum(np.linalg.det(x) for x in [a,b,c])-np.trace(a@b@c)
def grad(v):
    a,b,c=v.reshape(3,3,3)
    return np.array([np.linalg.det(x)*np.linalg.inv(x).T-(y@z).T for x,y,z in [(a,b,c),(b,c,a),(c,a,b)]]).ravel()
def test():
    rng=np.random.default_rng(871)
    T=np.roll(np.eye(27),9,axis=0)
    U=np.diag([1,w,1])
    R=np.kron(np.eye(3),np.kron(U,U.conj()))
    v=rng.normal(size=27)+1j*rng.normal(size=27)
    # The span of vv' in the linearized invariant condition is sampled.
    X=rng.normal(size=(840,27))
    Y=np.array([np.outer(grad(x),x).ravel() for x in X])
    _,s,V=np.linalg.svd(Y,full_matrices=False)
    assert (s<1e-8).sum()==78
    L=V[-78:].reshape(78,27,27)
    assert np.linalg.norm(np.einsum('i,nij,j->n',grad(v),L,v))<1e-8
    def inspect(G):
        assert np.allclose(G@G@G,np.eye(27)) and abs(cubic(G@v)-cubic(v))<1e-10
        H=(G@L@G.conj().T).reshape(78,-1)@V[-78:].T
        def dims(A):
            return [int(np.rint(np.trace((np.eye(len(A))+w**(-k)*A+w**(-2*k)*A@A)/3).real)) for k in range(3)]
        result=dict(fundamental=dims(G),adjoint=dims(H))
        if result['adjoint'][0]<78:
            m=result['adjoint'][0]
            B=(np.linalg.svd(H.T-np.eye(78))[2][-m:].conj()@V[-78:]).reshape(m,27,27)
            assert np.allclose(G@B,B@G)
            flat=B.reshape(m,-1)
            bracket=(B[:,None]@B[None,:]-B[None,:]@B[:,None]).reshape(m*m,-1)
            C=bracket@flat.conj().T
            assert np.linalg.norm(C@flat-bracket)<1e-8
            result['center']=m-int(np.linalg.matrix_rank(C,tol=1e-8))
            if m==24:
                # Commutant of ad on the fixed algebra. Check all generators after SVD.
                A=C.reshape(m,m,m)
                gens=np.einsum('ki,ijl->kjl',rng.normal(size=(3,m)),A)
                M=np.vstack([np.kron(x,np.eye(m))-np.kron(np.eye(m),x.T) for x in gens])
                _,ss,Y=np.linalg.svd(M,full_matrices=False)
                comm=Y[ss<1e-8].conj().reshape(-1,m,m)
                assert all(np.allclose(z@A,A@z) for z in comm)
                Z=sum((j+1)*z for j,z in enumerate(comm))
                ev=np.linalg.eigvals(Z)
                result['ideals']=sorted(set(int(sum(abs(e-ev)<1e-6)) for e in ev))
                result['commutant']=len(comm)
        return result
    return {k:inspect(g) for k,g in [('cycle',T),('relative',R),('combined',R@T),('center',w*np.eye(27))]}
def clock(shape):
    t=np.arange(600)*np.pi/300
    def overlap(u):
        W=columns(shape,u)
        return abs(np.vdot(W[:,0],W[:,2]))**2
    D=np.array([[overlap(u+2*np.pi*j/3) for j in range(3)] for u in t])
    assert max(np.ptp((D**k).mean(1)) for k in [1,2])<1e-12
    # Symmetric pair energy with no imposed phase relation
    return dict(relative=[np.ptp((D**k).mean(1)) for k in [1,2,3]],
                identical=np.ptp(D[:,0]))
if __name__=='__main__':
    print(json.dumps(dict(actions=test(),shapes={i:clock(x['shape']) for i,x in json.load(open('flavor_frames.json')).items()}),indent=2))
