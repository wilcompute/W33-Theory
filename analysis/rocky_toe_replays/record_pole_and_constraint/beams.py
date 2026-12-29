"""Multiple propagation speeds. Check local completion and infer coefficients from exterior data."""
import json
import numpy as np
import sympy as sp
from causal_fit import data

def identities():
    a,b,c,d,e,f,x,v=sp.symbols('a b c d e f x v')
    M=sp.Matrix([[d,f,x*b],[f,e,x*c],[x*b,x*c,x*x*a]])
    J=sp.Matrix([b,c,x*a])
    S=d+e
    tt=(d-e)**2/2+2*f*f
    C=a*S-2*(b*b+c*c)+(v**2-x**2)*a*a/2
    R=(v**2*a-M.trace())**2
    T=(M*M).trace()-2*v**2*J.dot(J)+v**4*a*a-R/2
    assert sp.expand(T-tt-(v*v-x*x)*C)==0
    assert sp.expand(R-S*S-(v*v-x*x)*(-2*a*S+(v*v-x*x)*a*a))==0
    ray={x:0,a:1,b:1,c:0,d:1,e:0,f:0}
    for P,k in [(T,sp.Rational(1,2)),(R,1)]:
        assert sp.simplify(P.subs(ray)/v**2-k*(v-1/v)**2)==0
    # Polarize with a stationary unit dust source after speed matching.
    beta=sp.Symbol('beta',nonnegative=True)
    N=(T+beta*R).subs({x:0,v:1})
    dust={a:1,b:0,c:0,d:0,e:0,f:0}
    cross=(N.subs({**ray,a:2})-N.subs(ray)-N.subs(dust))/2
    assert cross==1 and sp.solve(cross-2*N.subs(dust),beta)==[0]

def test(poles):
    # rows are (tensor weight, scalar weight, speed)
    def mix(m,n=20,dt=.32):
        arrays=[data(m,n,dt,s,v,t) for t,s,v in poles]
        return np.column_stack([arrays[0][:,:4],sum(r[:,4] for r in arrays)])
    B=np.vstack([mix(m) for m in ([1,0,0],[1,1,0])])
    c=np.linalg.lstsq(B[:,:4],-B[:,4],rcond=None)[0]
    target=sum(np.array([t-2*s,-2*t,(t/2+s)*v*v,-t/2-s]) for t,s,v in poles)
    H=mix([.7,-.4,1.2],28,.29)
    tail=max(abs(H[:,:4]@c+H[:,4]))
    forward=sum((t/2+s)/v**2 for t,s,v in poles)+sum(c[:3])
    defect=sum((t/2+s)*(v-1/v)**2 for t,s,v in poles)
    assert abs(forward-defect)<1e-10 and tail<1e-10 and np.allclose(c,target)
    return dict(poles=poles,fit=c.tolist(),parallel=forward,tail=tail,light_dust_ratio=(c[0]/2+c[2])/c[2])
if __name__=='__main__':
    identities()
    print(json.dumps([test(p) for p in [[(1,0,1)],[(1,.25,1)],[(.5,0,.8),(.5,0,1.25),(0,.25,.9)],
        [(1,0,.8),(0,-.5,1.25)]]],indent=2))
