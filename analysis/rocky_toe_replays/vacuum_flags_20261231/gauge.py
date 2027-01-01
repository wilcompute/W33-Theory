"""Check the bifundamental stabilizer with all infinitesimal generators."""
from vacuum import *
def generators():
    for j in range(3):
        T=np.zeros((3,3),complex)
        T[j,j-1]=1
        yield (T+T.T)/2
        yield (T-T.T)*.5j
    yield np.diag([1,-1,0])/2
    yield np.diag([1,1,-2])/np.sqrt(12)
def left(a,b):
    H=np.zeros((3,3,3),complex)
    H[:,0,0]=a;H[:,0,1]=b
    V=np.stack([T@H for T in generators()]+[-H@T for T in generators()]).reshape(16,-1)
    return 24-np.linalg.matrix_rank(np.hstack([V.real,V.imag]),tol=1e-8)
def test():
    from collections import Counter
    out=Counter(left(a,b) for a,b in product(vac,repeat=2))
    assert out=={15:6,12:30}
    return {str(k):v for k,v in out.items()}
