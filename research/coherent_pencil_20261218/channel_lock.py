"""Compare the two possible G162 extensions of the common H27 on the nine."""
from level_twelve import *
def run():
    I=np.eye(3);J=I[:,[0,2,1]];w=np.exp(2j*np.pi/3);D=np.diag([1,w,w])
    S=np.diag([1,-1,-1]);G=closure([S,X(3),J])
    assert len(G)==24
    def product(a,b):return np.kron(a,b)
    def invariant(gens,n):
        # monomial constraints on symmetric tensor entries by weighted graph propagation
        V=list(itertools.combinations_with_replacement(range(n),3))
        adj={v:[] for v in V}
        for g in gens:
            p=abs(g).argmax(0)
            for v in V:
                a=tuple(sorted(p[list(v)]))
                c=np.prod([g[p[i],i] for i in v])
                adj[v].append((a,c))
        seen={};dim=0
        for v in V:
            if v in seen:continue
            q=[v];seen[v]=1;ok=True
            for a in q:
                for b,c in adj[a]:
                    if b not in seen:seen[b]=seen[a]*c;q.append(b)
                    if abs(seen[b]-seen[a]*c)>1e-8:ok=False
            dim+=int(ok)
        return dim
    base=[product(a,I) for a in [S,X(3),J]]+[product(I,b) for b in [X(3),Z(3)]]
    pure=base+[product(I,D),product(I,J)]
    pair=base+[product(np.diag([1,w,w]),D),product(np.diag([1,1,-1]),J)]
    counts=[invariant(g,9) for g in [base,pure,pair]]
    assert counts==[2,1,0]
    # All three character sectors are available for couplings to two external V fields.
    # A graph singlet requires an extra triplet alignment, with residual stabilizers below.
    stabilizers=[sum(np.allclose(g@v,v) for g in G) for v in [I[0],np.ones(3),np.array([1,2,3])]]
    return dict(symmetric_cubics=counts,stabilizers=stabilizers)
if __name__=='__main__':print(json.dumps(run(),indent=2))