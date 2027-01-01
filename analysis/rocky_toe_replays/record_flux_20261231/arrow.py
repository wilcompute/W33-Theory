"""Reversible birth and deletion on a rooted direct sum."""
import numpy as np


def test():
    n = 480
    H = np.diag(np.ones(n-1),1)
    H += H.T
    E,U = np.linalg.eigh(H)
    rows = []
    for t in [1,4,16,64,160]:
        amp = U@(np.exp(-1j*t*E)*U[0])
        p = abs(amp)**2
        assert abs(p.sum()-1)<1.e-12
        mean = float(p@np.arange(n))
        back = U@(np.exp(1j*t*E)*(U.T@amp))
        assert np.linalg.norm(back-np.eye(n)[0])<1.e-11
        rows.append([t,mean,mean/t,float(p[0]),float(p[-1])])
    assert abs(mean/t-16/(3*np.pi))<.01
    # A genuinely nonuniform, history-dependent branch law, full tree of depth six.
    d = 6
    size = (3**(d+1)-1)//2
    k = (size-1)//3
    rng = np.random.default_rng(448)
    p = rng.dirichlet([1,2,3],size=k)
    a = np.sqrt(p)*np.exp(2j*np.pi*np.arange(3)/3)
    def up(v):
        return np.r_[0,(a*v[:k,None]).ravel()]
    def down(v):
        return np.r_[np.sum(a.conj()*v[1:].reshape(k,3),axis=1),np.zeros(size-k)]
    v = np.eye(1,size)[0]
    vec = [v]
    for _ in range(d):
        vec.append(up(vec[-1]))
    M = np.stack(vec).T
    assert np.allclose(M.conj().T@M,np.eye(d+1))
    assert np.allclose(np.stack([up(v)+down(v) for v in vec]).T,M@H[:d+1,:d+1])
    return dict(radial=rows,limit=16/(3*np.pi),tree_size=size)

if __name__=='__main__':
    print(test())
