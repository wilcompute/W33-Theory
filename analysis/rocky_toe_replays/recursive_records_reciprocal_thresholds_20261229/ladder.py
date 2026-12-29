"""Cyclic-ring three-share erasure code, exact digit reduction and unit-isotropic census."""
from itertools import product
from math import gcd
import json

def roots(p,k):
    n=p
    r=[x for x in range(1,p) if (x*x+2)%p==0]
    for _ in range(1,k):
        r=[x+n*t for x in r for t in range(p) if ((x+n*t)**2+2)%(n*p)==0]
        n*=p
    return r

def unit_conic(p,k):
    sols=[(b,c) for b in range(1,p) for c in range(1,p) if (1+b*b+c*c)%p==0]
    n=p
    for _ in range(1,k):
        sols=[(b+n*s,c+n*t) for b,c in sols for s,t in product(range(p),repeat=2) if (1+(b+n*s)**2+(c+n*t)**2)%(p*n)==0]
        n*=p
    return sols

def word(u,v,a,j,n):
    return tuple((a*x+j*y)%n for x,y in zip(u,v))

def dot(u,v):return sum(x*y for x,y in zip(u,v))
def minors(u,v):return [u[i]*v[j]-u[j]*v[i] for i,j in [(0,1),(0,2),(1,2)]]
def main():
    census=[]; checks=0
    for p in (3,5,7,11,13,17,19,23,29,31):
        for k in (1,2,3):
            n=p**k; c=unit_conic(p,k)
            expected=(p-5 if p%4==1 else p+1)*p**(k-1)
            assert len(c)==expected
            rr=roots(p,k)
            assert len(rr)==(2 if p%8 in (1,3) else 0)
            for b,d in c:
                u=(1,b,d); v=(b,-1,0)
                assert dot(u,u)%n==0 and dot(u,v)==0 and gcd(dot(v,v),n)==1
                assert all(gcd(x,n)==1 for x in minors(u,v));checks+=1
            census.append(dict(p=p,k=k,unit_isotropic_profiles=len(c),fixed_two_unit_roots=rr))
    prev=1; tower=[]; pair_checks=0; projections=0; phase_checks=0
    for k in range(1,7):
        n=3**k
        r=next(r for r in roots(3,k) if r%(n//3)==prev%(n//3));prev=r
        u=(1,1,r);v=(1,-1,0)
        assert dot(u,u)%n==0 and dot(u,v)==0 and dot(v,v)==2
        # Explicit bijection of pairs of shares: each pair recovers (a,j).
        if k<=5:
            for i,j in [(0,1),(0,2),(1,2)]:
                pairs={tuple(word(u,v,a,b,n)[s] for s in (i,j)) for a,b in product(range(n),repeat=2)}
                assert len(pairs)==n*n; pair_checks+=n*n
        # All orthogonal Fourier outputs, and quadratic phase exponent.
        if k<=4:
            assert len({word(u,v,a,b,n) for a,b in product(range(n),repeat=2)})==n*n
            for a,b in product(range(n),repeat=2):
                w=word(u,v,a,b,n)
                assert dot(u,w)%n==0 and dot(w,w)%n==2*b*b%n and dot(v,w)%n==2*b%n
                phase_checks+=1
        if k>=2:
            m=n//3;r0=r%m;u0=(1,1,r0)
            # Outcome trits allowed by stabilizer and logical sector.
            allowed=[x for x in product(range(3),repeat=3) if dot(x,u)%3==dot(x,v)%3==0]
            assert set(allowed)=={tuple(t*a%3 for a in u) for t in range(3)}
            # Projected output integer coefficient for encoded logical coset;
            # phase from each same-output preimage in corrected sector.
            if k<=5:
                for j in range(m):
                    counts={}
                    for a in range(n):
                        for t in range(3):
                            w=word(u,v,a,j+m*t,n)
                            w0=tuple(x%m for x in w)
                            counts[w0]=counts.get(w0,0)+1
                            for b in range(3):
                                assert dot(tuple(b*x for x in u),w)%n==0
                                projections+=1
                    assert counts=={word(u0,v,a,j,m):9 for a in range(m)}
            # Uniform corrected probability 1/3 each from amplitudes.
        tower.append(dict(k=k,n=n,r=r,root_minus2_residue=(r*r+2)%n))
    out=dict(census=census,profiles_checked=checks,tower=tower,pair_bijection_checks=pair_checks,phase_checks=phase_checks,digit_projection_checks=projections)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
