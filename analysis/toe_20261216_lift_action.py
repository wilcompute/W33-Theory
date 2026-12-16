"""Uniform tree-lift action, phase parity, projective curvature and cone checks."""
import sympy as s
from itertools import combinations,product
from pathlib import Path
import json,math

def lift(n,E):
    m=len(E)
    r=m-n+1
    B=s.Matrix([[int(i==a)-int(i==b) for a,b in E] for i in range(n-1)])
    T=[t for t in combinations(range(m),n-1) if B[:,list(t)].det()]
    C=[tuple(i for i in range(m) if i not in t) for t in T]
    gram=s.eye(m)-B.T*(B*B.T).inv()*B
    w=[sum(i in c for c in C) for i in range(m)]
    assert w==[len(T)*x for x in gram.diagonal()]
    D=sum((math.prod(i+1 for i in c) for c in C),0)
    assert D==len(T)*(s.eye(m)+gram*s.diag(*range(m))).det()
    # Ideal time pi/2 with odd integer couplings 1 or 3.
    counts={}
    for b in product([0,1],repeat=m):
        amp=sum((-1)**sum(b[i] for i in c) for c in C)
        counts[abs(amp)]=counts.get(abs(amp),0)+1
    assert counts[len(T)]==2
    return dict(trees=len(T),rank=r,phase_numerator_histogram=counts,
                weighted_sum=D,one_fast_edge_probability=str(1-gram[0,0]))

def cone():
    t,x,y,z=s.symbols('t x y z',real=True)
    X=s.Matrix([[t+z,x-s.I*y],[x+s.I*y,t-z]])
    assert s.expand(X.det())==t*t-x*x-y*y-z*z
    assert X*X.adjugate()==s.eye(2)*X.det() or (X*X.adjugate()-s.eye(2)*X.det()).applyfunc(s.expand)==s.zeros(2)
    q=s.symbols('q0:10')
    Q=s.Matrix(4,4,lambda i,j:q[sum(4-a for a in range(min(i,j)))+abs(i-j)])
    u,v=s.symbols('u v',real=True)
    a=s.Matrix([1+u*u+v*v,2*u,2*v,1-u*u-v*v])
    coeff=s.Poly((a.T*Q*a)[0],u,v).coeffs()
    A=s.linear_eq_to_matrix(coeff,q)[0]
    assert A.rank()==9
    h=s.symbols('h',positive=True)
    r=s.symbols('r',positive=True)
    g=r/(1+h)**2
    logg=s.log(g)
    K=s.simplify(-2*(s.diff(logg,h)+h*s.diff(logg,h,2))/g)
    assert K==4/r
    return dict(quadrics_dimension=10-A.rank(),curvature=str(K),
                nonshared_speeds_example=['1','2'])

if __name__=='__main__':
    E=list(combinations(range(4),2))
    result=dict(cone=cone(),tetrahedron=lift(4,E),tomotope=lift(4,E*2))
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
