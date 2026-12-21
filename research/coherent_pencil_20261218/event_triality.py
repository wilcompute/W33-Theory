"""Compare intrinsic event count with the tetrahedral quotient and half-period action."""
import numpy as np,json
from itertools import product,permutations
from collections import Counter
from intrinsic_schedule import cycles,step
from exchange_control import moves

def main():
    lines=[(1,0),(0,1),(1,1),(1,2)]
    def project(v):
        return next(i for i,w in enumerate(lines) if any(np.array_equal(v,s*np.array(w)%3) for s in (1,2)))
    P=[tuple(project(g[:2,:2]@v%3) for v in lines) for g in moves(2)]
    V=[p for p in permutations(range(4)) if all(i!=p[i] and p[p[i]]==i for i in range(4))]
    def conjugate(p,v):return tuple(p[v[p.index(i)]] for i in range(4))
    C=[tuple(V.index(conjugate(p,v)) for v in V) for p in P]
    assert len(set(C))==1 and C[0][0]!=0
    V=[V[0],V[C[0][0]],V[C[0][C[0][0]]]]
    I=np.eye(4,dtype=int)
    T=[I[:,v] for v in V]
    K=sum(T)
    assert np.array_equal(K,np.ones_like(K)-I)
    H=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
    assert np.array_equal(H@K@H.T,4*np.diag([3,-1,-1,-1]))
    counts=Counter()
    for orbit in cycles():
        for row in orbit:
            x=tuple(map(int,row))
            e,y,_=step(x)
            q=sum(x)*e[2]%3
            assert (step(y)[0][2]*sum(y)-q)%3==1
            for h,b in product((1,2),range(3)):
                assert (h*e[2]*sum((h*a+b)%3 for a in x))%3==q
            for p in P:assert conjugate(p,V[q])==V[(q+1)%3]
            counts[q]+=1
    assert sorted(counts.values())==[720]*3
    print(json.dumps(dict(phase=counts,projective=P,half_periods=V,
        twirl=K.tolist(),characters=(H@K@H.T//4).tolist())))
if __name__=='__main__':main()
