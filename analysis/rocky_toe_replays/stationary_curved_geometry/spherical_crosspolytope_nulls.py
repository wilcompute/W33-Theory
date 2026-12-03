"""Exact spherical constant-curvature counterpart on the same cross-polytope."""
from itertools import combinations, product
from sympy import Matrix, eye, zeros
import numpy as np
from math import acos, sin, cos, pi, sqrt
E=[(i,j,s,t) for i,j in combinations(range(5),2) for s,t in product((1,-1),repeat=2)]
ev=[(2*i+int(s<0),2*j+int(t<0)) for i,j,s,t in E]
I={k:i for i,k in enumerate(ev)}
L=[(i,s,j) for i in range(5) for s in (1,-1) for j in range(5) if i!=j]
J={a:i for i,a in enumerate(L)}
H=Matrix(40,40,lambda e,f:-2 if not (set(E[e][:2])&set(E[f][:2])) else 0)
D=zeros(40)
for row,(i,j,s,t) in enumerate(E):
    D[row,J[i,s,j]]=-t
    D[row,J[j,t,i]]=-s
assert H*D==zeros(40)
assert D.rank()==30 and H.rank()==10
print('curve action spectrum',H.eigenvals())
assert H.eigenvals()=={-24:1,16:4,-8:5,0:30}
print('shared vertex displacement rank',D.rank(),'full Hessian rank',H.rank())

# Independent finite-difference of the Schlaefli gradient.
S=[tuple(2*i+s for i,s in enumerate(b)) for b in product(range(2),repeat=5)]
T=sorted({h for c in S for h in combinations(c,3)})
def cot_parts(l):
    e={h:2*pi for h in T}
    for c in S:
        G=np.eye(5)
        for i,j in combinations(range(5),2):G[i,j]=G[j,i]=cos(l[I[c[i],c[j]]])
        X=np.linalg.inv(G)
        for h in combinations(range(5),3):
            a,b=[j for j in range(5) if j not in h]
            e[tuple(c[j] for j in h)]-=acos(-X[a,b]/sqrt(X[a,a]*X[b,b]))
    return e
def g(l):
    result=np.zeros(40);eps=cot_parts(l)
    for a,b,c in T:
        E0=[I[a,b],I[a,c],I[b,c]]
        aa=[l[j] for j in E0]
        for j,k in enumerate(E0):
            def area(q):
                return sum(acos((cos(q[t])-cos(q[(t+1)%3])*cos(q[(t+2)%3]))/(sin(q[(t+1)%3])*sin(q[(t+2)%3]))) for t in range(3))-pi
            plus=aa[:];minus=aa[:];plus[j]+=1e-5;minus[j]-=1e-5
            result[k]+=eps[a,b,c]*(area(plus)-area(minus))/2e-5
    return result
x=np.full(40,pi/2);q=np.random.default_rng(4).normal(size=40);eps=1e-5
err=max(abs((g(x+eps*q)-g(x-eps*q))/(2*eps)-np.array(H).astype(float)@q))
print('Hessian directional FD error',err);assert err<5e-7
