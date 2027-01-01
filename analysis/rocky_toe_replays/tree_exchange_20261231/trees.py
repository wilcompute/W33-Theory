"""Native six-site-pair kinetic response on the fixed work chart."""
import sympy as s
from itertools import combinations
import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_arrow_20261231'))
from geometry import costs,edges
def test():
    assert all((n==6)==(4 not in e) for e,n in zip(edges,costs()))
    a=[s.Matrix(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
    E=list(combinations(range(4),2))
    d=[a[i]-a[j] for i,j in E]
    z=s.symbols('z:6')
    def A(x):return sum((t*v*v.T for t,v in zip(x,d)),s.zeros(3))
    trees=[];fans=[]
    for c in combinations(range(6),3):
        D=s.Matrix.hstack(*(d[j] for j in c))
        assert abs(D.det()) in (0,16)
        if D.det():
            trees.append(s.prod(z[j] for j in c))
            if set.intersection(*(set(E[j]) for j in c)):fans.append(trees[-1])
    T=sum(trees)
    assert len(trees)==16 and len(fans)==4 and s.expand(A(z).det()-256*T)==0
    H=s.hessian(T,z)
    at=dict(zip(z,[1]*6))
    assert H.subs(at).eigenvals()=={16:1,-2:2,-4:3}
    x=s.Matrix([2,3,5,7,11,13]);h=s.Matrix([1,3,-2,-4,3,2])
    M=A(x).inv()*A(h)
    assert (h.T*H.subs(dict(zip(z,x)))*h)[0]/T.subs(dict(zip(z,x)))==s.trace(M)**2-s.trace(M*M)
    # Trace-free diagonal and off-diagonal variations of identical Hilbert-Schmidt norm.
    J=A(z).reshape(9,1).jacobian(z)
    modes=[J.solve_least_squares(m.reshape(9,1)) for m in [s.diag(1,-1,0),s.Matrix([[0,1,0],[1,0,0],[0,0,0]])]]
    w=s.Symbol('w')
    H2=s.hessian(T+(w-1)*sum(fans),z).subs(at)
    values=[(x.T*H2*x)[0] for x in modes]
    assert s.solve(values[0]-values[1],w)==[1]
    # Sum of normalized instantaneous probabilities puts r and all six z in bijection.
    S0=s.Rational(9,26)
    rates=s.Matrix([1,2,3,4,5,6])/28
    r=1-sum(rates);m=6+2*r
    Z=(rates+s.ones(6,1)*r/16)/(m*S0)
    S=S0*s.trace(A(Z))/3
    assert (8-18*S)/(5+6*S)==r
    return dict(trees=len(trees),stars=len(fans),det_factor=256,variations=list(map(str,values)),spectrum=str(H.subs(at).eigenvals()))
if __name__=='__main__':print(test())
