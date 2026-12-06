"""Construct deterministic Gaussian Pascal logical pairs, using no search over GL."""
import json
from math import prod
def red(a,b):
    while a and a.bit_length()>=b.bit_length(): a^=b<<(a.bit_length()-b.bit_length())
    return a
def mul(a,b,p):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
    return red(z,p)
def gcd(a,b):
    while b:a,b=b,red(a,b)
    return a
def irreducible(p,m):
    x=red(2,p)
    y=x
    for j in range(1,m+1):
        y=mul(y,y,p)
        if j<=m//2 and gcd(y^x,p)!=1:return False
    return y==x
def rb(rows):
    b={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j in b:x^=b[j]
            else:b[j]=x;break
    return b
def par(x):return x.bit_count()&1
def direct(m,gcols):
    mask=(1<<m)-1
    singular=set(v for v in range(1<<(2*m)) if not par(v&mask&(v>>m)))
    d={frozenset([0])}
    for _ in range(m):
        d={s|t for s in d for v in singular-s if (t:=frozenset(x^v for x in s))<=singular}
    def mapv(v):
        u=0
        for j,c in enumerate(gcols):
            if v>>j&1:u^=c
        return u
    images={frozenset(mapv(v) for v in s) for s in d}
    assert len(d)==prod(2**j+1 for j in range(m))
    assert d&images=={frozenset(range(1<<m))}
    return len(d)
out=[]
for m in range(1,13):
    p=next((1<<m)|k for k in range(1,1<<m,2) if irreducible((1<<m)|k,m))
    A=[mul(2,1<<i,p) for i in range(m)]
    AT=[sum(((v>>j)&1)<<i for i,v in enumerate(A)) for j in range(m)]
    tests=[1<<i for i in range(m)]+[(1<<i)|(1<<j) for i in range(m) for j in range(i)]
    # Quadratic functions encoded by evaluations on basis vectors and their pair sums.
    images=[]
    for i in range(m):
        for j in range(i):
            t=0
            for k,y in enumerate(tests):
                Ay=mul(2,y,p)
                t|=((((y>>i)&1)*((Ay>>j)&1))^(((y>>j)&1)*((Ay>>i)&1)))<<k
            images.append(t)
    dim=len(images);basis=rb(images)
    assert len(basis)==dim
    for i in range(m):
        q=sum(((y>>i)&1)<<k for k,y in enumerate(tests))
        assert len(rb([*images,q]))==dim+1
    gcols=AT+[(1<<(m+i))^(i==0) for i in range(m)]
    assert len(rb(gcols))==2*m
    out.append({"m":m,"irreducible_polynomial_bits":hex(p),"quadratic_image_rank":dim,
                "gl_columns":gcols,"direct_generator_count":direct(m,gcols) if m<=4 else None,
                "logical_pair_weight":prod(2**i+1 for i in range(m))})
print(json.dumps(out,indent=2))
