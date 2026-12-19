"""Common orthogonal model over F3, normalized by first nonzero entry."""
from itertools import product,combinations
from collections import Counter
import numpy as np,json

P=np.array([p for p in product(range(3),repeat=5) if any(p) and next(x for x in p if x)==1])
B=P@P.T%3
Q=B.diagonal()
roots=np.where(Q==2)[0]
null=np.where(Q==0)[0]
I={tuple(p):i for i,p in enumerate(P)}
def idx(v):
    v=v%3
    return I[tuple(v*v[np.nonzero(v)[0][0]]%3)]
lines=sorted({tuple(sorted([i,j,idx(P[i]+P[j]),idx(P[i]-P[j])])) for i,j in combinations(null,2) if not B[i,j]})
X=[t for t in combinations(roots,3) if sum(int(B[i,j]!=0) for i,j in combinations(t,2))==2]
Y=[t for t in combinations(range(40),3) if len(set().union(*(lines[i] for i in t)))==12]
assert len(X)==len(Y)==3240
def perm(a,L):
    f={t:i for i,t in enumerate(L)}
    return np.array([f[tuple(sorted(a[i] for i in t))] for t in L])
def orbit(gs,i=0):
    seen={i}
    queue=[i]
    for x in queue:
        for g in gs:
            y=int(g[x])
            if y not in seen:seen.add(y);queue.append(y)
    return sorted(seen)
def orbits(gs,n):
    todo=set(range(n));res=[]
    while todo:
        r=orbit(gs,min(todo));res.append(r);todo.difference_update(r)
    return res
def generators():
    from sympy.combinatorics import Permutation,PermutationGroup
    G=PermutationGroup([Permutation(list(range(len(P))))])
    gs=[]
    for r in roots:
        a=np.array([idx(p-(p@P[r])*P[r]) for p in P])
        g=Permutation(a.tolist())
        if G.contains(g):continue
        G=PermutationGroup(G.generators+[g])
        gs.append(a)
    assert G.order()==51840
    return gs
if __name__=='__main__':
    G=generators()
    A=[perm(g,X) for g in G]
    D=[perm(perm(g,lines),Y) for g in G]
    assert len(orbit(A))==3240
    out=[]
    for orb in orbits(D,len(Y)):
        J={x:i for i,x in enumerate(orb)}
        E=[np.array([J[g[x]] for x in orb]) for g in D]
        n=len(orb)

        # Schreier generators on the second set for the stabilizer of the first point
        paths={0:np.arange(n)}
        queue=[0];H={}
        for x in queue:
            for a,d in zip(A,E):
                y=int(a[x]);p=d[paths[x]]
                if y not in paths:paths[y]=p;queue.append(y)
                else:
                    h=np.argsort(paths[y])[p];H[h.tobytes()]=h
        sizes=orbits(list(H.values()),n)
        t=Y[orb[0]]
        common=sum(all(set(L)&set(lines[i]) for i in t) for L in lines)
        from scipy.sparse import csr_matrix,bmat
        from scipy.sparse.csgraph import connected_components
        links=[]
        def signature(x,y):
            # Distinguish the middle root of the induced path.
            mid=next(i for i in x if sum(B[i,j]!=0 for j in x)==3)
            ids=[mid]+[i for i in x if i!=mid]
            # For each skew line each root has exactly one perpendicular point.
            a=[]
            for j in y:
                m,s,t=[next(z for z in lines[j] if B[i,z]==0) for i in ids]
                a.append('all' if m==s==t else 'ends' if s==t else 'middle' if m in (s,t) else 'distinct')
            return sorted(a)
        for L in sizes:
            if len(L)>8:continue
            adj=np.array([paths[i][L] for i in range(len(X))])
            C=csr_matrix((np.ones(adj.size),(np.repeat(np.arange(len(X)),8),adj.ravel())),shape=(len(X),n))
            assert np.all(C.sum(axis=0)==len(X)*8//n)
            comp=connected_components(bmat([[None,C],[C.T,None]],format="csr"),directed=False,return_labels=False)
            links.append(dict(seed=Y[orb[L[0]]],signature=signature(X[0],Y[orb[L[0]]]),
                              components=int(comp),distinct_rows=len(set(map(tuple,np.sort(adj,axis=1))))))
        out.append(dict(size=n,common=int(common),hist=dict(Counter(map(len,sizes))),links=links))
    print(json.dumps(dict(first=X[0],points=P.tolist(),lines=lines,orbits=out),default=int,indent=2))
