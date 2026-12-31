"""Exact two-site test on the joint SU(3) x SU(2) invariant multiplicities."""
from itertools import permutations,combinations,product
from math import sqrt
import numpy as np,json
A=np.array([[-4,-1,2,2,2,-1],[2,-1,-4,2,2,-1],[-1,2,-1,-1,-1,2],
            [2,-1,2,-4,2,-1],[2,-1,2,2,-4,-1],[-1,2,-1,-1,-1,2]])
B=np.array([[0,1,0,0,0,-1],[0,1,0,0,0,-1],[-1,0,-1,-1,-1,4],
            [0,1,0,0,0,-1],[0,1,0,0,0,-1],[1,-4,1,1,1,0]])
def match(v):
    if not v:yield ();return
    for y in v[1:]:
        for m in match([i for i in v if i not in (v[0],y)]):yield ((v[0],y),)+m
def outer():
    ms=list(match(list(range(6))))
    pentads=[frozenset(a) for a in combinations(ms,5) if len(set().union(*a))==15]
    assert len(pentads)==6
    P={}
    for x,y in combinations(range(6),2):
        t=lambda k:y if k==x else x if k==y else k
        def act(m):return tuple(sorted(tuple(sorted((t(i),t(j)))) for i,j in m))
        perm=[pentads.index(frozenset(map(act,p))) for p in pentads]
        assert all(i!=j for i,j in enumerate(perm))
        P[x,y]=np.eye(6,dtype=int)[perm]
    assert len(set(tuple(p.argmax(1)) for p in P.values()))==15
    return P

def comp(C,W):
    x=C@A@W.T;y=C@B@W.T
    return np.array([[(x*A).sum(),(y*A).sum()],[(x*B).sum(),(y*B).sum()]])
def scalar(H):return H[0,0]==3*H[1,1] and H[0,1]==H[1,0]==0
def run():
    for z in [A,B]:assert not z.sum(1).any() and not z.sum(0).any()
    I=np.eye(6,dtype=int)
    assert np.array_equal(comp(I,I),np.diag([144,48]))
    P=outer()
    vals=[]
    for ij,M in P.items():
        row=[comp(C,W) for C,W in [(M,I),(I,-M),(M,-M)]]
        assert all(map(scalar,row))
        vals.append([list(ij),[int(h[0,0]) for h in row]])
    three=[]
    for e,f in permutations(P,2):
        if len(set(e+f))!=3:continue
        for kind,C,W in [('mixed',P[e],-P[f]),('color',P[e]@P[f],I),('weak',I,P[e]@P[f])]:
            H=comp(C,W)
            if not scalar(H):three.append([kind,e,f,H.tolist()])
    assert three
    return dict(pairs_numerators_over_144=vals,three_site_witnesses=len(three),
                first_by_type=[next((v for v in three if v[0]==k),None) for k in ('mixed','color','weak')])
if __name__=='__main__':print(json.dumps(run(),indent=2))
