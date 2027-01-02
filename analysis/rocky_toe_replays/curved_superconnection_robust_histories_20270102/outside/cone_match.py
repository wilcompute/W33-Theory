"""Compare exact dimer velocity to the generated leading microscopic spin-S cone.
A compatibility/falsification test between two supplied models; not a finite-S photon theorem.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import json,math
C=math.sqrt(10)*48/49
def slope(t,K=1.):return t**3/(K*K+t*t)
def root(a,t):
    # Stable low-root evaluation avoids cancellation in the high-energy eigenproblem.
    E=t**3*a/(1+t*t)
    for _ in range(12): E=t**3*a/(1+t*t+t*a*E-E*E)
    assert abs(E-np.linalg.eigvalsh(np.array([[0.,t,0.],[t,0.,1.],[0.,1.,t*a]]))[1])<1e-12
    return E
def check(S,p):
    t=S**(-p)
    gauge_scale=S*S*t**3
    c_g=C*gauge_scale
    c_f=2*slope(t)
    # Exact derivative t^3/(1+t²) times supplied target slope two.
    # Use implicit polynomial derivative at a=0; finite difference control.
    # Exact gap at a=1 for stiffness comparison (distinct from zero-mode derivative).
    eps=root(1.,t)
    # solve for alternative matter hopping matching the leading gauge cone
    tm=brentq(lambda x:2*slope(x)-c_g,0.,max(1.,2*c_g),xtol=1e-14,rtol=1e-14)
    target_scale=(C/2)**(1/3)*S**(2/3)
    eps_match=root(1.,tm)
    assert abs(c_g/c_f-(C/2)*S*S*(1+t*t))<1e-8*c_g/c_f
    assert abs(2*slope(tm)-c_g)<1e-12
    # superconnection curvature amplitude F=κ g; compare ||F||/sqrt(2 eps).
    # choose κ=1 dimensionless to isolate primitive scale ratio.
    g=gauge_scale
    R=g/math.sqrt(2*eps);Rmatch=g/math.sqrt(2*eps_match)
    return dict(S=S,p=p,t=t,gauge_leading_speed=c_g,matter_exact_speed=c_f,ratio=c_g/c_f,
        matching_matter_hop=tm,hop_ratio=tm/t,leading_ratio=target_scale,matching_relative_error=float(abs(2*slope(tm)/c_g-1)),
        gap_same=float(eps),gap_matched=float(eps_match),
        correction_norm_same=R,correction_energy_over_g_same=R*R/g,
        correction_norm_matched=Rmatch,correction_energy_over_g_matched=Rmatch*Rmatch/g)
def main():
    rows=[check(S,p)for S in (7,14,28,56,112,224,448,896)for p in (1.4,1.5,1.7,1.9)]
    out=dict(rows=rows,gauge_velocity_coefficient=C,matter_target_slope=2,
      scope='Leading controlled gauge sequential-limit velocity vs exact static dimer slope on a common supplied lattice. No interacting common-cone proof.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('cases',len(rows),'largest',rows[-1])
if __name__=='__main__':main()
