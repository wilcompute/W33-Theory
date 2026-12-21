"""Exact component test and a linearized symmetric-tensor countercheck."""
import numpy as np,json
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from marked_peres import words
from collections import Counter

def graph(n):
    x=words(n)
    d=(np.roll(x,-1,1)-x)%3
    k=3*((np.roll(x,1,1)-x)*d%3)+(np.roll(x,-2,1)-x)*d%3
    v,i=np.where(np.isin(k,[1,6,7]))
    y=x[v].copy()
    for j in (i,(i+1)%n):y[np.arange(len(v)),j]-=d[v,i]
    w=(y%3)@3**np.arange(n-1,-1,-1)
    A=coo_matrix((np.ones(len(v)),(v,w)),shape=(len(x),len(x))).tocsr()
    c,h=connected_components(A,directed=False)
    deg=(np.bincount(v,minlength=len(x))==1)&(np.bincount(w,minlength=len(x))==1)
    valid=np.bincount(h[~deg],minlength=c)==0
    sizes=np.bincount(h)
    return dict(n=n,nullity=c,frozen=int(sum(sizes==1)),largest=int(max(sizes)),
        cycles=dict(Counter(map(int,sizes[valid]))))
def tensor():
    B=[]
    for i in range(3):
        for j in range(i,3):
            a=np.zeros((3,3))
            a[i,j]=a[j,i]=1
            B.append(a/np.linalg.norm(a))
    B=np.array(B)
    ranks=[]
    for v in ([1,0,0],[1,1,0],[1,1,1],[1,2,3]):
        q=np.array(v)/np.linalg.norm(v)
        D=np.vstack([(B@q).T,B.trace(axis1=1,axis2=2)])
        P=np.eye(6)-np.linalg.pinv(D)@D
        strain=np.stack([np.einsum('ijk,j,k->i',B,q,a) for a in np.eye(3)])
        assert np.linalg.norm(P@strain.T)<1e-12 and np.linalg.matrix_rank(D)==4
        ranks.append([v,int(np.linalg.matrix_rank(strain)),round(np.trace(P)),float(np.linalg.norm(P@strain.T))])
    return ranks
if __name__=='__main__':print(json.dumps(dict(graphs=[graph(n) for n in [10,11,12]],tensor=tensor())))
