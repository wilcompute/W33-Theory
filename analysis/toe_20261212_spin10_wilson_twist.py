"""Full exceptional 32-mode bath, 3D Wilson twist comparator.
No claim of spatial multi-cell thermodynamic chiral decoupling."""
import json
import numpy as np
from scipy.linalg import eigh_tridiagonal
from itertools import product
from fractions import Fraction as F
def run():
    beta,eps,eta=.921849807657362,.4614700373644869,-.15375712562714414
    q=np.arange(-8,9,2,dtype=float)
    a=np.sqrt((144-q[:-1]**2-10*q[:-1])*(144-q[1:]**2+10*q[1:]))
    e,U=eigh_tridiagonal(-144+beta*q*q,eps*a);E=e[0];g=U[:,0]
    norm=np.sqrt(np.arange(8,0,-1)/8)
    p,V=eigh_tridiagonal(-525/4+beta*(q[:-1]+.5)**2+.75*eta-E,eps*a[:-1]*norm[1:]/norm[:-1])
    w=abs(V.T@(norm*g[:-1]))**2
    assert abs(sum(w)-.5)<1e-12 and min(p)>6.12
    # PH + spin singlet: exactly G(z)=sum w [1/(z-p)+1/(z+p)]
    # Spin split mirror term -2 s.S; shift argument z+sigma*s.
    # Leading second-order target one-particle energy difference at
    # arbitrary fixed target occupation, H0 eigenstate.
    def G(z):return np.sum(w*(1/(z-p)+1/(z+p)))
    assert G(0)==0
    kappa=2*np.sum(w/p**2)
    rows=[]
    for direction in [(1,0,0),(1,1,0),(1,1,1)]:
        dr=np.array(direction)/np.linalg.norm(direction)
        for radius in (.001,.002,.004,.008,.016,.032):
            k=radius*dr;s=float(np.linalg.norm(np.sin(k)));t=float(sum(1-np.cos(k)))
            shift=float(-4*s*t*t*np.sum(w/(p*p-4*s*s)))
            assert abs(shift-t*t*G(2*s))<1e-13
            # norm-based finite microscopic low-band certificate
            # bath gap lowered by <=16*s (ground singlet unaffected);
            # free target bandwidth 32*s, interaction norm <=32*t.
            db=6.12-16*s;v=32*t;den=db-32*s-v
            assert den>0
            fesh=v*v/den
            rows.append(dict(direction=direction,k_norm=radius,s=s,Wilson_t=t,second_order_shift=shift,
                shift_over_k5=shift/radius**5,band_separation_lower=db-32*s-2*v,
                conservative_feshbach_bound=fesh,expected_limit=-float(kappa)/2))
    # Actual second-order spin dispersion is isotropic at leading k^5:
    # t~k²/2, s~|k|, shift=-kappa/2 |k|^5.
    assert max(abs(r['shift_over_k5']+kappa/2) for r in rows if r['k_norm']==.001)<1e-8
    return dict(ground_energy=float(E),odd_poles=p.tolist(),weights=w.tolist(),green_zero=float(G(0)),
        inverse_energy_moment=float(kappa),rows=rows,scope='one twisted 3D cell, 16 Weyl flavors with spin, exact 32-mode bath response and 64-mode Feshbach band separation bound, second-order dispersion not exact manybody spectrum; no multi-momentum local interactions')
if __name__=='__main__':print(json.dumps(run(),indent=2))
