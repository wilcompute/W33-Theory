"""Trace-symplectic finite-field two-design certificate, no dependencies."""
from math import gcd
import json

def rem(a,p):
    while a.bit_length()>=p.bit_length(): a^=p<<(a.bit_length()-p.bit_length())
    return a

def pgcd(a,b):
    while b: a,b=b,rem(a,b)
    return a

def mul(a,b,p):
    z=0
    while b:
        if b&1: z^=a
        b>>=1
        a<<=1
        if a.bit_length()==p.bit_length(): a^=p
    return z

def irreducible(p,n):
    z=2
    for i in range(1,n+1):
        z=mul(z,z,p)
        if i in (n//2,n//13) and i and pgcd(z^2,p)!=1: return False
    return z==2

def trace(x,p,n):
    s=0
    for _ in range(n):
        s^=x
        x=mul(x,x,p)
    assert s in (0,1)
    return s

def rank(rows):
    b={}
    for row in rows:
        while row:
            j=row.bit_length()-1
            if j in b: row^=b[j]
            else: b[j]=row;break
    return len(b)

if __name__=="__main__":
    n=52
    f=next((1<<n)|z for z in range(3,10001,2) if irreducible((1<<n)|z,n))
    T=[sum(trace(mul(1<<j,1<<i,f),f,n)<<j for j in range(n)) for i in range(n)]
    assert rank(T)==n
    p,q=0b10011,16
    count={}
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if mul(a,d,p)^mul(b,c,p)==1:
                        count[a,c]=count.get((a,c),0)+1
    assert len(count)==q*q-1 and set(count.values())=={q}
    Q=1<<n
    print(json.dumps({"irreducible_polynomial_bits":hex(f),"trace_pairing_rank":rank(T),
                      "small_field_transitivity_classes":len(count),
                      "small_field_equal_column_multiplicity":q,
                      "large_field_exact_projective_ensemble_size":str(Q**3*(Q**2-1))},indent=2))
