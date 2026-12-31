from reconnect import initialize,layer,link,sub
from itertools import permutations
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
import numpy as np
def gap(edges,B):
    u,v=zip(*edges)
    A=csr_matrix((np.ones(len(u)),(u,v)),shape=(B.shape[0],)*2)
    A=A+A.T
    L=diags(np.asarray(A.sum(axis=1)).ravel())-A
    D=B.T@L@B
    assert np.linalg.norm((L@B-B@D).data)<1e-9
    if D.shape[0]<10:return float(np.linalg.eigvalsh(D.toarray())[0])
    return float(eigsh(D,k=1,which='SA',v0=np.random.default_rng(31).normal(size=D.shape[0]),return_eigenvectors=False)[0])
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
        if step<2:continue
        seen=set()
        row=[];col=[];data=[];k=0
        for i in range(x+1,m.vertices):
            if i in seen:continue
            orbit={a[i] for a,_ in actions}
            seen.update(orbit)
            if len(orbit)==4:continue
            assert len(orbit)==12
            for j in range(3):
                block={g[min(orbit)] for g,h in actions if h}
                orbit-=block
                for t in block:
                    row.extend([t,t]);col.extend([k,k+1])
                    data.extend([[1,-1,0][j]/np.sqrt(8),[1,1,-2][j]/np.sqrt(24)])
            k+=2
        B=csr_matrix((data,(row,col)),shape=(m.vertices,k))
        assert k==3**(step-1)-1
        full=gap(m.deg,B)
        surface=gap(sorted({e for f in link(m,x) for e in sub(f,2)}),B)
        assert full>=1+surface-1e-8
        out.append([step,full,surface,surface*3**step])
    return out
if __name__=='__main__':print(test())
