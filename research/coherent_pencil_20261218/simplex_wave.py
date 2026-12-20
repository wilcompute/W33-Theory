"""Second-order simplex differences on the connected translation lattice."""
from relative_triplet import triplet
import numpy as np,json,itertools
def run():
    V=triplet()
    # Primitive phases are differences relative to corner zero.
    R=V[1:]-V[0];assert abs(round(np.linalg.det(R)))==16
    I=np.eye(3)
    B=np.array([np.diag(v) for v in I]+[(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in itertools.combinations(I,2)])
    census=[]
    for n in (7,12,20,32):
        theta=np.indices((n,n,n)).reshape(3,-1).T*(2*np.pi/n)
        u=np.exp(1j*np.c_[np.zeros(len(theta)),theta])
        q=u@V/4
        freq2=(abs(q)**2).sum(1)
        assert np.allclose(freq2,1-abs(u.mean(1))**2)
        ix=freq2>1e-12;assert sum(~ix)==1
        F=np.einsum('aij,nj->nia',B,q[ix].conj())
        F=np.concatenate([F,np.broadcast_to(B.trace(axis1=1,axis2=2),(len(F),1,6))],axis=1)
        s=np.linalg.svd(F,compute_uv=False)
        assert np.min(s)>1e-6
        census.append(dict(n=n,nonzero=int(sum(ix)),min_constraint_singular=float(s.min()),dimension_per_nonzero=2))
    poles=[]
    for k in np.array([[1.,0,0],[1,1,1],[2,3,5]]):
        k=k/np.linalg.norm(k)
        poles.append([float(np.linalg.norm(np.exp(1j*r*V@k)@V/4)/r) for r in [.001,.01,.1]])
    return dict(cell_index=16,census=census,speeds=poles)
if __name__=='__main__':print(json.dumps(run(),indent=2))
