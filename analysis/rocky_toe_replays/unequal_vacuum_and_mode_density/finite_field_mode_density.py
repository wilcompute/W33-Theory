"""Exact integer census for staggered scalar Laplacian zeros over finite tori."""
from math import isqrt
import numpy as np

def primitive_orbit(p,m):
    n=p**m
    powers=np.array([p**i for i in range(m)],dtype=np.int64)
    # Monic degree m quotient. A full multiplicative orbit proves all nonzero elements invertible.
    coeffs=((np.arange(n)[:,None]//powers[None,:])%p).astype(np.int64)
    sub=np.array([(coeffs*-t%p)@powers for t in range(p)])
    def add(a,b):
        return int((coeffs[a]+coeffs[b])%p@powers)
    for poly in range(1,n):
        if poly%p==0: continue
        x=1; seen=set(); out=[]
        for k in range(n-1):
            if not x or x in seen:break
            seen.add(x);out.append(x)
            x=add(x*p%n,sub[x//(n//p),poly])
        if len(out)==n-1 and x==1:
            return poly,np.array(out),coeffs,powers
    raise RuntimeError("primitive polynomial not found")

def count(p,m,only=None):
    n=p**m
    P,ex,ds,pw=primitive_orbit(p,m)
    ls=[d for d in range(1,n) if (n-1)%d==0] if only is None else only
    for L in ls:
        assert (n-1)%L==0
        poles=np.arange(L)*(n-1)//L
        vals=((ds[2%p]-ds[ex[poles]]-ds[ex[-poles%(n-1)]])%p)@pw
        full=np.bincount(vals,minlength=n)
        w=np.flatnonzero(full)
        bins=full[w]
        wd=ds[w]
        count0=0
        for a,h in zip(w,bins):
            neg=(-wd-ds[a])%p@pw
            count0+=int(h)*int(bins@full[neg])
        assert 1<=count0<=2*L**2
        yield [p,m,P,L,count0,count0/L**2,(count0-1)/L**3]

if __name__=='__main__':
    print('p m primitive_polynomial L Z(inc origin) Z/L² nonzero-zero_fraction')
    for p,maxm in [(3,8),(5,5),(7,4)]:
        for m in range(1,maxm+1):
            for row in count(p,m,[p**m-1]):print(*row)
    print('same field at different periods:')
    for L in (4,8,10,20,40,80):
        if 80%L==0:
            print(*next(count(3,4,[L])))
    p,m,L=3,2,4
    _,orbit,trits,pw=primitive_orbit(p,m)
    ks=np.arange(L)*(p**m-1)//L
    a=trits[2]-trits[orbit[ks]]-trits[orbit[-ks%(p**m-1)]]
    brute=sum(int(np.all((a[i]+a[j]+a[k])%p==0)) for i in range(L) for j in range(L) for k in range(L))
    assert brute==next(count(p,m,[L]))[4]
    print("independent all-triple L4 check:",brute)
    print('localized |support|=1 example: projection weight is exactly Z/L³;')
    print('a state made from one exceptional Fourier mode has weight exactly 1.')
