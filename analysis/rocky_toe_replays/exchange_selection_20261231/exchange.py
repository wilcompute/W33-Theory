"""Lie closure on centered unordered pair amplitudes, exact rational arithmetic."""
from itertools import combinations
from collections import Counter
import sympy as s,json

def generators(n):
    edges=list(combinations(range(n),2))
    m=len(edges)
    U=s.eye(m)[:,:-1]-s.eye(m)[:,-1]*s.ones(1,m-1)
    P=s.eye(m)-s.ones(m)/m
    def center(A):
        Q=(P*A*U)[:-1,:]
        return Q-s.eye(m-1)*Q.trace()/(m-1)
    def swap(a,b):
        f=lambda i:b if i==a else a if i==b else i
        return center(s.eye(m)[[edges.index(tuple(sorted(map(f,e)))) for e in edges],:])
    return edges,[swap(*e) for e in edges],center

def closure(B):
    # Real dimension of compact algebra equals complex dimension of complexification.
    E={};queue=list(B)
    while queue:
        X=queue.pop()
        for j,T in E.items():
            if X[j]:X=X-X[j]*T
        i=next((k for k,t in enumerate(X) if t),None)
        if i is not None:
            E[i]=X/X[i]
            queue.extend([X*A-A*X for A in B])
    return list(E.values())

def calc():
    es,T,c=generators(4)
    Y=-s.Rational(5,2)*sum(T,s.zeros(5))
    assert Y.eigenvals()=={-2:3,3:2}
    L=closure(T)
    assert len(L)==12 and all(not (X*Y-Y*X).norm() for X in L)
    ranks={}
    for k in range(7):
        d=Counter(len(closure(b)) for b in combinations(T,k))
        ranks[str(k)]={str(x):v for x,v in sorted(d.items())}
    assert ranks['3']['12']==16
    broken=len(closure(T+[c(s.diag(1,0,0,0,0,0))]))
    assert broken==24
    odd=closure([a*b-b*a for a,b in combinations(T,2)])
    out={}
    for k in [0,2,4]:
        out[str(k)]=dict(sorted(Counter(str(sum(t)) for t in combinations([-2]*3+[3]*2,k)).items()))
    return dict(dim=len(L),charge={str(k):v for k,v in Y.eigenvals().items()},
                channels=ranks,with_edge_probe=broken,commutator_only=len(odd),even=out)
if __name__=='__main__':print(json.dumps(calc(),indent=2))
