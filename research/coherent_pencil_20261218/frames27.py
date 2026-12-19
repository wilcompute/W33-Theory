"""Recover the 45-point correspondence without choosing a group conjugator."""
from triangles import *
from collections import Counter
import json

def analyze():
    V=list(np.where(Q==1)[0])
    tri=[(i,j,k) for i,j,k in combinations(V,3) if not B[i,j] and not B[i,k] and not B[j,k]]
    def complete(t):
        rem=[i for i in V if all(not B[i,j] for j in t)]
        assert len(rem)==2 and not B[tuple(rem)]
        return tuple(sorted(list(t)+rem))
    F=sorted(set(map(complete,tri)))
    C=np.array([[int(v in f) for v in V] for f in F])
    A=C@C.T-5*np.eye(len(F),dtype=int)
    assert len(F)==27 and np.array_equal(A@A,5*np.eye(27,dtype=int)-4*A+5*np.ones((27,27),int))
    def poles(t):
        u=P[list(t)]
        z=set(idx(np.array(w)@u) for w in product(range(3),repeat=3) if any(w))
        q=[v for v in z if Q[v]==1]
        assert len(q)==3
        return tuple(sorted(q,key=lambda v:sum(B[v,j]!=0 for j in t)))
    paths=list(map(poles,X))
    assert set(Counter(paths).values())=={2}
    assert all(tuple(sorted(t)) in tri for t in paths)
    assert all([sum(B[v,j]!=0 for j in x) for v in t]==[1,2,3] for x,t in zip(X,paths))
    W=[next((i for i in V if all(not B[i,j] for k in y for j in lines[k])),-1) for y in Y]
    assert Counter(W)[-1]==2880 and all(W.count(i)==8 for i in V)
    assert all(sum(v in f for f in F)==3 for v in V)
    pairs=Counter(tuple(sorted(t)) for t in paths)
    assert set(pairs.values())=={12}
    return dict(frames=F,points=V,path_count=len(paths),distinct_ordered=len(set(paths)),
        path_multiplicity=2,triads=len(tri),hyperbolic_count=len(Y)-W.count(-1),
        degree=A.sum(1)[0],spectrum=np.linalg.eigvalsh(A).round(6).tolist(),
        first_path=X[0],first_poles=paths[0],first_frame=complete(paths[0]))
if __name__=='__main__':print(json.dumps(analyze(),default=int,indent=2))
