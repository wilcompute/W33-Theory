"""Heat-response derivatives and a check with a spin-dependent Wilson loop."""
import json
from pathlib import Path
import sympy as s

def run():
    t,x,y,z=s.symbols('t x y z', positive=True)
    H=s.Matrix([[0,z,y],[z,0,x],[y,x,0]])
    S=x*x+y*y+z*z
    Q=x*x*y*y+x*x*z*z+y*y*z*z
    assert s.expand((t*s.eye(3)+H**2).det()-t*(t+S)**2-4*(x*y*z)**2)==0
    assert s.expand((H**4).trace()+8*(x**4+y**4+z**4)-10*S**2+16*Q)==0
    Pi=1152/((t+1)**2*(t+9))
    # Direct angular second derivative of the heat trace at the axis
    u=s.symbols('u',positive=True)
    K=18*u*(s.exp(-9*u)-s.exp(-u))+144*u**2*s.exp(-u)
    assert s.simplify(s.integrate(s.exp(-t*u)*K/u,(u,0,s.oo))-Pi)==0
    values=[s.simplify(s.integrate(s.apart(t**k*Pi,t),(t,0,s.oo))) for k in (1,0)]
    A,B=values
    assert s.simplify(A-162*s.log(9)+144)==0
    assert s.simplify(B-144+18*s.log(9))==0
    X=s.Matrix([[0,1],[1,0]])
    Y=s.Matrix([[0,-s.I],[s.I,0]])
    Z=s.diag(1,-1)
    I=s.eye(4)
    gamma=[s.kronecker_product(X,a) for a in (X,Y,Z)]+[s.kronecker_product(Z,s.eye(2))]
    def det(w):
        D=s.eye(16)
        for i,(g,h) in enumerate([(gamma[0],1),(gamma[1],1),(-gamma[0],1),(-gamma[1],w)]):
            j=(i+1)%4
            D[4*i:4*i+4,4*j:4*j+4]=-t*h*(I-g)
            D[4*j:4*j+4,4*i:4*i+4]=-t/h*(I+g)
        return s.factor(D.det(method='domain-ge'))
    for a in gamma:
        for b in gamma:
            if a!=b:
                assert s.simplify(((I-a)*(I-b)*(I+a)*(I+b)).trace())==-8
    for w in (s.Integer(1),s.I,s.Integer(-1),(3+4*s.I)/5):
        # nonbacktracking circuits are powers of a single winding
        assert s.expand(det(w)-(1+8*s.re(w)*t**4+16*t**8)**2)==0
    return dict(vacuum='162 log(9) - 144',curvature='-(144 - 18 log(9))/12',
                gauge='128/6',angular=[float(A),float(-B/12),float(Pi.subs(t,0)/6)],
                plaquette_trace=-8,flux_checks=4,quartic='10 S^2 - 16 Q')

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
