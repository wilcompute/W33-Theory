from itertools import permutations,product
from fractions import Fraction as Q
P=list(permutations(range(4))); one=P[0]; A=range(8)
def mul(p,q):return tuple(p[i] for i in q)
def inv(p):return tuple(p.index(i) for i in range(4))
def act(p,a):return sum(((a>>j)&1)<<p[j] for j in range(4))
def can(a):return min(a,a^15)
T={tuple(z%3 for z in (j,k,k+j,k+2*j)) for j,k in product(range(3),repeat=2)}
c={}
for p in P:
    vals=[a for a in A if {tuple((-1 if a>>i&1 else 1)*v[p.index(i)]%3 for i in range(4)) for v in T}==T]
    assert len(vals)==1
    c[p]=vals[0]
assert all(c[mul(p,q)]==c[p]^can(act(p,c[q])) for p,q in product(P,repeat=2))
C=[p for p in P if c[p]==0]; rr=next(p for p in C if p!=one)
ex={one:0,rr:1,mul(rr,rr):2}
assert len(C)==3 and set(ex)==set(C)
t={a:next(p for p in P if c[p]==a) for a in A}
def h(p,y):return can(act(p,y))^c[p]
def power(p,y):
    return ex[mul(mul(inv(t[h(p,y)]),p),t[y])]
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
def fixed(p):return sum(i==j for i,j in enumerate(p))
pairs={frozenset((frozenset((0,i)),frozenset(set(range(4))-{0,i}))) for i in (1,2,3)}
def charTables(a,K):
    if a==0:
        def d2(p):
            return sum(frozenset(frozenset(p[i] for i in pair) for pair in m)==m for m in pairs)-1
        return [(1,lambda p:1),(1,sign),(2,d2),(3,lambda p:fixed(p)-1),(3,lambda p:sign(p)*(fixed(p)-1))]
    if a==1:
        return [(1,lambda p:1),(1,sign),(2,lambda p:fixed(p)-2)]
    r=next(p for p in K if mul(p,p)!=one)
    sq=mul(r,r); powers=[one,r,sq,mul(sq,r)]
    s=next(p for p in K if p not in powers)
    coord={mul(p,one if l==0 else s):(m,l) for m,p in enumerate(powers) for l in (0,1)}
    assert set(coord)==set(K) and mul(s,s)==one and mul(mul(s,r),s)==inv(r)
    return [(1,lambda p,e=e,f=f:(-1)**(e*coord[p][0]+f*coord[p][1])) for e,f in product((0,1),repeat=2)]+[(2,lambda p:2 if p==one else -2 if p==sq else 0)]

# Exact field Q(zeta_3), zeta²=-1-zeta.
Z=(Q(0),Q(0)); U=(Q(1),Q(0)); roots=(U,(Q(0),Q(1)),(Q(-1),Q(-1)))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(q,a):return q*a[0],q*a[1]
def prod(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]
def csum(xs):
    out=Z
    for x in xs:out=add(out,x)
    return out
def dag(a):return a[0]-a[1],-a[1]
def matprod(L,R):
    return [[csum(prod(L[i][s],R[s][j]) for s in A) for j in A] for i in A]
I=[[U if i==j else Z for j in A] for i in A]
O=[[Z for j in A] for i in A]
all_projectors=0
for a in (0,3,1):
    K=[p for p in P if can(act(p,a))==a]
    for j,k in product(range(3),repeat=2):
        def phase(p,y):return (j*power(p,y)-k*power(p,y^a))%3
        for p,q,y in product(K,K,A):
            assert h(p,h(q,y))==h(mul(p,q),y)
            assert (phase(q,y)+phase(p,h(q,y))-phase(mul(p,q),y))%3==0
        mats=[]
        for d,chi in charTables(a,K):
            M=[[Z for _ in A] for _ in A]
            for p,y in product(K,A):
                z=h(p,y)
                M[z][y]=add(M[z][y],scale(Q(d*chi(inv(p)),len(K)),roots[phase(p,y)]))
            assert all(M[i][l]==dag(M[l][i]) for i,l in product(A,repeat=2))
            mats.append(M)
        assert all(csum(M[i][l] for M in mats)==I[i][l] for i,l in product(A,repeat=2))
        for r,s in product(range(len(mats)),repeat=2):
            assert matprod(mats[r],mats[s])==(mats[r] if r==s else O)
        tr=[csum(M[i][i] for i in A) for M in mats]
        assert all(b==0 and x.denominator==1 for x,b in tr)
        ranks=tuple(int(x) for x,_ in tr)
        expected = ((1,1,0,3,3) if j==k else (0,0,2,3,3)) if a==0 else ((1,1,1,1,4) if a==3 else ((2,2,4) if (j+k)%3==0 else (1,1,6)))
        assert ranks==expected
        if a==0:
            # Squared norm on the normalized uniform preparation: full vacuum iff equal probes.
            assert scale(Q(1,8),csum(mats[0][i][l] for i,l in product(A,repeat=2)))==(U if j==k else Z)
        all_projectors+=len(mats)
        print(a,j,k,ranks)
assert all_projectors==117
print('117 exact Hermitian orthogonal channel projectors, including zero outcomes.')
