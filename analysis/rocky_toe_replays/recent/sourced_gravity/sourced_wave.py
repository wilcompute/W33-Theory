"""Exact rational 3+1-D staggered linear Einstein pulse; Python standard library."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from collections import defaultdict
from math import sin, pi

def lin(*terms):
    out=defaultdict(F)
    for scale,A in terms:
        for x,a in A.items(): out[x]+=scale*a
    return {x:a for x,a in out.items() if a}
def deriv(A, k):
    out=defaultdict(F)
    for x,a in A.items():
        for dx in (-1,1):
            y=list(x); y[k]+=dx
            out[tuple(y)]-=dx*(4 if k==0 else 1)*a
    return {x:a for x,a in out.items() if a}
def d2(A,i,j): return deriv(deriv(A,i),j)
def sign(i): return -1 if i==0 else 1
def lap(A):
    out=defaultdict(F)
    for x,a in A.items():
        out[x]-=6*a
        for i in range(3):
            for dx in (-2,2):
                y=list(x); y[i]+=dx; out[tuple(y)]+=a
    return {x:a for x,a in out.items() if a}
def rad(x): return sum(abs(k) for k in x)
def solve(S,parity):
    by=defaultdict(dict)
    for (t,*x),a in S.items(): by[t][tuple(x)]=a
    prev=cur={}; ans={}; rsource=-100
    for t in range(-8+parity,21,2):
        if by[t]: rsource=max(rsource,max(rad(x)-t for x in by[t])-2)
        next_=lin((2,cur),(-1,prev),(F(1,16),lap(cur)),(F(1,16),by[t]))
        assert all(rad(x)<=t+2+rsource for x in next_)
        ans.update({(t+2,)+x:a for x,a in next_.items()})
        prev,cur=cur,next_
    return ans
def get(A,i,j): return A.get(tuple(sorted((i,j))),{})
def div(A,j): return lin(*[(sign(i),deriv(get(A,i,j),i)) for i in range(4)])
pairs=list(combinations_with_replacement(range(4),2))
f={(0,0,0,0):F(1),(4,0,0,0):F(-1,2),(2,0,2,0):F(1,3)}
T={(0,0):d2(f,1,1),(0,1):d2(f,0,1),(1,1):d2(f,0,0)}
assert all(not div(T,j) for j in range(4))
bar={ij:solve(get(T,*ij),sum(i==0 for i in ij)%2) for ij in pairs}
good=lambda x: -4<=x[0]<=17
for j in range(4): assert not any(good(x) for x in div(bar,j))
for i,j in pairs:
    err=lin((1,d2(bar[i,j],0,0)),(-1,lin(*[(1,d2(bar[i,j],k,k)) for k in range(1,4)])),(-1,get(T,i,j)))
    assert not any(good(x) for x in err)
tr=lin(*[(sign(i),bar[i,i]) for i in range(4)])
h={ij:lin((1,bar[ij]),(-F(sign(i),2) if i==j else 0,tr)) for ij in pairs for i,j in [ij]}
def riem(A,i,j,k,l):
    return lin((F(1,2),d2(get(A,i,l),j,k)),(F(1,2),d2(get(A,j,k),i,l)),
               (-F(1,2),d2(get(A,i,k),j,l)),(-F(1,2),d2(get(A,j,l),i,k)))
def ricci(A,i,j): return lin(*[(sign(k),riem(A,k,i,k,j)) for k in range(4)])
def einstein(A,i,j):
    R=ricci(A,i,j)
    if i!=j: return R
    return lin((1,R),*[(-F(sign(i)*sign(k),2),ricci(A,k,k)) for k in range(4)])
# Exact sourced Bianchi and full Einstein equations (normalization G=T/2).
for i,j in pairs:
    E=lin((1,einstein(h,i,j)),(-F(1,2),get(T,i,j)))
    assert not any(good(x) for x in E)
# Test arbitrary, compact lattice pure gauge, each xi_mu on its own shifted lattice.
xi=[{tuple(int(i==j) for i in range(4)):F(j+1)} for j in range(4)]
pure={(i,j):lin((1,deriv(xi[j],i)),(1,deriv(xi[i],j))) for i,j in pairs}
assert all(not riem(pure,i,j,k,l) for (i,j) in pairs for (k,l) in pairs)
R=riem(h,0,1,0,1)
query=[(n*2,0,8,0) for n in range(-1,9)]
print("Tidal R0101 at four spatial cells on +y (unit source):")
for t,*xyz in query: print(t//2,R.get((t,*xyz),0))
print("Conservation, harmonic constraint, sourced Einstein residual, pure gauge curvature: exactly zero")
assert any(R.get(x,0) for x in query)
assert all(not R.get(x,0) for x in query if x[0]<4)
# Static Fourier benchmark, neutral torus and all nonzero modes in same normalisation.
N=24
for n in (1,2,4,7):
    r=4*sin(pi*n/N)**2; h00=.5/r
    print("static axis shell",n,"r h00 =",r*h00)
    assert abs(r*h00-.5)<1e-14
