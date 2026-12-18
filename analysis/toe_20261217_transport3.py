"""Three-dimensional Galerkin half-density transport, exact integer tests.
Suppress i, multiply the generator by two. Indices are integer momenta.
"""
from itertools import product
from pathlib import Path
import numpy as np,json
from scipy.sparse import coo_matrix,diags
def run(N):
    k=np.array(list(product(range(-N,N+1),repeat=3)))
    def L(q,v):
        ok=np.max(abs(k+q),axis=1)<=N
        col=np.where(ok)[0]
        row=(k[ok]+q+N)@np.array([(2*N+1)**2,2*N+1,1])
        return coo_matrix(((2*k[ok]+q)@v,(row,col)),shape=(len(k),len(k))).tocsr()
    def bracket(a,b):
        q,v=a
        r,w=b
        return q+r,2*((v@r)*w-(w@q)*v)
    def op(a):return L(*a)
    def comm(A,B):return A@B-B@A
    def peak(X):return int(abs(X).max())
    a,b,c,d=np.array([[[1,0,0],[2,1,-1]],[[0,1,0],[-2,3,0]],[[0,0,1],[1,-2,1]],[[-1,0,0],[0,2,1]]])
    A,B,C,D=map(op,[a,b,c,d])
    assert peak(A.T-L(-a[0],a[1]))==0
    assert not peak(comm(A,comm(B,C))+comm(B,comm(C,A))+comm(C,comm(A,B)))
    core=diags((np.max(abs(k),axis=1)<=N-2).astype(int),dtype=int)
    H=comm(A,comm(B,comm(C,D)))
    error=H-op(bracket(a,bracket(b,bracket(c,d))))
    assert peak(H@core)>0 and not peak(error@core)
    # Opposite shifts give a boundary projector weighted by k.
    r=np.array([-a[0],a[1]])
    R=op(r)
    leakage=comm(A,R)-op(bracket(a,r))
    assert peak(leakage)>0 and not peak(leakage@core)
    # A scalar multiplication operator (shift) under adjoint action
    q=b[0]
    M=L(q,[0,1,0])
    M.data[:]=1
    q2=q+a[0]
    target=L(q2,[0,1,0])
    target.data[:]=2*(a[1]@q)
    assert not peak((comm(A,M)-target)@core)
    return dict(cutoff=N,dimension=len(k),nested_core_peak=peak(H@core),
                nested_core_error=peak(error@core),boundary=peak(leakage),
                continuum_peak=peak(op(bracket(a,r))))
rows=[run(n) for n in (3,5,8,12)]
print(rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
