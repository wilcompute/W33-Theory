"""Independent exact graph-path replay and the charge-conjugation criterion."""
from collections import defaultdict
from itertools import combinations,product
from fractions import Fraction as F
from shared_vertex import toggle

def calc(edges,S,x,nord):
    K=S*(S+1);d=1+max(max(e) for e in edges)
    p=(tuple(x),(9,)*d)
    V={p:F(1)};den=F(2,K)
    # Neutral weights use sqrt(2/K), postponed to the returned path. Record
    # its power exactly. The charged loop asymmetry is just diagonal similarity.
    X={(p,0):F(1)}
    for k in range(nord):
        Y=defaultdict(F)
        for ((x,m),n),c in X.items():
            for i,(u,v) in enumerate(edges):
                for q in (-1,0,1):
                    a=toggle(m[u],q);b=toggle(m[v],-q)
                    if a is None or b is None:continue
                    amp=F(S-x[i],K) if q==1 else F(S+x[i]) if q==-1 else F(x[i])
                    if not amp:continue
                    z=list(x);z[i]+=q
                    w=list(m);w[u]=a;w[v]=b
                    gap=sum(j!=9 for j in w)
                    if gap==0 and k<nord-1:continue
                    if gap and k==nord-1:continue
                    assert all((0 if w[j]==9 else w[j])==sum(z[l]*((j==a)-(j==b)) for l,(a,b) in enumerate(edges))
                               for j in range(d))
                    Y[((tuple(z),tuple(w)),n+(q==0))]+=c*amp/(gap or 1)
        X=Y
    out=defaultdict(F)
    for ((z,m),n),c in X.items():
        if c:out[(z,n%2)]+=c*den**(n//2)
    return dict((k,v) for k,v in out.items() if v)

def cycles(edges,N):
    d=1+max(max(e) for e in edges)
    lookup={tuple(sorted(e)):i for i,e in enumerate(edges)}
    def walk(path):
        for v in range(path[0]+1,d):
            if v in path or tuple(sorted((path[-1],v))) not in lookup:continue
            if len(path)<N:yield from walk(path+[v]);continue
        if len(path)==N and path[1]<path[-1] and tuple(sorted((path[0],path[-1]))) in lookup:
            q=[0]*len(edges)
            for a,b in zip(path,path[1:]+path[:1]):
                i=lookup[tuple(sorted((a,b)))]
                q[i]=1 if edges[i]==(a,b) else -1
            yield q
    for j in range(d):yield from walk([j])

def fourth(edges,S,x):
    u=F(1,S*(S+1));x=tuple(x)
    H=F(len(edges),2)
    for i,j in combinations(range(len(edges)),2):
        a,b=edges[i];c,d=edges[j]
        s=(a==c)+(b==d)-(a==d)-(b==c)
        if s:
            X,Y=x[i],x[j]
            H+=u*(X*X+Y*Y)+u*u*s*X*Y-3*u*u*X*X*Y*Y
    out={}
    for w in cycles(edges,4):
        I=[i for i,a in enumerate(w) if a]
        H-=10*u*u*prodint(x[i] for i in I)
        for s in (-1,1):
            z=tuple(x[i]+s*w[i] for i in range(len(edges)))
            if max(map(abs,z))<=S:
                out[(z,0)]=F(5,2)*prodint((F(S-x[i],S*(S+1)) if s*w[i]==1 else F(S+x[i])) for i in I)
    # A*B term where A=|E| and B=|E|/2.
    out[(x,0)]=F(len(edges)**2,2)-H
    return {k:v for k,v in out.items() if v}
def prodint(z):
    p=1
    for a in z:p*=a
    return p
square=[(0,1),(2,1),(2,3),(3,0)]
twin=square+[(1,4),(4,5),(5,2)]
cube=[(i,i^(1<<b)) for i in range(8) for b in range(3) if i<i^(1<<b)]
tri=[(0,1),(1,2),(2,0)]
if __name__=='__main__':
    for E in (square,twin,cube):
        L=list(cycles(E,4))
        configs=[(0,)*len(E)]+[tuple(w) for w in L]
        configs += [tuple(a+b for a,b in zip(x,y)) for x,y in combinations(L,2)][:4]
        for c in configs:
            d=calc(E,2,c,4)
            assert d==fourth(E,2,c),(E,c,d,fourth(E,2,c))
            assert calc(E,2,c,3)=={}
        print('links',len(E),'squares',len(L),'fourth-order exact configs',len(configs))
    c=(1,1,1);v=calc(tri,2,c,3)
    # Triangle: six equal walks, denominators 2*2. Neutral loop is odd in E.
    assert v[(c,1)]==F(1,2)
    assert v[(tuple(e+1 for e in c),0)]==F(3,2)*F(1,6)**3
    assert v[(tuple(e-1 for e in c),0)]==F(3,2)*3**3
    for E in (square,twin,cube,tri):
        count=sum(all(b[i]*b[j]==-1 for i,j in E) for b in product((-1,1),repeat=1+max(max(e) for e in E)))
        assert count==(0 if E==tri else 2)
        print('links',len(E),'onsite charge-conjugation signings',count)
    print('triangle C3 exact charged and neutral coefficient verified')

    # Fifth state splits the two neutral ports. It restores a fixed-graph
    # factorized charge conjugation on a triangle without losing charged rings.
    from itertools import permutations
    for E in (tri,square,twin):
        for order in permutations(range(len(E))):
            if len(E)>4:break
            matter=[9]*(1+max(max(e) for e in E))
            for i in order:
                u,v=E[i]
                if matter[u] not in (9,2) or matter[v] not in (9,3):break
                matter[u]=2 if matter[u]==9 else 9
                matter[v]=3 if matter[v]==9 else 9
            # At least one opposite pair of neutral ports on any odd cycle.
            assert not (E==tri and all(v==9 for v in matter))
    print('two-neutral-port charge-conjugation repair blocks every neutral triangle order')
