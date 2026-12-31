"""Parameter and ensemble identifiability of the proposed curvature response."""
from matter import labels
from entropy import S,slope,flat,c,delta,second
from math import log,exp,sqrt
from scipy.optimize import brentq
def test():
    threshold=(S(flat)-S(0))/delta(0)
    mu=log(2)/2
    def at(price):
        r=brentq(lambda r:slope(r)+price,1e-10,1-1e-10)
        subtract=S(flat)-price*c
        cost=lambda t:S(t)-price*(c-delta(t))-subtract
        root=brentq(cost,0,r) if cost(0)<0 else None
        return dict(price=price,flat_subtraction=subtract,maximum_r=r,
                    second_zero=delta(root) if root is not None else None,
                    linear=slope(flat)+price)
    assert at(0)['second_zero'] and at(mu)['second_zero'] is None
    # The reference path distribution with long-class probability p
    # is uniform within each class. Its entropy plus expected log prior is -KL.
    out=[]
    for p in [.25,flat,.9]:
        v=lambda r:S(r)+((1-r)*log((1-p)/6)+r*log(p/4))/(10+2*r)
        assert abs(v(p))<1e-14
        deriv=(v(p+1e-5)-v(p-1e-5))/(delta(p+1e-5)-delta(p-1e-5))
        assert abs(deriv)<1e-7
        out.append([p,v(flat),deriv])
    return dict(threshold=threshold,selected=[at(p) for p in [0,.1,mu]],KL_checks=out,
        G_over_a_tau=[1/(8*(slope(flat)+p)) for p in [0,.1,mu]],
        shift_sign_obstruction=second(flat))
if __name__=='__main__':print(test())
