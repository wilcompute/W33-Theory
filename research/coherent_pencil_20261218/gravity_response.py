"""Static count metric and a controlled feedback ablation on the legal sector."""
from itertools import permutations,combinations,product
from collections import Counter
from history_unitary import histories
from intrinsic_schedule import step
import numpy as np,json
from scipy.sparse import csr_matrix,kron,block_diag,eye

def main():
    X,F,A=histories()
    from scipy.sparse.csgraph import connected_components
    nc,labels=connected_components(A,connection="strong")
    charges=np.array(X)@((-1)**np.arange(12))%3
    assert np.all(charges[A.nonzero()[0]]==charges[A.nonzero()[1]])
    components=Counter(str((int(charges[labels==i][0]),int(sum(labels==i)))) for i in range(nc))
    n=len(X)
    sites=np.array([step(x)[0][0] for x in X])
    counts=np.zeros((n,12),int)
    P=np.arange(n)
    for _ in range(72):
        counts[np.arange(n),sites[P]]+=1
        P=F[P]
    assert np.array_equal(P,np.arange(n))
    C=np.unique(counts,axis=0)
    assert C.shape==(5,12) and np.linalg.matrix_rank(C-C[0])==1
    assert np.all(C==6+(C[:,0:1]-6)*(-1)**np.arange(12))
    V=np.array([v for v in product((-1,1),repeat=3) if np.prod(v)==1])
    W=np.array([V[i]-V[j] for i,j in combinations(range(4),2)])//2
    L=np.array([[a*a,b*b,c*c,2*a*b,2*a*c,2*b*c] for a,b,c in W])
    inv=np.rint(4*np.linalg.inv(L)).astype(int)
    assert np.array_equal(inv@L,4*np.eye(6))
    outcomes=Counter()
    for p in permutations(range(6)):
        good=0
        for row in (C[:,:6]+C[:,6:])[:,p]:
            a,b,c,d,e,f=map(int,inv@row)
            minor=a*b-d*d
            det=a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d
            good+=int(a>0 and minor>0 and det>0)
        outcomes[good]+=1
    # Neutral initial geometry and an internal 3-state source. Compare matter-dependent
    # path interference with pure controlled evolution. No force law assumed.
    def shift(indices):
        return csr_matrix((np.ones(n),(indices,np.arange(n))),shape=(n,n))
    q=-.5+1j*np.sqrt(3)/6
    C0=np.eye(3)+q*np.ones((3,3))
    f=shift(F)
    plain=kron(C0,f)
    feedback=block_diag([f,f,f.T])@kron(C0,eye(n))
    def response(U):
        psi=np.zeros((3*n,3),complex)
        psi[::n]=np.eye(3)
        result=[]
        for i in range(1,73):
            psi=U@psi
            prob=(abs(psi.reshape(3,n,3))**2).sum(0)
            assert np.allclose(prob.sum(0),1)
            if i in (1,2,3,6,12,36,72):
                result.append([i,float(np.abs(prob[:,0]-prob[:,2]).sum()/2)])
        return result
    no,yes=map(response,(plain,feedback))
    assert max(x[1] for x in no)<1e-12 and max(x[1] for x in yes)>0.01
    print(json.dumps(dict(components=components,count_profiles=C.tolist(),affine_rank=1,
        positive_profiles_out_of_five=dict(outcomes),blind_distance=no,feedback_distance=yes)))
if __name__=='__main__':main()
