"""Build the regular representation from six labeled histories."""
from pencil import *
from sectors import conf
from collections import Counter
def orbits(counts):
    pool=set(it.permutations(sum(([k]*v for k,v in enumerate(counts)),[])))
    out=[]
    while pool:
        seed=min(pool)
        orbit={tuple(abs(R)@seed) for R,_ in group}
        pool-=orbit
        out.append(sorted(orbit))
    return out
def chir(w):
    i,j,k=[l for l,v in enumerate(w) if v!=2]
    return int(conf[i,j]*conf[j,k]*conf[k,i])
def pair(w):return tuple(i for i,v in enumerate(w) if v==1)
alltypes={' '.join(map(str,c)):sorted(map(len,orbits(c))) for c in [(1,1,4),(1,2,3),(2,2,2)]}
H=orbits((1,2,3))
assert {chir(w) for w in H[0]}=={-chir(H[1][0])}
def matrices(orient):
    results=[]
    for R,P in group:
        M=np.zeros((60,60),int)
        for n,orbit in enumerate(H):
            for i,w in enumerate(orbit):
                v=tuple(abs(R)@w)
                j=orbit.index(v)
                perm=abs(R).argmax(0)
                u,z=pair(w)
                reverse=perm[u]>perm[z]
                M[30*n+j,30*n+i]=-1 if orient[n] and reverse else 1
        results.append(M)
    return results
out={}
for choice in [(0,0),(1,1),(1,0),(0,1)]:
    rep=matrices(choice)
    character=np.array([np.trace(M) for M in rep])
    mult=np.rint(character@np.array([[np.trace(Q) for Q in reps[key(P)]] for R,P in group])/60).astype(int)
    out[str(choice)]=mult.tolist()
    if sum(choice)==1:
        assert list(mult)==dims
        # Explicit orthogonal intertwiner: align the two C2 stabilizers
        stab=lambda k:tuple(i for i,M in enumerate(rep) if abs(M[k,k])==1)
        j=next(k for k in range(30,60) if stab(k)==stab(0))
        v=np.eye(60,dtype=int)[0]+np.eye(60,dtype=int)[j]
        U=np.column_stack([M@v for M in rep])
        assert np.array_equal(U.T@U,2*np.eye(60))
        perms=[key(P) for R,P in group]
        for a,b in it.permutations(range(4),2):
            T=t[a]@t[b]
            J=[perms.index(key(T@P)) for R,P in group]
            assert np.array_equal(rep[perms.index(key(T))]@U,U[:,J])
print(alltypes,out)
(p/'records.json').write_text(json.dumps(dict(orbits=alltypes,multiplicity=out),indent=1)+'\n')
