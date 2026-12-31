"""Construct disjoint connected branch sets in the actual persistent star graph."""
from reconnect import *
from itertools import product

def test(n=3):
    # Project only the link and retained edges, exactly the update of reconnect.py.
    m,c,x=initialize()
    F=link(m,x)
    face=min(F)
    scale=1
    while scale<2*n:scale*=3
    coords=dict(zip(face,[(0,0),(scale,0),(0,scale)]))
    degree=0
    index=m.vertices
    adj=defaultdict(set)
    def add(a,b):
        adj[a].add(b);adj[b].add(a)
    def advance(F):
        nonlocal index
        C={}
        bucket=defaultdict(list)
        for f in sorted(F):
            C[f]=index;index+=1
            add(x,C[f])
            for i in f:add(i,C[f])
            for e in sub(f,2):bucket[e].append(C[f])
        Z=set()
        for (i,j),(a,b) in bucket.items():
            add(a,b)
            for u in (i,j):Z.add(tuple(sorted((u,a,b))))
        return Z,C,bucket
    bags=defaultdict(set)
    for h in range(n):
        while True:
            middle,C,neigh=advance(F)
            if scale==1:
                for f,o in C.items():
                    if all(i in coords for i in f):
                        a,b=map(min,zip(*(coords[i] for i in f)))
                        a,b=a//(3**h),b//(3**h)
                        if a<n and b<n:bags[a,b,h].add(o)
            if h==n-1 and scale==1:break
            new,D,_=advance(middle)
            if scale>1:
                for f,o in C.items():
                    if all(i in coords for i in f):
                        coords[o]=tuple(sum(g)//3 for g in zip(*(coords[i] for i in f)))
                for (i,j),uv in neigh.items():
                    if i in coords and j in coords:
                        for u,v in [(i,j),(j,i)]:
                            coords[D[tuple(sorted((u,*uv)))]]=tuple((2*a+b)//3 for a,b in zip(coords[u],coords[v]))
                scale//=3
                F=new
                continue
            # Use updated integer coordinates for every descendant triangle.
            updated={i:(3*a,3*b) for i,(a,b) in coords.items()}
            for f,o in C.items():
                if all(i in coords for i in f):
                    updated[o]=tuple(sum(g) for g in zip(*(coords[i] for i in f)))
            for (i,j),uv in neigh.items():
                if i in coords and j in coords:
                    for u,v in [(i,j),(j,i)]:
                        updated[D[tuple(sorted((u,*uv)))]]=tuple(2*a+b for a,b in zip(coords[u],coords[v]))
            coords=updated
            F=new
            break
    return check(bags,adj,x,n)
def check(bags,adj,x,n):
    assert len(bags)==n**3
    used=set()
    count=0
    for key,G in bags.items():
        assert not used&G and len(G)==2*9**key[2]
        used.update(G)
        queue=[min(G)];seen=set(queue)
        for v in queue:
            assert x in adj[v]
            for u in (adj[v]&G)-seen:
                queue.append(u);seen.add(u)
        assert seen==G
        for j in range(3):
            z=list(key);z[j]+=1
            if z[j]<n:
                assert any(adj[v]&bags[tuple(z)] for v in G)
                count+=1
    assert count==3*n*n*(n-1)
    return dict(side=n,connected_bags=len(bags),required_contacts=count,used_vertices=len(used),via_hub_at_most=2)
if __name__=='__main__':print(test())
