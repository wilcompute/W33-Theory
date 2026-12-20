"""Exact regular-sector cubic and rank of a correlated two-index VEV."""
from regular_sector import run as regular
import numpy as np,itertools,json
def run():
    M=np.array(regular()['F']).reshape(24,3,3)
    sign=np.rint(np.linalg.det(M)).astype(int)
    eps=np.zeros((3,3,3),int)
    for p in itertools.permutations(range(3)):eps[p]=round(np.linalg.det(np.eye(3)[list(p)]))
    def tri(s):return np.einsum('n,nia,njb,nkc->ijkabc',s,M,M,M)
    e=np.einsum('ijk,abc->ijkabc',eps,eps)
    assert np.array_equal(tri(sign),4*e)
    assert np.array_equal(tri(sign**2),4*abs(e))
    # A faithful channel test, with the Higgs in a full 3 by 3 block.
    def mass(T,X):return np.einsum('ijkabc,kc->iajb',T,X).reshape(9,9)
    rows=[]
    for a in ([1,0,0],[1,1,0],[1,1,1],[1,2,3]):
        H=mass(e,np.diag(a))
        assert np.isclose(np.linalg.det(H),-2*np.prod(a)**3)
        rows.append(dict(vev=a,singular=np.linalg.svd(H,compute_uv=False).round(8).tolist()))
    # Symmetric channel has the opposite off-diagonal swap sign.
    p=mass(abs(e),np.eye(3,dtype=int))
    q=mass(e,np.eye(3,dtype=int))
    sing=np.eye(3).ravel()
    assert np.array_equal(q@q,np.eye(9)+np.outer(sing,sing))
    assert np.array_equal(p@p,q@q)
    # Standard Higgs in one index gives rank 2. The other index can
    # supply an antisymmetric gauge commutator, not a scalar constant.
    for i in range(3):
        for j in range(3):
            assert np.array_equal(np.einsum('na,nb->ab',M[:,i],M[:,j]),8*(i==j)*np.eye(3))
    return dict(triple_factor=4,bilinear_factor=8,masses=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))