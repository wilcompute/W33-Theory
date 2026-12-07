from functools import reduce
from operator import mul
import numpy as np
from scipy.linalg import svdvals, eigh

def paths(n, edges):
    f=np.zeros(1<<n); f[0]=1
    for s in range(1, len(f)):
        den=sum(w for i,j,w in edges if ((s>>i)^(s>>j))&1)
        v=s; acc=0
        while v:
            a=v&-v; acc+=f[s^a]; v^=a
        f[s]=acc/den if den else acc
    return f[-1]

def exact(n,r):
    A=r*np.eye(n)-np.eye(n,k=1)
    w=np.sort(2*svdvals(A))
    lo=2*r**n*(1-r)/(1-r**n)
    hi=2*r**n*np.sqrt((1-r*r)/(1-r**(2*n)))
    assert lo-1e-12<=w[0]<=hi+1e-12 and w[1]>=2*(1-r)-1e-12
    if n<=8:
        H=np.zeros((1<<n,1<<n))
        for s in range(1<<n):
            H[s,s]=2*((s^(s>>1))&((1<<(n-1))-1)).bit_count()
            for i in range(n): H[s,s^(1<<i)]=-r
        sp=eigh(H,subset_by_index=[0,2],eigvals_only=True)
        assert np.allclose(sp[1:]-sp[0],w[:2],atol=1e-11,rtol=0)
    return lo,w[0],hi,w[1]

for n in [2,3,5,14,17]:
    a=paths(n,[(i,i+1,1) for i in range(n-1)])
    assert np.isclose(a,2**(n-1),rtol=1e-13)
    for s in range(1<<n):
        for i in range(n):
            e=(s>>i)&1; qs=1-e; qt=e
            assert qs+e==1 and qt-e==0
    print('path',n,a,exact(n,.6))
for n in [3,5,8,10]:
    tree=[((i-1)//2,i,1+i%3) for i in range(1,n)]
    a=paths(n,tree); b=reduce(mul,[2/w for _,_,w in tree],1)
    assert np.isclose(a,b,rtol=1e-13)
    print('weighted binary tree',n,a,b)
for n in [24,48]: print('large',n,exact(n,.6))
