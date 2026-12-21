"""Direct tests on the legal clock graph. No continuum fields are used for the counts."""
from collections import Counter
from history_unitary import histories
from intrinsic_schedule import step
import numpy as np,json
from itertools import permutations,product,combinations

def main():
    X,F,A=histories()
    visited=set()
    counts=Counter()
    words=Counter()
    ranks=Counter()
    for i in range(len(X)):
        if i in visited:continue
        sites=[]
        while i not in visited:
            visited.add(i)
            sites.append(step(X[i])[0][0])
            i=int(F[i])
        assert len(sites)==72
        words[min(tuple(sites[j:]+sites[:j]) for j in range(72))]+=1
        # Site-weighted history edges. Since each current is nonzero only on its
        # own pair of endpoints, rank of commutator map = count of nonzero site pairs.
        adj={tuple(sorted([a,b])) for a,b in zip(sites,sites[1:]+sites[:1]) if a!=b}
        ranks[len(adj)]+=1
        n=np.bincount(np.array(sites)%6,minlength=6)
        counts[str(sorted(map(int,n)))]+=1
    # The full symmetry of a uniform 12-cycle has order 24 but no embedded A4.
    # The second derivation below tests the ordinary finite pointwise product.
    e=np.eye(12,dtype=int)
    D=np.roll(e,-1,0)-np.roll(e,1,0)
    def bracket(x,y):return x*(D@y)-y*(D@x)
    def jac(x,y,z):return bracket(x,bracket(y,z))+bracket(y,bracket(z,x))+bracket(z,bracket(x,y))
    J=jac(e[0],e[1],e[2])
    assert J.any()
    orders=[]
    for n in (24,48,96,192,384):
        t=np.arange(n)*2*np.pi/n
        u,v=np.sin(2*t),np.cos(3*t)
        def grad(x):return (np.roll(x,-1)-np.roll(x,1))/(4*np.pi/n)
        orders.append(float(np.max(abs(grad(u*v)-grad(u)*v-u*grad(v)))))
    # Check local lapse-generator commutators explicitly in a sample history.
    L=np.eye(72)-np.roll(np.eye(72),1,axis=1)
    W=np.array(next(iter(words)))
    M=np.array([L[W==i].T@L[W==i] for i in range(12)])
    C=np.stack([(a@b-b@a).ravel() for a,b in combinations(M,2)])
    rank=int(np.linalg.matrix_rank(C))
    assert rank in ranks
    dim=int(np.linalg.matrix_rank(np.vstack([M.reshape(12,-1),C])))
    assert dim==12+rank
    # Real commutators of symmetric Laplacians are skew and independent of the original space.
    print(json.dumps(dict(orbits=len(visited)//72,distinct_site_necklaces=len(words),
        multiplicities=sorted(words.values()),half_turn_counts=counts,
        bracket_rank=ranks,example_joint_span=dim,normalized_jacobi_witness=J.tolist(),
        leibniz_max_errors=orders)))
if __name__=='__main__':main()
