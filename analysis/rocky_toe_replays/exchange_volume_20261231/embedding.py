"""Fixed outer boundary, variable interior length. Cosmological source test."""
from math import sqrt,acos,pi
from scipy.optimize import brentq
import json

def measure(kind,L):
    if kind=='14':
        m=4
        flat=sqrt(3/8)
        radius=lambda x:1-1/(4*x*x)
        volume=lambda x:sqrt((x*x-1/3)/3)
        dv=lambda x:x/(3*volume(x))
    else:
        m=1
        flat=sqrt(8/3)
        radius=lambda x:1-x*x/4
        volume=lambda x:x*sqrt(3-x*x)/4
        dv=lambda x:(3-2*x*x)/(4*sqrt(3-x*x))
    deficit=lambda x:2*pi-3*acos(1-1/(2*radius(x)))
    assert abs(deficit(flat))<1e-12
    v0=(1 if kind=='14' else 2)*sqrt(2)/12
    assert abs(volume(flat)-v0)<1e-12
    residual=lambda x:m*deficit(x)-L*dv(x)
    root=brentq(residual,flat-.01,flat+.01,xtol=1e-14)
    assert abs(residual(root))<1e-10
    return dict(length=root,delta_volume=volume(root)-v0,deficit=deficit(root))

if __name__=='__main__':
    rows={L:{k:measure(k,L) for k in ['14','23']} for L in [-.01,0,.01]}
    assert rows[.01]['14']['delta_volume']>0>rows[.01]['23']['delta_volume']
    print(json.dumps(rows,indent=2))
