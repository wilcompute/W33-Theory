"""Exact eight-invariant scalar beta algebra by graph contraction."""
import itertools as it
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod
import json
import numpy as np
import sympy as s
from scipy.optimize import root
edges=list(it.combinations(range(4),2));perms=list(it.permutations(range(4)))
def permute(v,p):
    a=dict(zip(edges,v))
    return tuple(a[tuple(sorted((p[i],p[j])))] for i,j in edges)
def canon(v):return min(permute(v,p) for p in perms)
graphs=[]
for v in it.product(range(4),repeat=6):
    deg=[sum(v[k] for k,e in enumerate(edges) if i in e) for i in range(4)]
    if all(x<=3 and (3-x)%2==0 for x in deg):graphs.append(v)
basis=sorted({canon(v) for v in graphs});assert len(basis)==8
lookup={v:basis.index(canon(v)) for v in graphs}
def matching(g,offset):
    slots=[list(range(offset+3*i,offset+3*i+3)) for i in range(4)];pairs=[]
    for (i,j),n in zip(edges,g):
        for _ in range(n):pairs.append((slots[i].pop(),slots[j].pop()))
    for v in slots:
        assert len(v) in (0,2)
        if v:pairs.append(tuple(v))
    return pairs
H=[]
for g in basis:
    c=Counter()
    for i,j in it.permutations(range(4),2):
        p=tuple(k for k in range(4) if k not in (i,j))+(i,j);c[permute(g,p)]+=1
    H.append(c)
def connectors(a,b):
    # Inverse spherical cubic metric: 160 Sym(I^3) -40 Sym(trace contraction).
    # Common denominator9, coefficients240 on 6 matchings and -40 on 9 trace matchings.
    A=list(range(a,a+3));B=list(range(b,b+3));out=[]
    for p in it.permutations(B):out.append((240,list(zip(A,p))))
    for i,j in it.product(A,B):out.append((-40,[(i,j),tuple(k for k in A if k!=i),tuple(k for k in B if k!=j)]))
    return out
C=[(c*d,p+q) for c,p in connectors(6,18) for d,q in connectors(9,21)]
external=list(range(6))+list(range(12,18));ext=set(external)
vert={i:(i//3 if i<6 else i//3-2) for i in external};eid={p:i for i,p in enumerate(edges)}
@lru_cache(None)
def merge(g,h):
    P=[-1]*24
    for a,b in matching(g,0)+matching(h,12):P[a]=b;P[b]=a
    out=[0]*8
    for coeff,links in C:
        Q=[-1]*24
        for a,b in links:Q[a]=b;Q[b]=a
        used=set();counts=[0]*6
        for i in external:
            if i in used:continue
            used.add(i);j=P[i]
            while j not in ext:
                used.add(j);j=Q[j];used.add(j);j=P[j]
            used.add(j);a,b=sorted((vert[i],vert[j]))
            if a!=b:counts[eid[a,b]]+=1
        loops=0
        for i in range(24):
            if i in used:continue
            loops+=1;j=i
            while j not in used:
                used.add(j);j=P[j];used.add(j);j=Q[j]
        out[lookup[tuple(counts)]]+=coeff*8**loops
    return out
B=[]
for i,j in it.product(range(8),repeat=2):
    vals=[0]*8
    for g,c in H[i].items():
        for h,d in H[j].items():
            for k,v in enumerate(merge(g,h)):vals[k]+=c*d*v
    # B(f)=Tr(G^-1 Hess Q G^-1 Hess Q)/48.
    B.append([F(v,48*81) for v in vals])
assert all(B[8*i+j]==B[8*j+i] for i,j in it.product(range(8),repeat=2))
def pairings(a):
    if not a:yield [];return
    for j in range(1,len(a)):
        for p in pairings(a[1:j]+a[j+1:]):yield [(a[0],a[j])]+p
counts=[0]*8
for p in pairings(list(range(12))):
    v=[0]*6
    for a,b in p:
        i,j=sorted((a//3,b//3))
        if i!=j:v[eid[i,j]]+=1
    counts[lookup[tuple(v)]]+=1
assert sum(counts)==10395
haar=[F(c,prod(range(8,19,2))) for c in counts]
bh=[sum(haar[i]*haar[j]*B[8*i+j][k] for i,j in it.product(range(8),repeat=2)) for k in range(8)]
assert sum(haar)==F(11,4096) and sum(bh)==F(2725,7168)
T=np.zeros((8,8,8));T[0,0,0]=1
for j in range(1,8):
    for p in set(it.permutations([0,j,j])):T[p]=1/3
vals=[]
for g in basis:
    labels=[['']*3 for _ in range(4)]
    for k,(a,b) in enumerate(matching(g,0)):labels[a//3][a%3]=labels[b//3][b%3]=chr(97+k)
    vals.append(np.einsum(','.join(''.join(x) for x in labels)+'->',T,T,T,T,optimize=True))
assert abs(sum(float(c)*v for c,v in zip(haar,vals))-3/80)<1e-12
assert abs(sum(float(c)*v for c,v in zip(bh,vals))-9)<1e-10
x=s.symbols('x:8')
beta=s.Matrix([-x[k]+sum(x[i]*x[j]*B[8*i+j][k] for i,j in it.product(range(8),repeat=2)) for k in range(8)])
J=beta.jacobian(x)
def square(a,b):
    z=[s.S(0)]*8;z[1]=a*a;z[4]=2*a*b;z[5]=b*b;return s.Matrix(z)
L=square(s.Rational(9,800),0);HH=square(-s.Rational(3,1600),s.Rational(1,160));N=square(s.Rational(9,960),s.Rational(6,960))
pts={'O120':3*N/128,'decoupled':3*L/16+3*HH/120,'linear_only':3*L/16,'harmonic_only':3*HH/120,'gaussian':s.zeros(8,1)}
fixed={}
for name,p in pts.items():
    q=dict(zip(x,p));assert beta.subs(q)==s.zeros(8,1)
    fixed[name]={'coefficients':list(map(str,p)),'stability':{str(a):int(b) for a,b in J.subs(q).eigenvals().items()}}
assert fixed['decoupled']['stability']=={'-9/10':2,'-19/20':1,'-103/120':1,'-5/8':1,'1':2,'23/40':1}
# Numerical search is nonexhaustive; scaled coefficients for conditioning.
C0=np.array(B,float).reshape(8,8,8)*1e-4
fn=lambda a:-a+np.einsum('i,j,ijk->k',a,a,C0)
jac=lambda a:-np.eye(8)+2*np.einsum('j,ijk->ki',a,C0)
found=[np.array(p,float).ravel()*1e4 for p in pts.values()];rng=np.random.default_rng(19)
for k in range(400):
    seed=(found[k%len(found)] if k%3==0 else np.zeros(8))+rng.normal(size=8)*10**rng.uniform(-2,0.6)
    sol=root(fn,seed,jac=jac,tol=1e-10)
    if np.linalg.norm(fn(sol.x))>1e-9 or any(np.linalg.norm(sol.x-a)<1e-5 for a in found):continue
    found.append(sol.x)
out=dict(basis=basis,wick_counts=counts,haar=list(map(str,haar)),haar_beta=list(map(str,bh)),
         beta_structure_constants=[list(map(str,v)) for v in B],fixed_points=fixed,
         numerical_search=[dict(coefficients=(a/1e4).tolist(),residual=float(np.linalg.norm(fn(a))),stability=[[float(v.real),float(v.imag)] for v in np.linalg.eigvals(jac(a))]) for a in found],
         numerical_search_complete=False)
print(json.dumps(out,indent=2))
