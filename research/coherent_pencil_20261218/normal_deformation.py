"""Edge metric reconstruction, off-shell normal bracket and coupling tests."""
import sympy as s,json
from itertools import combinations,product
from math import factorial

def matrix(v):
    a,b,c,d,e,f=v
    return s.Matrix([[a,d,e],[d,b,f],[e,f,c]])
def six(A):return s.Matrix([A[i,j] for i,j in pairs])
pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def main():
    I=s.eye(3)
    p=s.symbols('p:6')
    P=matrix(p)
    tetra=[s.Matrix(v) for v in product((-1,1),repeat=3) if s.prod(v)==1]
    W=[(u-v)/2 for u,v in combinations(tetra,2)]
    L=s.Matrix([(w.T*P*w)[0] for w in W]).jacobian(p)
    assert L.det()!=0
    # Canonical momenta in packed coordinates have factors of two off diagonal.
    packed=s.diag(1,1,1,2,2,2)*s.Matrix(p)
    pi=L.inv().T*packed
    assert L.T*pi==packed
    # Work in Riemann normal coordinates at an arbitrary point.
    # A = dT/dP - tr(dT/dP) I. Closure with unit speed requires dA=2 dP.
    a,b,c,d,e,f,g,k,l=s.symbols('a b c d e f g k l')
    t=s.trace(P)
    u=s.trace(P**2)
    v=s.trace(P**3)
    T=a*u+b*t*t+c*v+d*t*u+e*t**3+f*t**4+g*u*u+k*t*t*u+l*t*v
    V=matrix([s.diff(T,x)/(1 if i==j else 2) for x,(i,j) in zip(p,pairs)])
    A=V-s.trace(V)*I
    residual=six(A).jacobian(p)-2*s.eye(6)
    eqs=set()
    for x in residual:eqs.update(s.Poly(x,*p).coeffs())
    coeffs=(a,b,c,d,e,f,g,k,l)
    sol=s.solve(list(eqs),coeffs,dict=True)
    assert sol==[dict(zip(coeffs,[1,-s.Rational(1,2)]+[0]*7))]
    R,z=s.symbols('R z')
    B=s.diff(R+z*R**2,R)
    # R dependent potential multiplies momentum gradient and adds a curvature gradient.
    assert s.solve(s.diff(B,R),z)==[0]
    # Nonlinear scalar h(p,y), y=|grad phi|^2/2,
    # tests the identity h_p h_y=p. DBI satisfies it but has a variable sound speed.
    w,y,m=s.symbols('w y m',positive=True)
    h=s.sqrt((1+w*w)*(1+2*y))-1
    assert s.simplify(s.diff(h,w)*s.diff(h,y)-w)==0
    cs=s.simplify((s.diff(h,y)*s.diff(h,w,2)).subs(y,0))
    assert s.simplify(cs-1/(1+w*w))==0
    print(json.dumps(dict(edge_matrix=L.tolist(),det=int(L.det()),inverse=L.inv().tolist(),
        momentum_solution={str(x):str(sol[0][x]) for x in coeffs},
        scalar_counterexample_squared_speed=str(cs)),default=str))
if __name__=='__main__':main()
