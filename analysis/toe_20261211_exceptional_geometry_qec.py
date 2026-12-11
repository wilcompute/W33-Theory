#!/usr/bin/env python3
"""D4 two-shell isotropy, passive symplectic gates and toric homology.
Run: python analysis/toe_20261211_exceptional_geometry_qec.py
Exact rational moments and integer group/coset operations. The full 1152
orthogonal automorphisms are not all Gaussian symplectic operations.
Canonical Weyl normalization: Lambda=sqrt(2*pi) D4, dimension 2.
References: arXiv:2611.40592; https://www.mdpi.com/2624-960x/8/4/116
"""
import numpy as np
import itertools as it
from collections import Counter
from fractions import Fraction as F
from math import factorial, prod
I=np.eye(4,dtype=int)
J=np.kron(np.eye(2,dtype=int),[[0,1],[-1,0]])
roots=[s*I[i]+t*I[j] for i,j in it.combinations(range(4),2)
       for s,t in it.product([-1,1],repeat=2)]
G=[]
for p in it.permutations(range(4)):
    for s in it.product([-1,1],repeat=4): G.append(2*I[:,p]*s)
rows=list(it.product([-1,1],repeat=4))
for r in it.product(rows,repeat=4):
    a=np.array(r)
    if np.array_equal(a@a.T,4*I):G.append(a)
assert len(G)==1152 and len({tuple(a.flat) for a in G})==1152
rootset={tuple(x) for x in roots}
assert all({tuple(a@x//2) for x in roots}==rootset for a in G)
S=[a for a in G if np.array_equal(a.T@J@a,4*J)]
A=[a for a in G if np.array_equal(a.T@J@a,-4*J)]
assert len(S)==len(A)==96
rep=np.array([[0,0,0,0],[2,0,0,0],[1,1,1,1],[-1,1,1,1]])
def coset(v):
    return next(i for i,w in enumerate(rep)
                if np.all((v-w)%2==0) and sum(v-w)%4==0)
def action(a):
    return tuple(coset(a@v//2) for v in rep)
assert Counter(Counter(action(a) for a in S).values())=={16:6}
assert Counter(Counter(action(a) for a in G).values())=={192:6}
# Canonical symplectic discriminant pairing: distinct nonzero classes
# have half-integer pairing, so Weyl commutators are -1.
for i,j in it.combinations(range(1,4),2):
    assert int(rep[i]@J@rep[j])%4==2
# sqrt(pi) scaling with [q,p]=i is not an integral stabilizer lattice.
assert np.array([1,1,0,0])@J@np.array([0,1,1,0])==1
print('GKP orthogonal, symplectic, antisymplectic:',len(G),len(S),len(A))
print('GKP triality lifts:',Counter(action(a) for a in S))
R=[tuple(F(int(x*x),2) for x in a) for a in roots]
D=[tuple(F(int(x*x)) for x in a) for a in list(I)+list(-I)]+[(F(1,4),)*4]*16
def moment(shell,p):
    return sum(prod(x**n for x,n in zip(a,p)) for a in shell)/len(shell)
def df(n): return prod(range(n,0,-2))
def sph(p): return F(prod(df(2*n-1) for n in p),prod(4+2*i for i in range(sum(p))))
for k in range(1,5):
    bad=[p for p in it.product(range(k+1),repeat=4)
         if sum(p)==k and moment(R+D,p)!=sph(p)]
    assert len(bad)==(0 if k<4 else 35)
    print('degree',2*k,'mismatches',len(bad))
assert moment(R+D,(4,0,0,0))-sph((4,0,0,0))==F(1,256)
# Positive, commensurate D4 stencil: shells R (radius sqrt2), D (radius 2)
# per-bond relative weight 8:1; sixth moments cancel anisotropy.
for k in range(1,4):
    for p in it.product(range(k+1),repeat=4):
        if sum(p)==k:
            assert (8*2**k*moment(R,p)+4**k*moment(D,p))/9==F(8*2**k+4**k,9)*sph(p)
coeff=[F((-1)**(k+1),factorial(2*k))*F(8*2**k+4**k,9)*sph((k,0,0,0))
       for k in range(1,4)]
assert coeff==[F(5,18),F(-1,36),F(1,648)]
assert [x/coeff[0] for x in coeff]==[1,F(-1,10),F(1,180)]
print('normalized stencil:',[str(x/coeff[0]) for x in coeff])
# Scalar stress reconstruction follows from fourth moment;
# central-force vector displacement kernel is FULL rank, not graviton.
k=np.array([1,2,3,4])
Q=sum((a@k)**2*np.outer(a,a) for a in roots)/96
assert np.allclose(Q,(k@k*I+2*np.outer(k,k))/24)
print('elastic eigenvalues:',np.linalg.eigvalsh(Q))
# Toric logical homology on R^4 / L D4. The two-dimensional radical
# of the mod-two Gram form has full stabilizer of order 16*6*6=576.
B=np.array([[1,0,0,0],[-1,1,0,0],[0,-1,1,1],[0,0,-1,1]])
pairs=list(it.combinations(range(4),2))
def lattice(a):
    M=np.rint(np.linalg.solve(B,a@B/2)).astype(int)
    assert np.array_equal(2*B@M,a@B)
    return M%2
def ext(M):
    return tuple((M[i,k]*M[j,l]-M[i,l]*M[j,k])%2 for i,j in pairs for k,l in pairs)
M=B.T@B%2
rad=[np.array(v) for v in it.product(range(2),repeat=4) if not np.any(M@v%2)]
assert len(rad)==4
for grp,n in [(G,576),(S,48)]:
    images={tuple(lattice(a).flat) for a in grp}
    assert len(images)==len({ext(lattice(a)) for a in grp})==n
    assert all(not np.any(M@np.array(v).reshape(4,4)@r%2) for v in images for r in rad)
    assert len({tuple(tuple(lattice(a)@r%2) for r in rad) for a in grp})==6
    print('toric H1,H2 image order:',n,n)
print('PASS exceptional geometry/QEC')
