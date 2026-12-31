"""All local equilibrium + scale tests instead of one selected stencil."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'record_gluing_20261231'))
import lattice as lat
from itertools import product
import numpy as np
import scipy.linalg as la
def test():
    E=np.array(lat.E)
    V=np.array(list(product(range(4),repeat=3)))
    G=np.eye(3)-np.ones((3,3))/4
    l=np.diag(E@G@E.T)
    links=[(i,j,V.tolist().index((v+e).tolist())) for i,v in enumerate(V) for j,e in enumerate(E) if max(v+e)<4]
    m=len(links)
    D=np.zeros((m,64,4))
    C=np.zeros((m,7))
    for a,(i,j,k) in enumerate(links):
        D[a,i,:3]=-E[j]
        D[a,k,:3]=E[j]
        D[a,[i,k],3]=l[j]
        C[a,j]=1
    Z=la.null_space(D.reshape(m,-1).T)
    U=Z.T@C
    assert np.linalg.matrix_rank(U,tol=1e-9)==1
    target=np.array([(-1)**(sum(e)+1) for e in E])
    w=Z@la.lstsq(U.T,target,cond=1e-10)[0]
    assert np.linalg.norm(C.T@w-target)<1e-10
    # Represent the selected edge stress as a complete-graph stress matrix.
    O=np.zeros((64,64))
    for a,(i,j,k) in zip(w,links):
        O[i,i]+=a;O[k,k]+=a;O[i,k]-=a;O[k,i]-=a
    anchors=[0,1,4,16]
    B=np.column_stack([np.ones(64),V])
    free=[v for v in range(64) if v not in anchors]
    Y=np.eye(64)[:,free]
    Y[anchors]=-np.linalg.solve(B[anchors].T,B[free].T)
    assert np.allclose(O,Y@O[np.ix_(free,free)]@Y.T)
    # Polarize through the origin. Each mixed circuit drops that anchor,
    # leaving at most the other three anchors and two free vertices.
    assert np.all(Y[0]!=0)
    C0=O[np.ix_(free,free)]
    T=Y/Y[0]
    P=C0*Y[0,:,None]*Y[0,None,:]
    def assemble(P):
        out=(T*P.sum(axis=1))@T.T
        for i in range(len(free)):
            for j in range(i):
                v=T[:,i]-T[:,j]
                assert np.count_nonzero(v)<=5 and np.linalg.norm(B.T@v)<1e-12
                out-=P[i,j]*np.outer(v,v)
        return out
    err=float(np.linalg.norm(assemble(P)-O))
    assert err<1e-10
    # Evaluate moment sums. Leading compatible second-order jet is tested
    # after removal of the unit-cell obstruction.
    X=np.array([V[i] for i,j,k in links])
    rows=[]
    for u in [[1,2,-3],[1,0,0],[1,1,1]]:
        for h in [.2,.1,.05,.025,.0125]:
            k=np.array(u)*h
            F=np.exp(1j*(X@k))[:,None]*C
            A=Z.T@F
            z=np.exp(1j*(E@k))
            gauge=np.column_stack([(z-1)[:,None]*E,(1+z)*l])
            assert np.linalg.norm(A@gauge)<1e-11
            s=la.svdvals(A)[:3]
            rows.append([u,h,s.tolist()])
    return dict(local_circuit_error=err,edges=m,tests=Z.shape[1],homogeneous_rank=1,norm=float(w@w),
                reconstruction_error=float(np.linalg.norm(O-Y@O[np.ix_(free,free)]@Y.T)),singular=rows)
if __name__=='__main__':print(test())
