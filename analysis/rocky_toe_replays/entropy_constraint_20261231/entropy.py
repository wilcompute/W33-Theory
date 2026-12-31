"""Count long and short excursions at fixed added tetrahedra."""
from math import log,pi,acos,lgamma,exp,sqrt
from scipy.optimize import brentq
import sympy as s
c=3-6*acos(1/3)/pi
def delta(r):return c-(6+2*r)/(10+2*r)
def ratio(d):return (10*(c-d)-6)/(2*(1-c+d))
def H(r):return sum(x*log(n/x) for x,n in ((r,4),(1-r,6)) if x>0)
def S(r):return H(r)/(10+2*r)
def slope(r):return (2*H(r)+(10+2*r)*log(1.5*r/(1-r)))/8
def second(r):return -(10+2*r)**3/(64*r*(1-r))
flat=ratio(0)
def test():
    r=s.Symbol('r',positive=True)
    a=s.Symbol('a')
    t=10+2*r
    h=r*s.log(4/r)+(1-r)*s.log(6/(1-r))
    d=a-(6+2*r)/t
    g=s.diff(h/t,r)/s.diff(d,r)
    assert s.simplify(s.diff(g,r)/s.diff(d,r)-second(r))==0
    peak=brentq(slope,1e-10,.9999)
    other=brentq(lambda r:S(r)-S(flat),0,peak)
    f1=slope(flat)
    f2=second(flat)
    results=[]
    for r0 in [0,other,peak,.25,flat,1]:
        results.append(dict(long=r0,deficit_per_tetra=delta(r0),nats_per_tetra=S(r0),
                       derivative=slope(r0) if 0<r0<1 else None))
    # Exact degeneracy fixed number of tetrahedra, not fixed number of steps.
    from math import comb
    finite=[]
    for V in [120,1200,12000,120000]:
        rows=[]
        for b in range((V//12+4)//5*5+1):
            if V<12*b or (V-12*b)%10:continue
            a=(V-12*b)//10
            n=a+b
            y=lgamma(n+1)-lgamma(a+1)-lgamma(b+1)+a*log(6)+b*log(4)
            if V<=1200:assert abs(y-log(comb(n,b)*6**a*4**b))<1e-9
            rows.append((y,delta(b/n)))
        best=max(rows)[0]
        w=[exp(y-best) for y,d in rows]
        mean=sum(p*d for p,(_,d) in zip(w,rows))/sum(w)
        var=sum(p*(d-mean)**2 for p,(_,d) in zip(w,rows))/sum(w)
        finite.append([V,mean,V*var])
    assert abs(finite[-1][-1]+1/second(peak))<1e-5
    # d=R a^2/(12 sqrt(2) pi) for regular tetrahedra of side a.
    b=1/(12*sqrt(2)*pi)
    return dict(branches=results,second_flat=f2,finite=finite,var_limit=-1/second(peak),
             norm_R2_coefficient=f2*b/(2*f1),metric_scalar_mass_squared=f1/(3*f2*b),
             calibrated_anomaly=f2/f1,root_ratio=slope(other)/f1)
if __name__=='__main__':print(test())
