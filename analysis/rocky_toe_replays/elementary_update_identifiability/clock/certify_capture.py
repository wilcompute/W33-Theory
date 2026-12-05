"""Interval certificate of capture with supplied rational-amplitude packets."""
import json
from mpmath import iv
iv.dps=45
L=64
PACKETS=[(8, 171, 4, [(72706884, 0), (0, 15887702), (-49070361, 0), (0, -26819001), (19336588, 0), (0, 26797892), (-2047740, 0), (0, -15424235)]), (12, 1127, 25, [(72659720, 0), (0, -975963), (-57149261, 0), (0, -1444482), (33668906, 0), (0, 6044294), (-12878959, 0), (0, -8323302), (1707018, 0), (0, 6152592), (713779, 0), (0, -2221847)])]
def certify(s, tn, td, weights):
    n=L+2*s-1
    p=iv.pi
    t=iv.mpf(tn)/td
    ks=[p*j/(n+1) for j in range(1,n+1)]
    total=iv.mpf(0)
    for x in range(n-s+1,n+1):
        amp=iv.mpc(0)
        for k in ks:
            coeff=sum(iv.sin(y*k)*iv.mpc(*ab) for y,ab in enumerate(weights,1))
            phase=2*iv.cos(k)*t
            amp+=iv.sin(x*k)*iv.mpc(iv.cos(phase),-iv.sin(phase))*coeff
        amp*=iv.mpf(2)/(n+1)
        total+=amp.real**2+amp.imag**2
    total/=sum(a*a+b*b for a,b in weights)
    low=iv.mpf("0.9965" if s==8 else "0.99998")
    assert total.a>low
    return dict(L=L,site_count=n,lead_width=s,JT=[tn,td],weights=weights,
                capture_interval=str(total),certified_probability_gt=str(low))

if __name__=="__main__":print(json.dumps([certify(*p) for p in PACKETS],indent=2))
