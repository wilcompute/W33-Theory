"""Dimensionless induced-frame toy model with fixed integer tower content."""
import mpmath as m,json
from pathlib import Path
m.mp.dps=65
target=m.mpf('2.5186046135e-11')/m.mpf('2.435e27')**4
def W(t,p):
    return sum(m.exp(-j*t)*(1+j*t+((j*t)**2/3 if p==5 else 0))/j**p for j in range(1,5))
def V(x,r,s):
    a,b,c=x,x*r,x*s
    B=3*(W(a,5)-4*W(b,5)+4*W(c,5))/(16*m.pi**6)
    C=(m.zeta(3)+(W(a,3)+8*W(b,3)+4*W(c,3))/3)/(16*m.pi**4)
    return B/C**2
def stationary(x,r,s):
    return m.diff(lambda t:V(t,r,s),x)/target
def test(e):
    def solve(x,d):
        r=1+d/x
        s=1+(2*d-e)/x
        return V(x,r,s)/target-1,stationary(x,r,s)
    x,d=m.findroot(solve,(m.mpf(280)+m.log(e*10**5),m.log(2)+m.mpf('.005')))
    r,s=1+d/x,1+(2*d-e)/x
    curv=x*x*m.diff(lambda t:V(t,r,s),x,2)/target
    assert abs(stationary(x,r,s))<1e-40 and curv>0
    bar=m.findroot(lambda t:stationary(t,r,s),(x+1,x+2))
    assert bar>x and V(bar,r,s)>target
    sensitivity=s*m.diff(lambda q:V(x,r,q),s)/target
    return {k:m.nstr(v,35) for k,v in dict(x=x,r=r,s=s,curvature=curv,barrier_x=bar,height_ratio=V(bar,r,s)/target,elasticity=sensitivity,epsilon=e,ratio=V(x,r,s)/target).items()}
data=[test(m.mpf(e)) for e in ('1.5e-5','1.6e-5','1.7e-5')]
print(data[1])
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
