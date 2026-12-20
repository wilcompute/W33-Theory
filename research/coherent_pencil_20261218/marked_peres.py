"""Exact extensions of a marked ternary tetracode and a spectral-flow vector."""
from collections import Counter
from itertools import product, combinations
import json
import numpy as np


def words(k):
    return np.array(list(product(range(3), repeat=k)), dtype=int)


def reduce_rows(rows):
    a = np.array(rows) % 3
    i = 0
    for j in range(a.shape[1]):
        nz = np.flatnonzero(a[i:, j])
        if len(nz):
            a[[i, i+nz[0]]] = a[[i+nz[0], i]]
            a[i] = a[i]*a[i,j] % 3
            v = a[:,j].copy()
            v[i] = 0
            a = (a-v[:,None]*a[i]) % 3
            i += 1
    return a[:i]


def extensions(seed):
    layer = [reduce_rows(seed)]
    while len(layer[0]) < 6:
        nxt = {}
        for a in layer:
            free = np.delete(np.eye(12,dtype=int), (a!=0).argmax(axis=1), axis=0)
            v = words(len(free)) @ free
            v = v[((v@a.T%3)==0).all(1) & ((v*v).sum(1)%3==0)]
            for x in v:
                if x[(x!=0).argmax()] == 1:
                    b = reduce_rows(np.vstack([a,x]))
                    nxt[b.tobytes()] = b
        layer = list(nxt.values())
    return layer


