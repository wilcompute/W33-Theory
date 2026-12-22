# Root basis helper reproduced from prior packet e8_graded_frame_deformation_20261222/e8_graded_contraction.py.
"""Exact E8 root-frame grading mismatch, low-grade no-contraction certificate."""
import itertools,collections,json,sympy as sp
# Bourbaki simple roots in doubled Euclidean coordinates.
S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),(0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),(0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
A=[[sum(a*b for a,b in zip(u,v))//4 for v in S] for u in S]
Q=sp.Matrix(S).T;inv=Q.inv()
def coords(v):
    x=inv*sp.Matrix(v);assert all(i.q==1 for i in x);return tuple(map(int,x))
roots=[]
for i,j in itertools.combinations(range(8),2):
    for u,v in itertools.product((-2,2),repeat=2):
        x=[0]*8;x[i]=u;x[j]=v;roots.append(tuple(x))
for v in itertools.product((-1,1),repeat=8):
    if sum(x<0 for x in v)%2==0:roots.append(v)
R={coords(v) for v in roots};assert len(R)==240
frame=[]
for i in range(0,8,2):
    for v in (2,-2):
        x=[0]*8;x[i]=2;x[i+1]=v;z=coords(x);frame.append(z if sum(z)>0 else tuple(-a for a in z))
F=set(frame)|{tuple(-a for a in v) for v in frame}
heights=[sum(v) for v in frame]
simple=[tuple(int(i==j) for i in range(8)) for j in range(8)]
# Each frame grade1 root is a simple positive root; finite Dynkin tree has a perfect matching,
# hence any orthogonal set has at most 4 such roots.
edges=[(i,j) for i in range(8) for j in range(i+1,8) if A[i][j]==-1]
inds=[]
for mask in range(256):
    if all(not(mask>>i&1 and mask>>j&1) for i,j in edges):inds.append(mask)
assert max(x.bit_count() for x in inds)==4 and heights.count(1)==4
# finite grade <= 8 only real roots; all affine positive real roots with grade=31n+height
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def eps(a,b):
    t=sum(a[i]*b[i] for i in range(8))+sum(a[i]*b[j]*A[i][j] for i in range(8) for j in range(i))
    return (-1)**(t%2)
def bracket(p,q):
    a,n=p;b,m=q;c=add(a,b)
    return ((c,n+m),eps(a,b)) if c in R else (None,0)
def modes(W):
    B=[]
    for a in sorted(R):
        for n in range(0,2):
            w=sum(a)+31*n
            if 1<=w<=W:B.append((a,n))
    return sorted(B,key=lambda p:(sum(p[0])+31*p[1],p))
