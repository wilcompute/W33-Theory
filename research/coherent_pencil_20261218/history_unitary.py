"""All in-sector forward exchanges, one-event obstruction and a reversible coin extension."""
import numpy as np,json
from collections import Counter
from scipy.sparse import csr_matrix,eye,kron,block_diag
from scipy.sparse.csgraph import connected_components
from intrinsic_schedule import cycles,step

def histories():
    X=[tuple(map(int,x)) for c in cycles() for x in c]
    I={x:i for i,x in enumerate(X)}
    F=np.array([I[step(x)[1]] for x in X])
    n=len(X)
    E=[]
    for i,x in enumerate(X):
        for j in range(12):
            a,b=x[j],x[(j+1)%12]
            if a==b:continue
            y=list(x)
            y[j],y[(j+1)%12]=(2*a-b)%3,a
            if tuple(y) in I:E.append((i,I[tuple(y)]))
    A=csr_matrix(([1]*len(E),tuple(zip(*E))),shape=(n,n))
    return X,F,A

def main():
    X,F,A=histories()
    n=len(X)
    Q=A@A.T
    Q.setdiag(0)
    assert Q.max()==1 and A.max()==1
    # Relabel output F(j) as j. Every perfect matching is a permutation
    # and hence uses only edges lying inside strongly connected components.
    B=A[:,F].tocoo()
    _,h=connected_components(B,connection='strong')
    alternate=[(i,j) for i,j in zip(B.row,B.col) if h[i]==h[j] and i!=j]
    g=np.arange(n)
    for i,j in alternate:g[i]=j
    assert len(set(g))==n and sum(g!=np.arange(n))==len(alternate)==432
    G=F[g]
    R=np.argsort(F)
    def perm(p):return csr_matrix((np.ones(n),(p,np.arange(n))),shape=(n,n))
    q=-.5+1j*np.sqrt(3)/6
    coin=np.eye(3)+q*np.ones((3,3))
    U=block_diag([perm(p) for p in (F,G,R)])@kron(coin,eye(n))
    err=float(abs(U.conj().T@U-eye(n*3)).max())
    assert err<1e-12 and np.allclose(abs(U.data[abs(U.data)>0])**2,1/3)
    # Reconstruct every coin-controlled one-bond route. Reverse uses R^-1.
    for p,direction in [(F,1),(G,1),(R,-1)]:
        for i,j in enumerate(p):
            x,y=X[i],X[j]
            if direction<0:x,y=y,x
            changed=[k for k in range(12) if x[k]!=y[k]]
            assert len(changed)==2
            a,b=changed if changed!=[0,11] else [11,0]
            assert (a+1)%12==b and (y[a],y[b])==((2*x[a]-x[b])%3,x[a])
    # Kinematic support for coherent blocks ending at F^t of input labels.
    table=[]
    P=np.arange(n)
    M=eye(n,format='csr')
    for t in range(1,10):
        P=F[P]
        M=M@A
        M.data[:]=1
        L=M[:,P]
        D=L.multiply(L.T)
        D.setdiag(0)
        D.eliminate_zeros()
        table.append([t,int(D.nnz//2),int(D.multiply(D@D).sum()//6)])
    print(json.dumps(dict(forward_edges=A.nnz,max_overlap=int(Q.max()),
        alternating_components=dict(Counter(map(int,np.bincount(h)))),
        changed=len(alternate),dimension=3*n,unitarity_error=err,
        distinct_destinations=dict(Counter(len(set(t)) for t in zip(F,G,R))),
        layers_pairs_triangles=table)))
if __name__=='__main__':main()
