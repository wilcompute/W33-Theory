"""Exact GF(2) certificate for SL(2,2^52) shear synthesis."""
import random
import json
from field import mul, rank, trace, irreducible
N=52
P=(1<<52)|9
def f(a,b): return mul(a,b,P)
def inv(a):
    y,e,b=1,(1<<N)-2,a
    assert a
    while e:
        if e&1: y=f(y,b)
        b=f(b,b);e>>=1
    assert f(a,y)==1
    return y
def mv(A,x): return sum(((a&x).bit_count()&1)<<i for i,a in enumerate(A))
def tr(A): return [sum(((A[i]>>j)&1)<<i for i in range(N)) for j in range(N)]
def gi(A):
    B=[r|(1<<(N+i)) for i,r in enumerate(A)]
    for k in range(N):
        i=next(i for i in range(k,N) if B[i]>>k&1)
        B[k],B[i]=B[i],B[k]
        for j in range(N):
            if j!=k and B[j]>>k&1:B[j]^=B[k]
    return [x>>N for x in B]
def cols_orthogonal(B):
    def pair(v,w):return (v&mv(B,w)).bit_count()&1
    basis=[1<<i for i in range(N)]
    out=[]
    while basis:
        j=next((j for j,v in enumerate(basis) if pair(v,v)), None)
        if j is not None:
            v=basis.pop(j)
            out.append(v)
            basis=[w^(v if pair(v,w) else 0) for w in basis]
        else:
            # Remaining nondegenerate alternating block. Convert one
            # symplectic pair and one existing norm-one vector to 3 norm-one vectors.
            e=basis.pop()
            j=next(j for j,w in enumerate(basis) if pair(e,w))
            g=basis.pop(j)
            basis=[w^(e if pair(g,w) else 0)^(g if pair(e,w) else 0) for w in basis]
            u=out.pop()
            out.extend((u^e,u^g,u^e^g))
    assert all(pair(u,v)==int(i==j) for i,u in enumerate(out) for j,v in enumerate(out))
    return tr(gi(out))
def mm(A,B):
    a,b,c,d=A
    e,g,h,i=B
    return (f(a,e)^f(b,h),f(a,g)^f(b,i),f(c,e)^f(d,h),f(c,g)^f(d,i))
U=lambda x:(1,x,0,1)
L=lambda x:(1,0,x,1)
def factors(A):
    a,b,c,d=A
    ext=[]
    if not c:
        ext=[('L',1)]
        a,b,c,d=mm(L(1),A)
    r=inv(c)
    return [(s,x) for s,x in ext+[('U',f(a^1,r)),('L',c),('U',f(d^1,r))] if x]
assert irreducible(P,N)
T=[sum(trace(f(1<<j,1<<i),P,N)<<j for j in range(N)) for i in range(N)]
TI=gi(T)
rng=random.Random(81)
counts=[]
max_weight=0
for run in range(26):
    a=rng.getrandbits(N) or 1
    if run==0: A=(a,0,0,inv(a))
    else:
        b=rng.getrandbits(N)
        c=rng.getrandbits(N)
        A=(a,b,c,f(inv(a),1^f(b,c)))
    fs=factors(A)
    prod=(1,0,0,1)
    for s,b in fs: prod=mm(prod,(U if s=='U' else L)(b))
    assert prod==A
    for s,b in fs:
        if s=='U': cols=[f(b,TI[j]) for j in range(N)]
        else: cols=[mv(T,f(b,1<<j)) for j in range(N)]
        B=tr(cols)
        assert tr(B)==B and rank(B)==N and any((B[i]>>i)&1 for i in range(N))
        vv=cols_orthogonal(B) # columns of W^-T, stored as rows of W^-1
        max_weight=max(max_weight, max(v.bit_count() for v in vv))
        assert all(sum(((v>>i)&1)*((v>>j)&1) for v in vv)%2==((B[i]>>j)&1)
                   for i in range(N) for j in range(N))
    counts.append(N*len(fs))
assert max(counts)==208
print(json.dumps({"field_degree":N,"tested_lifts":len(counts),"costs":counts,
                  "max_cost":max(counts),"largest_tested_axis_logical_weight":max_weight},indent=2))
