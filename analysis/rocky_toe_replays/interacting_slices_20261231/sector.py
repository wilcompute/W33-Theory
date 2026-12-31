"""Exact decoupling from the hub and seed by tetrahedral symmetry."""
from reconnect import initialize,layer,link
from itertools import permutations
from scipy.sparse import csr_matrix,eye
import numpy as np
def test():
    m,c,x=initialize()
    boundary=sorted(set.union(*map(set,link(m,x))))
    actions=[]
    for p in permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
        a=list(range(x+1))
        for i,v in enumerate(boundary):a[v]=boundary[p[i]]
        actions.append((a,all(p[p[i]]==i for i in range(4))))
    out=[]
    for step in range(1,8):
        ids=layer(m,c,x)
        for g,_ in actions:
            g.extend([ids[tuple(sorted(g[i] for i in t))] for t in ids])
        u,v=zip(*m.deg)
        n=m.vertices
        A=csr_matrix((np.ones(len(u),int),(u,v)),shape=(n,n))
        A=A+A.T
        L=csr_matrix((np.asarray(A.sum(axis=1)).ravel(),(np.arange(n),np.arange(n))),shape=A.shape)-A
        I=eye(n,dtype=np.int64,format='csr')
        P=sum((2 if klein else -1)*I[a] for a,klein in actions)
        # P = 12(P_Klein - P_A4) annihilates the symmetry-breaking exterior.
        assert (P@P-12*P).nnz==0 and P[:x+1].nnz==0
        assert (P@A-A@P).nnz==0 and (P@L-L@P).nnz==0
        rank=int(P.diagonal().sum()//12)
        assert rank==3**(step-1)-1
        out.append([step,n,rank])
    return out
if __name__=='__main__':print(test())
