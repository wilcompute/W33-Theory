"""Tomotope degree-12 symmetry action and the three tetrahedral matchings."""
from itertools import product,permutations,combinations
from collections import Counter

def perm(pairs):
    a=list(range(12))
    for i,j in pairs:a[i-1],a[j-1]=j-1,i-1
    return tuple(a)
def test():
    gens=[perm(p) for p in [[(5,10),(6,9),(7,12),(8,11)],[(1,6),(2,5),(3,8),(4,7)],
                             [(5,9),(6,10),(7,11),(8,12)],[(5,8),(6,7),(9,12),(10,11)]]]
    G={tuple(range(12))}
    while True:
        more=G|{tuple(g[i] for i in h) for h in G for g in gens}
        if len(more)==len(G):break
        G=more
    assert len(G)==96
    # 12 points = three four-element blocks, offsets are two-bit vectors.
    for g in G:
        assert all(g[4*i+j]==(g[4*i]^j) for i in range(3) for j in range(4))
        assert g[0]^g[4]^g[8]==12
    matches=Counter(tuple(g[4*i]//4 for i in range(3)) for g in G)
    assert len(matches)==6 and set(matches.values())=={16}
    # For each bit of translation, even triples carry the tetrahedral S4 action.
    T=[a for a in product(range(2),repeat=3) if sum(a)%2==0]
    def image(g,mask):
        def apply(v):
            u=[0]*3
            for i in range(3):
                u[g[4*i]//4]=v[i]^((mask&(g[4*i]%4)).bit_count()%2)
            return T.index(tuple(u))
        return tuple(map(apply,T))
    kernels=[]
    for mask in [1,2,3]:
        acts={g:image(g,mask) for g in G}
        assert len(set(acts.values()))==24
        kernels.append({g for g in G if acts[g]==tuple(range(4))})
        for g,h in product(G,gens):
            assert acts[tuple(g[i] for i in h)]==tuple(acts[g][j] for j in acts[h])
        # Fano: edges as even weight 4-bit words, seventh point 1111.
        for g,r in acts.items():
            for a,b in combinations(range(4),2):
                j=next(i for i in range(3) if T[a][i]==T[b][i])
                assert T[r[a]][g[4*j]//4]==T[r[b]][g[4*j]//4]
    assert all(len(a&b)==1 for a,b in combinations(kernels,2))
    return dict(order=len(G),matching_image=len(matches),tetra_kernel_sizes=list(map(len,kernels)))
if __name__=='__main__':print(test())
