from fractions import Fraction as Q
from math import sqrt, sin, cos, pi
from random import Random

def inner(a,b): return -a[0]*b[0]+a[1]*b[1]
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scl(s,a): return tuple(s*x for x in a)
def sub(a,b): return add(a,scl(-1,b))

# Exact obstruction on the five-node slice, using rational d and normal.
Y=[(Q(t),Q(j)) for j,t in enumerate([0,0,0,Q(6,5),0])]
D1=scl(Q(1,2),sub(Y[2],Y[0])); D2=scl(Q(1,2),sub(Y[3],Y[1]))
N2=scl(Q(5,4),(D2[1],D2[0]))
assert D1==(0,1) and D2==(Q(3,5),1) and inner(D2,D2)==Q(16,25)
assert inner(N2,N2)==-1
assert scl(Q(1,2),D2)[0]==Q(3,10)
assert scl(Q(1,2),N2)[1]==Q(3,8)
print("rational D-D normal and H-D tangential defects",Q(3,10),Q(3,8))

def data(Y, h, winding=False):
    n=len(Y)
    def D(z,j,embed=False):
        a,b=z[(j+1)%n],z[(j-1)%n]
        if winding and embed:
            if j==n-1: a=add(a,(0,n*h))
            if j==0: b=add(b,(0,-n*h))
        return scl(1/(2*h),sub(a,b))
    d=[D(Y,j,True) for j in range(n)]
    q=[inner(x,x) for x in d]
    u=[scl(1/sqrt(e),(x[1],x[0])) for x,e in zip(d,q)]
    return D,d,q,u

def values(Y,h,N,M):
    D,d,q,u=data(Y,h,True)
    f=[scl(s,n) for s,n in zip(N,u)]
    g=[scl(s,n) for s,n in zip(M,u)]
    CN=[-inner(n,D(f,j)) for j,n in enumerate(u)]
    CM=[-inner(n,D(g,j)) for j,n in enumerate(u)]
    S=[(N[j]*CM[j]-M[j]*CN[j])/q[j] for j in range(len(u))]
    return S, f,g,d

rng=Random(485)
worst=0.
for _ in range(100):
    n=12; h=.15
    Y=[(.025*rng.uniform(-1,1),i*h) for i in range(n)]
    N=[rng.uniform(-1,1) for _ in Y]; M=[rng.uniform(-1,1) for _ in Y]
    v,f,g,d=values(Y,h,N,M)
    eps=1e-6
    def normal(z,l):
        return [scl(s,n) for s,n in zip(l,data(z,h,True)[-1])]
    def difference(U, l):
        plus=normal([add(y,scl(eps,x)) for y,x in zip(Y,U)],l)
        minus=normal([add(y,scl(-eps,x)) for y,x in zip(Y,U)],l)
        return [scl(.5/eps,sub(a,b)) for a,b in zip(plus,minus)]
    af=difference(f,M); bg=difference(g,N)
    actual=[sub(a,b) for a,b in zip(af,bg)]
    expected=[scl(-s,x) for s,x in zip(v,d)]
    worst=max(worst,max(abs(x) for a,b in zip(actual,expected) for x in sub(a,b)))
assert worst<2e-8
print("100 centered variation checks, max defect",worst)

prev=1.
for n in (24,48,96,192):
    h=2*pi/n; x=[h*j for j in range(n)]
    Y=[(.19*sin(t),t) for t in x]
    N=[1+.31*cos(2*t) for t in x]; M=[.3+sin(t) for t in x]
    v,*_=values(Y,h,N,M)
    exact=[(a*cos(t)+.62*b*sin(2*t))/(1-(.19*cos(t))**2) for t,a,b in zip(x,N,M)]
    err=max(abs(a-b) for a,b in zip(v,exact))
    if n>24: assert 3.5<prev/err<4.5
    prev=err
    print(n,err)
