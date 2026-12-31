import numpy as np
from auto import history
from scipy.sparse import csr_matrix,diags
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import spsolve
def probe(mode,n):
    M=history(mode,n,stats=False)
    i,j=zip(*M.deg)
    A=csr_matrix((np.ones(len(i)),(i,j)),shape=(21+n,)*2)
    A=A+A.T
    L=diags(A@np.ones(21+n))-A
    # Endpoints of a diameter, exact causal threshold under nearest-neighbor propagation.
    d=shortest_path(A,directed=False,unweighted=True)
    u,v=np.unravel_index(d.argmax(),d.shape)
    x=np.zeros(n+21)
    x[u]=1
    for tick in range(int(d[u,v])):
        assert x[v]==0
        x=(A@x>0).astype(float)
    assert x[v]==1
    b=np.eye(1,n+21,u).ravel()-np.eye(1,n+21,v).ravel()
    a=spsolve(L.tocsc()[:-1,:-1],b[:-1])
    R=a@b[:-1]
    return dict(diameter=int(d.max()),resistance=float(R),commute=float(2*len(i)*R))
def test():
    return {m:[probe(m,k) for k in [100,200,400,800]] for m in ['old','young','uniform']}
if __name__=='__main__':print(test())
