"""Native subsystem gauge expansion on PG(3,q), q=3,5,7."""
from itertools import combinations,product

def basis(rows):
    out={}
    for v in rows:
        while v:
            j=v.bit_length()-1
            if j not in out:
                out[j]=v
                break
            v^=out[j]
    return list(out.values())

def pg(q):
    def normalize(x):
        u=pow(next(v for v in x if v),-1,q)
        return tuple(v*u%q for v in x)
    pts=sorted({normalize(x) for x in product(range(q),repeat=4) if any(x)})
    idx={p:i for i,p in enumerate(pts)}
    B=[]; G=[]; sing=[]
    for j,k in combinations(range(4),2):
        free=[(a,i) for a,p in enumerate((j,k)) for i in range(p+1,4) if i not in (j,k)]
        for f in product(range(q),repeat=len(free)):
            r=[[0]*4 for _ in range(2)]
            r[0][j]=r[1][k]=1
            for (a,i),v in zip(free,f):
                r[a][i]=v
            a,b=r
            L=[tuple(b)]+[tuple((x+t*y)%q for x,y in zip(a,b)) for t in range(q)]
            B.append(sum(1<<idx[p] for p in L))
            G.append(sum(1<<i for i,p in enumerate(pts)
                         if not any(sum(x*y for x,y in zip(p,u))%q for u in r)))
            sing.append(L)
    assert len(B)==len(set(B))==(q*q+1)*(q*q+q+1)
    nb=len(pts)
    edges=len(B)
    rows=lambda cs:[sum(1<<j for j,c in enumerate(cs) if c>>i&1) for i in range(nb)]
    X,Z=rows(B),rows(G)
    radical=basis(x^X[0] for x in X)
    assert len(basis(X))==len(basis(Z))==nb-1
    assert len(basis(X+Z))==nb and len(radical)==nb-2
    assert len(basis(radical+[x^Z[0] for x in Z]))==nb-2
    assert ((X[0].bit_count()%2),(Z[0].bit_count()%2),((X[0]&Z[0]).bit_count()%2))==(1,1,0)
    # Leading-one column pivots of R give a correctable set of physical lines.
    S=sorted(v.bit_length()-1 for v in radical)
    controls=[1<<i for i in S]
    def gauge(gens):
        A=basis(gens)
        gram=[sum(((x&y).bit_count()%2)<<j for j,y in enumerate(A)) for x in A]
        g=len(basis(gram))
        return 2*(len(A)-g),g,edges-2*len(A)+g
    assert gauge(X+Z)==(2*(nb-2),2,edges-2*nb+2)
    for m in (1,len(S)//2,len(S)):
        assert gauge(X+Z+controls[:m])==(2*(nb-2-m),2+2*m,edges-2*nb+2)
    ctr,Smax=set(S),len(S)
    # Maximum controls use no remaining stabilizer center; an extra physical line can no longer preserve k.
    base=X+Z+controls
    d=len(basis(base))
    j=next(i for i in range(edges) if i not in ctr and len(basis(base+[1<<i]))>d)
    s,g,k=gauge(X+Z+controls+[1<<j])
    assert k < edges-2*nb+2
    print(q,nb,edges,'controls',Smax,'[s,g,k] start and max',gauge(X+Z),gauge(X+Z+controls))
    if q==3:
        print('line indices under stated RREF enumeration:',S)
        for i in S[:3]: print(i,sing[i])

for q in (3,5,7):
    pg(q)
