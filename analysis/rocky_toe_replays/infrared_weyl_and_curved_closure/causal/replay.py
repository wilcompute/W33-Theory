"""Exact relaxed stiffness and all-k positivity checks; stdlib only."""
from fractions import Fraction as Q
from math import sqrt
w=Q(-19,20); mu0=Q(19,20); X=Q(9,25); gap2=Q(1); g2=Q(3,10)
mu_rel=mu0-g2/(2*gap2)
assert mu_rel==Q(4,5)
channels={"T": (mu0, mu_rel, g2/2),
          "L": (w+4*mu0/3,w+4*mu_rel/3,2*g2/3)}
assert channels["L"]==(Q(19,60),Q(7,60),Q(1,5))
assert max(X,*(z[0] for z in channels.values()))==Q(19,20)
for pol,(bare,rel,b) in channels.items():
    assert gap2*(bare-rel)==b
    # Coefficients in z=k² of trace and determinant (omit zero determinant constant).
    assert min(gap2, bare+X, gap2*rel, bare*X)>0
    for z in map(Q, ("1/100000000","1/100","1","10000","100000000")):
        tr=gap2+(bare+X)*z
        det=z*(gap2*rel+bare*X*z)
        disc=tr*tr-4*det
        assert disc==((bare-X)*z-gap2)**2+4*b*z and disc>0
        hi=(float(tr)+sqrt(disc))/2
        lo=float(det)/hi
        assert 0<lo<hi
        print(pol,"k",sqrt(z),"omega",sqrt(lo),sqrt(hi))
    print(pol,"relaxed and principal speeds squared",rel,bare)
original=Q(2223,100)
budget=1-mu_rel
assert (original-mu_rel)/budget==Q(2143,20)
print("retarded front speed",sqrt(mu0),"original cancellation / causal budget",Q(2143,20))
