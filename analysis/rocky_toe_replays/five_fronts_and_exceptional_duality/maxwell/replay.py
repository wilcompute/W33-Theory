from itertools import product
from math import sin,pi
from random import Random
r=Random(349921); cuts=entries=0
for L in (3,4,5,6):
    for i,s in product(range(3),range(L)):
        A=lambda d,x:int(d==i and x[i]==s)
        sh=lambda x,d:tuple((v+(j==d))%L for j,v in enumerate(x))
        cuts+=1
        for j,k in ((0,1),(0,2),(1,2)):
            for x in product(range(L),repeat=3):
                assert A(k,sh(x,j))-A(k,x)-A(j,sh(x,k))+A(j,x)==0
                entries+=1
assert (cuts,entries)==(54,20322)
for L in (3,4,5,6,8,16):
    N=L*L
    for t in range(1001):
        d=10**r.uniform(-5,1)
        z=[r.uniform(-d,d) for _ in range(N-1)]
        z=z+[-sum(z)] if t else [2*pi/N]*N
        assert abs(sum(map(sin,z))) <= (N-1)*sum(2*sin(x/2)**2 for x in z)+1e-12
print(cuts,entries,6006)
