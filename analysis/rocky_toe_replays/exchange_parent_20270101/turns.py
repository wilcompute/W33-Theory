"""Order-three toral exchange on the simply connected E6 weight lattice."""
from itertools import product,combinations
import numpy as np
from collections import Counter

def orbit(seed,reflections):
    seen={tuple(seed)}
    pending=[seed]
    while pending:
        u=pending.pop()
        for w in reflections(u):
            if tuple(w) not in seen:
                seen.add(tuple(w))
                pending.append(w)
    return np.array(sorted(seen))

def data():
    A=2*np.eye(6,dtype=int)
    for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
        A[i,j]=A[j,i]=-1
    E=np.eye(6,dtype=int)
    # weights in Dynkin coordinates
    def reflections(u):
        return u-u[:,None]*A
    R=orbit(A[0],reflections)
    W=orbit(E[0],reflections)
    assert (len(R),len(W))==(72,27)
    H=np.array(list(product(range(3),repeat=6)))
    fix=6+(H@R.T%3==0).sum(axis=1)
    split=H@W.T%3
    return R,W,H,fix,split

def test():
    R,W,H,fix,split=data()
    counts=Counter(map(int,fix))
    assert counts=={24:240,30:270,36:216,78:3}
    roots={}
    for h,z in zip(H[fix==24],split[fix==24]):
        assert sorted(Counter(z).values())==[9]*3
        key=tuple(np.flatnonzero(R@h%3==0))
        roots.setdefault(key,[]).append(h)
    assert len(roots)==40 and set(map(len,roots.values()))=={6}
    A=2*np.eye(6,dtype=int)
    for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:
        A[i,j]=A[j,i]=-1
    for key in roots:
        B=R[list(key)]
        g=np.rint(B@np.linalg.inv(A)@B.T).astype(int)
        assert all(np.count_nonzero(row)==6 for row in g)
        assert len(set(tuple(row!=0) for row in g))==3
    return dict(turns=counts,centralizers=len(roots))

if __name__=='__main__':
    test()
