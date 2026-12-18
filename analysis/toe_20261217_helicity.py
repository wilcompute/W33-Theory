"""Proportional helicity tests and dynamical tensor/vector sign test."""
import numpy as np
import json
from pathlib import Path
from scipy.optimize import brentq
from scipy.linalg import eigh
import sympy as s

def run():
    r,u=s.symbols('r u',positive=True)
    C=4+18*u-9*u*u
    A=3-2*r
    B=3-2*u
    a=12*r*A+A/r-12*(1-r)/r/C
    b=4*r*r+9*r*r*u*B
    det=a*b-9*r*u*B*A
    cert=4*r+9*u*(-3+3*u+5*r-4*r*u)+3*r*r*A*C*(4+9*u*B)
    assert s.factor(det-4*r*cert/C)==0
    # Pair e2(I-S) on diagonal traceless spatial shear
    x,n,t=s.symbols('x n t',positive=True)
    S=s.diag(n,x*s.exp(t),x*s.exp(-t),x)
    k=s.eye(4)-S
    V=(s.trace(k)**2-s.trace(k*k))/2
    assert s.simplify(V.diff(t,2).subs(t,0)+2*x*(3-n-x))==0
    # ADM relative shift h in units a_i/l_i. Two other roots are x.
    h=s.symbols('h')
    tr=s.sqrt((n+x)**2-x*x*h*h)
    shift=6-3*(tr+2*x)+n*x+2*x*tr+x*x
    assert s.simplify(shift.diff(h,2).subs(h,0)-x*x*(3-2*x)/(n+x))==0
    F=r-1+r**3*(1-u)*C/u
    Y=12*r*r*(1-u)/u
    D=Y+36*(1-r)*(2-r)
    du=lambda e:e.diff(u)-e.diff(r)*F.diff(u)/F.diff(r)
    fn=s.lambdify([r,u],[Y,D,-3*D*du(r)/du(D),-3*D*du(r*u)/du(D)])
    def evaluate(U,f=1.):
        R=brentq(lambda v:v-1+v**3*(1-U)*(4/U+9*(2-U)),0,1,xtol=1e-15)
        y,d,dr,ds=fn(R,U)
        l=R+f*dr
        m=R*U+f*ds
        n=np.array([l,m/l])
        X=np.array([R,U])
        coeff=3-X-n
        speedsq=np.array([1.,(l/R)**2])*coeff*(n+X)/(2*X*(3-2*X))
        E=np.array([[1,-1,0],[0,1,-1]])
        K=E.T@np.diag(np.array([12,108*R**4])*X*(3-2*X))@E
        N=np.diag([1,12*R**2,27*(R*U)**2])
        mass,vec=eigh(K,N)
        assert mass[1]>y and abs(mass[0])<1e-7
        return dict(u=U,r=R,y=y,D=d,ratios=n.tolist(),tensor=coeff.tolist(),
                    vector_c2_anchor=speedsq.tolist(),proportional_m2=mass[1:].tolist(),
                    anchor_weights=(vec[0]**2).tolist())
    grid=np.geomspace(1,1e-9,501)
    rows=[evaluate(v) for v in grid]
    def crossings(i,f):
        def val(v):return evaluate(v,f)['tensor'][i]
        ans=[]
        vals=[val(v) for v in grid]
        for j in range(len(grid)-1):
            if vals[j]*vals[j+1]<0:
                ans.append(evaluate(brentq(val,grid[j+1],grid[j]),f)['D'])
        return ans
    bounds={str(f):[crossings(i,f) for i in range(2)] for f in (0,.5,1,4/3)}
    print(bounds)
    return dict(extrema={str(f):[[float(min(v)),float(max(v))] for v in np.array([evaluate(u,f)["vector_c2_anchor"] for u in grid]).T] for f in (0,.5,1,4/3)},scan=rows[::5],crossings=bounds)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
