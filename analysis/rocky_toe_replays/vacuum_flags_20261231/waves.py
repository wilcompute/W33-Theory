"""Keep only same-birth edges and edges between consecutive birth rounds."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'interacting_slices_20261231'))
from reconnect import initialize,layer
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
def test():
    m,c,x=initialize()
    start=m.vertices
    age=[];out=[]
    for n in range(1,9):
        age.extend([n-1]*len(layer(m,c,x)))
        if n<2:continue
        z=np.array(age)
        i,j=np.array([(i-start,j-start) for i,j in m.deg if min(i,j)>=start and abs(z[i-start]-z[j-start])<=1]).T
        A=csr_matrix((np.ones(len(i)),(i,j)),shape=(len(z),)*2)
        A=A+A.T
        L=diags(np.asarray(A.sum(1)).ravel())-A
        U=np.eye(n)[z]/np.sqrt(np.bincount(z))
        R=U.T@(L@U)
        assert np.allclose(L@U,U@R)
        e=8-4*np.sqrt(3)*np.cos(np.pi*np.arange(1,n)/n)
        assert np.allclose(np.linalg.eigvalsh(R)[1:],e)
        ev=np.sort(eigsh(L,k=5,which='SA',return_eigenvectors=False,v0=np.random.default_rng(n).normal(size=len(z)),tol=1e-8))
        assert abs(ev[0])<1e-7 and ev[1]>0
        out.append([n,len(z),float(e[0]),float(ev[1])])
    return out
if __name__=='__main__':print(test())
