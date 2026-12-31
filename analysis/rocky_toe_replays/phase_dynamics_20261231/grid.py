from unittest.mock import patch
import numpy as np
import cubic
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
def test():
    with patch.object(cubic,"check",lambda bags,adj,x,n:(bags,adj,x)):
        bags,adj,x=cubic.test(3)
    cubic.check(bags,adj,x,3)
    owner={i:k for k,B in enumerate(bags.values()) for i in B}
    keys=list(bags); n=len(owner)
    index=dict(zip(owner,range(n)))
    mass=np.array([1/len(bags[keys[k]]) for k in owner.values()])
    D=diags(mass**(-.5))
    Z=csr_matrix((np.sqrt(mass),(range(n),list(owner.values()))),shape=(n,27))
    contacts={};inner=[]
    for i,k in owner.items():
        for j in adj[i]:
            if j not in owner or i>=j:continue
            l=owner[j]
            e=(index[i],index[j])
            if l==k:inner.append(e)
            elif sum(abs(a-b) for a,b in zip(keys[k],keys[l]))==1:
                contacts.setdefault(tuple(sorted((k,l))),[]).append(e)
    assert len(contacts)==54
    def lap(E):
        i,j,w=zip(*E)
        A=csr_matrix((w,(i,j)),shape=(n,n))
        A=A+A.T
        return D@(diags(np.asarray(A.sum(1)).ravel())-A)@D
    B=lap([(i,j,1/len(es)) for es in contacts.values() for i,j in es])
    A=lap([(i,j,1.) for i,j in inner])
    assert np.linalg.norm((A@Z).data)<1e-8
    R=(Z.T@B@Z).toarray()
    from itertools import product
    expected=sorted(sum(t) for t in product([0,1,3],repeat=3))
    assert np.allclose(np.linalg.eigvalsh(R),expected)
    out=[]
    for k in [1,10,100,1000]:
        ev=eigsh(k*A+B,k=28,sigma=-.1,return_eigenvectors=False,v0=np.random.default_rng(41).normal(size=n))
        ev.sort()
        out.append([k,ev[1],ev[3],max(abs(ev[:27]-expected)),ev[27]])
    assert out[-1][3]<.01
    return out
