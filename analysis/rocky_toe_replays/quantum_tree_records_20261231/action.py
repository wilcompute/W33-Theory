"""Weyl-bus ordering interferometer for the tetrahedral tree kinetic response."""
import itertools as it
import json
import math
from pathlib import Path
import numpy as np
import sympy as s

V=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
D=s.Matrix.hstack(*[(V[i,:]-V[j,:]).T for i,j in it.combinations(range(4),2)])
subsets=list(it.combinations(range(6),3))
trees=[S for S in subsets if D[:,S].det()]
assert len(trees)==16
assert all(abs(D[:,S].det())==16 for S in trees)
def pair(a):
    return sum(a[i]*a[j] for i,j in it.combinations(range(len(a)),2))
def schedule(a,b,q,interleaved):
    # Exact unitary action on |b>, represented by integer phase exponent.
    e=0
    if interleaved:
        for v in a:
            b=(b+v)%q
            e=(e+v*b)%q
    else:
        b=(b+sum(a))%q
        for v in a:
            e=(e+v*b)%q
    return b,e
def exact_tests():
    n=0
    for q in (3,4,5,7,9,11,16,19):
        for S in subsets:
            for u in ([1]*6,[1,-1,2,-2,3,-3],[0,1,-1,0,-2,2],[4,0,0,2,-3,1]):
                a=[u[i] if i in S else 0 for i in range(6)]
                for b in range(q):
                    x,e=schedule(a,b,q,True)
                    y,f=schedule(a,b,q,False)
                    assert x==y and (e-f+pair(a))%q==0
                    n+=1
    return n
def sample(z,u):
    weights=[math.prod(z[i] for i in S) for S in trees]
    T=sum(weights)
    c=[pair([u[i] for i in S]) for S in trees]
    mean=s.Rational(sum(w*v for w,v in zip(weights,c)),T)
    A=D*s.diag(*z)*D.T
    A1=D*s.diag(*[x*v for x,v in zip(z,u)])*D.T
    M=A.inv()*A1
    kinetic=(s.trace(M*M)-s.trace(M)**2)/4
    assert kinetic==-mean/2
    assert A.det()==256*T
    # determinant coefficient from a quadratic derivative of the unnormalized record count
    x=s.symbols('x')
    assert s.expand(sum(math.prod(z[i] for i in S)*s.prod(1+x*u[i] for i in S) for S in trees)).coeff(x,2)==mean*T
    return mean,kinetic,weights,c
def run():
    checks=exact_tests()
    rows=[]
    configs=[([1]*6,[1]*6),([1]*6,[1,0,0,0,0,-1]),([1]*6,[1,-1,0,0,0,0]),([1]*6,[0]*6)]
    for k in range(24):
        configs.append(([1+(k*3+j*j+7*j)%13 for j in range(6)],[(k*7+3*j+j*j)%9-4 for j in range(6)]))
    for z,u in configs:
        mean,kinetic,w,c=sample(z,u)
        results=[]
        for q in (17,67,257,1021,4093):
            theta=2*math.pi/q
            amp=np.dot(w,np.exp(-1j*theta*np.array(c)))/sum(w)
            # phase-sensitive interferometric estimator, exactly even/odd under reversal
            reverse=np.dot(w,np.exp(1j*theta*np.array(c)))/sum(w)
            assert abs(reverse-amp.conjugate())<1e-12
            estimate=amp.imag/(2*theta)
            bound=theta**2*np.dot(w,np.abs(c)**3)/(12*sum(w))
            err=abs(estimate-float(kinetic))
            assert err<=bound+1e-12
            results.append(dict(q=q,real=float(amp.real),imag=float(amp.imag),kinetic=float(estimate),error=err,bound=float(bound)))
        rows.append(dict(z=z,u=u,pair_mean=str(mean),ADM=str(kinetic),probes=results))
    return dict(tree_count=len(trees),bus_exact_checks=checks,weighted_settings=len(rows),phase_checks=5*len(rows),rows=rows)

if __name__=='__main__':
    result=run()
    print(json.dumps(result,indent=2))
