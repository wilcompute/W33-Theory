"""A cubic tensor module on six unoriented edges and a conditional wave test."""
from itertools import combinations,permutations,product
import numpy as np,json
from exchange_control import moves

def main():
    V=np.array(list(product((-1,1),repeat=3)))
    V=V[V.prod(1)==1]
    edges=list(combinations(range(4),2))
    W=np.array([V[i]-V[j] for i,j in edges])//2
    tensors=np.array([3*np.outer(w,w)-2*np.eye(3,dtype=int) for w in W])
    assert not tensors.sum(0).any()
    assert np.linalg.matrix_rank(tensors.reshape(6,9))==5
    lines=[(1,0),(0,1),(1,1),(1,2)]
    def project(v):
        return next(i for i,w in enumerate(lines) if any(np.array_equal(v,s*np.array(w)%3) for s in (1,2)))
    generators=[tuple(project(g[:2,:2]@v%3) for v in lines) for g in moves(2)]
    group=[tuple(range(4))]
    for p in group:
        for g in generators:
            h=tuple(g[i] for i in p)
            if h not in group:group.append(h)
    assert len(group)==12
    for p in permutations(range(4)):
        O=V[list(p)].T@V//4
        assert np.array_equal(O@O.T,np.eye(3))
        for j,(a,b) in enumerate(edges):
            k=edges.index(tuple(sorted((p[a],p[b]))))
            assert np.array_equal(O@tensors[j]@O.T,tensors[k])
    # Complex symbol of forward differences on a separate cubic spatial lattice.
    # Sum constraint removes the redundant uniform edge coordinate.
    def modes(k):
        d=np.exp(1j*np.array(k))-1
        A=np.vstack([np.ones(6),(tensors@d).T])
        return 6-int(np.linalg.matrix_rank(A))
    dims=[modes(np.array(x)*2*np.pi/8) for x in product(range(8),repeat=3)]
    assert dims.count(2)==511 and dims.count(5)==1
    # Scalar nearest-neighbor leapfrog step, Courant number 1/2.
    ratios=[]
    for t in [.5,.25,.125]:
        vals=[]
        for e in np.eye(3).cumsum(0):
            k=t*e/np.linalg.norm(e)
            w=2*np.arcsin(.5*np.linalg.norm(np.sin(k/2)))
            vals.append(float(w/t))
        ratios.append(vals)
    print(json.dumps(dict(edges=W.tolist(),payload_order=len(group),permutations=24,
        zero_modes=5,two_mode_momenta=511,phase_speed=ratios)))
if __name__=='__main__':main()