def main():
    t = np.array([[1,1,1,0],[0,1,-1,1]])
    seed = np.vstack([np.ones(12,int),np.kron(t,[1,-1,0])])
    codes = extensions(seed)
    dist = np.array([[len(reduce_rows(np.vstack([a,b])))-6 for a in codes] for b in codes])
    ok=np.array([not ((words(6)@a%3!=0).sum(1)==3).any() for a in codes])
    d=dist[ok][:,ok]; B=(d[d[0]%2==0][:,d[0]%2==1]==1)*1
    R=np.array([x for x in product([0,1,-1],repeat=4) if sum(i!=0 for i in x)==2 and next(i for i in x if i)==1]); S=np.vstack([np.eye(4,dtype=int),[[1,*x] for x in product([1,-1],repeat=3)]])
    p=match(B,(R@S.T==0)*1)
    u=R[p]
    v=S[[list(zip(*(u@S.T==0))).index(col) for col in zip(*B)]]
    assert np.array_equal(u@v.T==0,B)
    proj=np.array([x for x in words(4) if x.any() and x[(x!=0).argmax()]==1])
    i0=np.flatnonzero(ok)[0]
    left=dist[i0]%2==0
    def expand(side,test,opposite):
        patterns=(proj@test.T%3==0)
        assert len(set(map(tuple,patterns)))==40
        return proj[[list(map(tuple,patterns)).index(tuple(row)) for row in dist[side][:,opposite]==1]]
    U=expand(left,v,ok&~left)
    V=expand(~left,u,ok&left)
    assert np.array_equal(U@V.T%3==0,dist[left][:,~left]==1)
    assert len(set(map(tuple,U)))==len(set(map(tuple,V)))==40
    assert np.array_equal(ok[left],(U*U).sum(1)%3==2)
    assert np.array_equal(ok[~left],(V*V).sum(1)%3==1)
    z=np.r_[np.flatnonzero(left&ok),np.flatnonzero(~left&ok)]
    rays=np.vstack([u,v])
    D=dist[z][:,z]
    incidence=(D==1).astype(int)
    common=incidence@incidence
    orth=(D==1)|(common==2)
    assert np.array_equal(orth,rays@rays.T==0)
    bases=[q for q in combinations(range(24),4) if all(orth[i,j] for i,j in combinations(q,2))]
    assert len(bases)==24
    # Enumerate the binary nullspace by incremental elimination.
    pivots={}
    relations=[0]
    for i,q in enumerate(bases):
        x=sum(1<<j for j in q)
        tag=1<<i
        while x:
            k=x.bit_length()
            if k not in pivots:
                pivots[k]=(x,tag)
                break
            y,r=pivots[k]
            x ^= y
            tag ^= r
        if not x:
            relations += [m^tag for m in relations]
    odd=[m for m in relations if m.bit_count()%2]
    witness=min(odd,key=int.bit_count)
    proof=[q for i,q in enumerate(bases) if witness>>i&1]
    assert len(proof)==9 and all(v%2==0 for v in Counter(j for q in proof for j in q).values())

    # 27 G, 8 P, 8 H. P projects to the lowest positive eigenspace.
    I=np.eye(24,dtype=int)
    same=(D%2==0).astype(int)
    cross=1-same
    frames=(common==2).astype(int)+I
    G=3**(3-D)
    P=4*I-frames+cross-2*incidence
    H=8*I-(same-frames)
    assert np.array_equal(P@P,8*P) and np.trace(P)==72
    assert np.array_equal(G@P,8*P)
    assert np.all(P[~orth & (same==1) & (I==0)]==0)
    assert np.all(P[~orth & (cross==1)]==1)
    assert np.all(np.diag(P)==3)
    for block in (u,v):
        norms=(block*block).sum(1)
        assert np.array_equal(block.T@(block*(4//norms)[:,None]),12*np.eye(4,dtype=int))
    # Success Gram at 8/27 is H/27. Certify PSD by polynomial and trace.
    residual=G-H
    assert not (residual@(residual-12*I)@(residual-32*I)@(residual-120*I)).any()

    # Signed tetracode permutations lifted by swapping the first two slots.
    from itertools import permutations
    group=[]
    for perm in permutations(range(4)):
        for signs in product([1,-1],repeat=4):
            if ((t[:,perm]*signs)@t.T%3).any():
                continue
            group.append([3*i+j for i,s in zip(perm,signs)
                          for j in ([0,1,2] if s==1 else [1,0,2])])
    lookup={a.tobytes():i for i,a in enumerate(codes)}
    orbits={tuple(sorted(set(lookup[reduce_rows(a[:,p]).tobytes()] for p in group))) for a in codes}
    fixed=sorted(o[0] for o in orbits if len(o)==1)
    def lift(m):
        rows=np.stack([np.eye(4,dtype=int)]*2+[m],axis=2).reshape(4,12)
        return lookup[reduce_rows(np.vstack([seed,rows])).tobytes()]
    split=lift(np.eye(4,dtype=int))
    golay=lift(-np.eye(4,dtype=int)-1)
    assert len(group)==48 and fixed==sorted([split,golay]) and ok[golay] and not ok[split]
    assert dist[split,golay]==3
    stats=Counter()
    rotations=Counter()
    for j,a in enumerate(codes):
        w=words(6)@a%3
        assert not (a@a.T%3).any() and not (seed@a.T%3).any()
        counts=(w!=0).sum(1)
        full=w[counts==12]
        index=int(np.prod(np.where(full==2,-1,1),axis=1).sum())
        stats[int(sum(counts==3)),len(full),index]+=1
        if ok[j]:
            for shifts in product(range(3),repeat=4):
                p=[3*i+(k+shifts[i])%3 for i in range(4) for k in range(3)]
                if not (a[:,p]@a.T%3).any():
                    rotations[sum(bool(x) for x in shifts)]+=1
    assert stats=={(8,16,0):56,(0,24,24):24} and rotations[4]==0
    print(json.dumps(dict(
        weight3_full_signed_count={str(k):v for k,v in sorted(stats.items())},
        golay_orbits=sorted(len(o) for o in orbits if ok[o[0]]),
        rotation_pairs_by_support=dict(rotations),fixed=[split,golay],
        parity_counts=dict(Counter(m.bit_count() for m in odd)),
        bases=bases,proof=proof,success="8/27",ray_code_ids=z.tolist(),rays=rays.tolist(),
        points=np.flatnonzero(left).tolist(),point_vectors=U.tolist(),
        planes=np.flatnonzero(~left).tolist(),plane_normals=V.tolist(),
        generators=[[''.join(map(str,row)) for row in a] for a in codes]
    ),indent=1))


def match(b,c):
    """Find a row permutation preserving the multiset of column prefixes."""
    def rec(p):
        if len(p)==len(b):
            return p
        target=sorted(zip(*b[:len(p)+1]))
        for i in range(len(b)):
            if i not in p and sorted(zip(*c[p+[i]]))==target:
                r=rec(p+[i])
                if r is not None:
                    return r
    return rec([])


if __name__ == "__main__":
    main()

