"""Check static vacuum residual with independent harmonic jets and finite differences."""
import sympy as s,numpy as np,json
from pathlib import Path
def verify():
    u=s.Symbol('u',positive=True)
    p=1+u
    N=(1-u)/p
    x,y,z=s.symbols('x y z')
    g=s.Matrix([x,y,z])
    a,b,c,d,e=s.symbols('a b c d e')
    H=s.Matrix([[a,b,c],[b,d,e],[c,e,-a-d]])
    # h=exp(2f) delta. Differential operators on scalar functions of u.
    def grad(F):return s.diff(F,u)*g
    def hess(F):return s.diff(F,u)*H+s.diff(F,u,2)*g*g.T
    f=2*s.log(p)
    I=s.eye(3)
    Ric=-hess(f)+grad(f)*grad(f).T-I*(s.trace(hess(f))+grad(f).dot(grad(f)))
    def cov(F):
        return hess(F)-grad(f)*grad(F).T-grad(F)*grad(f).T+I*grad(f).dot(grad(F))
    R=N*Ric-cov(N)
    tf=lambda M:M-I*s.trace(M)/3
    assert s.simplify(s.trace(Ric))==s.simplify(s.trace(cov(N)))==0
    assert (R+u**4/p**2*tf(hess(u**-2))).applyfunc(s.factor)==s.zeros(3)
    # Equal sources at (+/-1,0,0), strength 1/8 each. Midpoint.
    mid=R.subs({u:s.Rational(1,4),a:s.Rational(1,2),b:0,c:0,d:-s.Rational(1,4),e:0,x:0,y:0,z:0})
    assert mid==s.diag(4,-2,-2)/25
    assert s.simplify(N/p**2-N*(1+N)**2/4)==0
    return [str(t) for t in mid.diagonal()]

def refine():
    A=np.eye(3)
    point=np.array([1.5,.75,.5])
    out=[]
    for sources in [[np.zeros(3)],[A[0],-A[0]]]:
        def potential(x):return sum(.125/np.linalg.norm(x-v) for v in sources)
        errors=[]
        for h in 2.**-np.arange(3,10):
            u=potential(point)
            g=np.array([(potential(point+h*i)-potential(point-h*i))/(2*h) for i in A])
            H=np.array([[(potential(point+h*(i+j))+potential(point-h*(i+j))-potential(point+h*(i-j))-potential(point-h*(i-j)))/(4*h*h) for i in A] for j in A])
            R=(2*u*H-6*np.outer(g,g)+2*(g@g)*A)/(1+u)**2
            errors.append([float(h),float(abs(H.trace())),float(np.linalg.norm(R))])
        out.append(errors)
    assert out[0][-1][2]<out[0][0][2]/3500 and out[1][-1][2]>.001
    return out
if __name__=='__main__':
    data=dict(midpoint=verify(),refinement=refine())
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
