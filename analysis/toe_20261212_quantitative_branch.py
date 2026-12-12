"""Conservative quantitative analytic fixed-point radius, rational audit.
Proof and norm conventions in accompanying report. Not numerical branch evaluation."""
from fractions import Fraction as F
from pathlib import Path
import json
def run(root):
 p=json.loads((root/'data/toe_20261212_rg_interval_results.json').read_text(encoding='utf-8-sig'))
 L=F(p['contraction_upper']);assert L<F(432,1000)
 gmin=-F(p['negative_scale_box_interval'][1]);assert gmin>F(467,10**7)
 # fixed bath gap 6.12; contour radius3, perturbation <=5/16
 r0=F(1,16);tau=F(1,128);v=r0+32*tau
 assert v<F(1,2)
 proj=v/(3-v);assert proj<F(1,5)
 Mbound=9/(3-v)/(1-proj);assert Mbound<100
 # vacuum-centered effective M analytic, even t, orders0,2 scalar.
 Ub=F(10**11);assert 200/tau**4<Ub
 r=F(1,10**20);tau1=F(1,10**12)
 uerr=Ub*r/(r0-r)+Ub*(tau1/tau)**2/(1-(tau1/tau)**2)
 amin=gmin-uerr/8;assert amin>F(4,10**5)
 # extraction coordinates: alpha norm<=1/8, beta<=41/120,
 # eta<=1, eps<=1/80; complement projector <=1000.
 Qbound=1+4096*F(1,8)+64*F(41,120)+72+304*F(1,80)
 assert Qbound<1000
 Fb=F(10**20);assert 1000*Ub/amin<Fb
 # Cauchy on ball r: derivatives on radius r/2, including
 # mixed second derivative via two complex directional variables.
 D1=F(10**42);D2=F(10**63)
 assert 4*Fb/r<D1 and 64*Fb/r**2<D2
 # F_t-F_0 has bound 2 Fb (t/tau1)^2, and same Cauchy derivative
 # scaling; D1 chosen with ample factor.
 rx=F(1,10**30);rz=F(1,10**78);t=F(1,10**70)
 Hrad=440*rx+rz;assert Hrad<r/4
 q=(t/tau1)**2
 # quartic derivative at z=0 from previous interval, away from z=0
 # use mixed Hessian bound. Complement F0 identically zero.
 xrow=L+440*D2*rz+440*D1*q+D1*(1+q)*rz/rx
 zrow=D1*q*(440*rx/rz+1)
 rate=max(xrow,zrow)
 residual=2*Fb*q/rz
 assert rate<F(1,2) and residual+rate<1
 return dict(t_bound=str(t),quartic_radius=str(rx),complement_operator_norm_radius=str(rz),
   normalized_scale_lower=str(amin),contraction_upper=float(rate),scaled_center_residual_upper=float(residual),
   contour_projector_bound=str(proj),effective_operator_bound=str(Mbound),
   scope='conditional quantitative local branch around exact prior fixed point; extremely conservative operator norm estimates, not computed finite-t shape')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
