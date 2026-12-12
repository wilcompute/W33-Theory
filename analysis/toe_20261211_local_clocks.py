"""Autonomous local multi-clock canonical toy regulator with nonlinear potentials."""
from fractions import Fraction as F
from itertools import combinations
import numpy as np
import json

class Jet:
    def __init__(self,v,g):self.v=F(v);self.g=g
    def __add__(self,b):
        if not isinstance(b,Jet):return Jet(self.v+b,self.g)
        return Jet(self.v+b.v,[x+y for x,y in zip(self.g,b.g)])
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,[-x for x in self.g])
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet(self.v*b,[x*b for x in self.g])
        return Jet(self.v*b.v,[self.v*y+b.v*x for x,y in zip(self.g,b.g)])
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0:return Jet(1,[F(0)]*len(self.g))
        return Jet(self.v**n,[n*self.v**(n-1)*x for x in self.g])

def local(n,seed):
    rng=np.random.default_rng(seed);D=5*n
    def var(i):return Jet(F(int(rng.integers(-4,5)),7),[F(j==i) for j in range(D)])
    q=[[var(2*i+a) for a in range(2)] for i in range(n)]
    p=[[var(2*n+2*i+a) for a in range(2)] for i in range(n)]
    t=[var(4*n+i) for i in range(n)]
    # V_i = nearest-neighbor strain + quartic local potential
    def V(i,x):
        return sum(F(1,2)*(x[(i+1)%n][a]-x[i][a])**2+F(1,4)*x[i][a]**4 for a in range(2))
    def grad(x,i,a):
        j=(i-1)%n;k=(i+1)%n
        return t[i]*(x[i][a]-x[k][a]+x[i][a]**3)+t[j]*(x[i][a]-x[j][a])
    # F_t=K(t/2) D(t) K(t/2). Pull back final coordinates through outer K,D.
    pp=[[p[i][a]+F(1,2)*grad(q,i,a) for a in range(2)] for i in range(n)]
    qq=[[q[i][a]-t[i]*pp[i][a] for a in range(2)] for i in range(n)]
    A=[F(1,2)*(V(i,q)+V(i,qq)+sum(x*x for x in pp[i])) for i in range(n)]
    count=0
    for i,j in combinations(range(n),2):
        x,y=A[i].g,A[j].g
        bracket=sum(x[k]*y[k+2*n]-x[k+2*n]*y[k] for k in range(2*n))
        assert -y[4*n+i]+x[4*n+j]+bracket==0
        count+=1
    rad=0
    for i,a in enumerate(A):
        for j,v in enumerate(a.g):
            k=(j%(2*n))//2 if j<4*n else j-4*n
            if v:rad=max(rad,min((k-i)%n,(i-k)%n))
    assert rad<=2
    return count,rad

def run():
    checks=0;radii=[]
    for n in (5,7,11):
        for seed in range(3):
            c,r=local(n,seed+n);checks+=c;radii.append(r)
    # Uniform clocks h: linearization about q=p=0 gives independent
    # Verlet branches. Compare canonical one-step eigenphases.
    rows=[]
    for h in (.1,.25,.5,.9):
        errs=[];speeds=[]
        for k in np.linspace(.001,np.pi,100):
            l=4*np.sin(k/2)**2
            K=np.array([[1,0],[-h*l/2,1]]);D=np.array([[1,h],[0,1]])
            U=K@D@K
            assert abs(np.linalg.det(U)-1)<1e-12
            z=np.linalg.eigvals(U);w=np.arccos(1-h*h*l/2)/h
            errs.append(abs(abs(np.angle(z[0]))/h-w))
            if k==.001:speeds.append(w/k)
        rows.append(dict(step=h,max_dispersion_residual=max(errs),low_k_velocity=speeds[0]))
    return dict(exact_rational_brackets=checks,max_support_radius=max(radii),dispersion=rows,
        constraint='C_i=p_clock_i+A_i; A_i=V_i(q)/2+|pprime_i|²/2+V_i(qprime)/2',
        uniform_linear_dispersion='cos(omega h)=1-2 h² sin²(k/2), two scalar polarizations',
        scope='exact autonomous first-class multi-clock extension of supplied finite symplectic update; not ADM or dynamical metric; uniform finite-step evolution, not exact continuous-time semigroup')
if __name__=='__main__':print(json.dumps(run(),indent=2))
