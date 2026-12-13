"""Curvature from a matter spectral determinant: continuum harmonic-metric comparator."""
import numpy as np, sympy as sp, json
from pathlib import Path
from fractions import Fraction as F
# Metric g=diag(1-u,1+u,1-u²), u=a cos z, on (2pi)^3.
# Densitized inverse Q=diag(1+u,1-u,1), measure mu=1-u².
# Fourier x,y and conjugate by sqrt(mu), L=L0+a V1+a² V2:
# V1=(kx²-ky²)cos z, V2={cos² z,L0}/2.
# Trace expansion coefficient K2/K0 from Duhamel, exact infinite sums (truncated numerically).
rows=[]
z=np.arange(-512,513,dtype=float)
for t in [.2,.1,.05,.02,.01,.005,.002,.001]:
 e=np.exp(-t*z*z);Z=e.sum();Z2=(z*z)@e;Z4=z**4@e
 # difference of exponentials via stable expm1, denominator odd nonzero.
 delta=2*z+1
 D=np.sum((e-np.exp(-t*(z+1)**2))/delta)
 v2=-3*t*Z2/(2*Z)
 v1=t/4*(2*Z4*Z-2*Z2**2)/Z**2*D/Z
 ratio=v1+v2
 rows.append(dict(t=t,K2_over_K0=float(ratio),volume_subtracted_curvature_coefficient=float((ratio+.5)/t)))
assert abs(rows[-1]['volume_subtracted_curvature_coefficient']+1/24)<1e-5
# Direct finite Fourier determinant check, second derivative at a=0.
from scipy.linalg import eigvalsh
n=12;z0=np.arange(-n,n+1);I=np.eye(len(z0));C=(np.eye(len(z0),k=1)+np.eye(len(z0),k=-1))/2
# Compare finite matrix second Taylor coefficient to spectral perturbation sum.
direct=[]
for x,y,t in [(2,0,.15),(3,1,.08),(1,1,.12)]:
 L0=np.diag(x*x+y*y+z0*z0);V1=(x*x-y*y)*C;V2=(C@C@L0+L0@C@C)/2
 l=L0.diagonal();ee=np.exp(-t*l)
 K2=-t*np.dot(ee,V2.diagonal())
 for i in range(len(l)):
  for j in range(len(l)):
   if V1[i,j]==0:continue
   d=l[j]-l[i];q=(ee[i]-ee[j])/d if d else t*ee[i]
   K2+=t/2*V1[i,j]**2*q
 def tr(a):return np.exp(-t*eigvalsh(L0+a*V1+a*a*V2)).sum()
 eps=1e-3;est=(tr(eps)+tr(-eps)-2*tr(0))/(2*eps**2)
 assert abs(est-K2)<2e-5
 direct.append(dict(kx=x,ky=y,t=t,perturbative=float(K2),finite_difference=float(est)))
# Standard 4D proper-time a1 coefficients in units of one real minimally coupled scalar.
# signed trace a0 weights boson+ fermion-, massless vector after ghost subtraction 2.
xi=sp.symbols('xi')
Ns=288;Nw=172;Nv=28
S0=Ns-2*Nw+2*Nv;S1=Ns*(1-6*xi)+Nw-4*Nv
assert S0==0 and S1.subs(xi,0)==348 and S1.subs(xi,sp.Rational(1,6))==60
# W_E=-1/(16pi G) int sqrt(g)R, 1/G=S1 Lambda²/(12pi) in common sharp proper-time regulator.
out=dict(heat_trace_rows=rows,direct_finite_matrix_checks=direct,
 geometric_prediction='K2/K0=-1/2-t/24+O(t²); curvature from integrated density -a²/4',
 triality_species=dict(real_scalars=Ns,Weyl=Nw,massless_gauge_vectors=Nv),
 signed_a0=S0,induced_Einstein_coefficient_in_scalar_units=str(S1),
 minimal_scalar_coefficient=348,conformal_scalar_coefficient=60,
 inverse_Newton='(348-1728 xi) Lambda²/(12 pi) plus counterterm and thresholds',
 scope='Continuum heat-kernel comparator only, not native lattice UV determinant. Common covariant 4D metric, proper-time cutoff, massless free quadratic matter and gauge ghosts supplied. Quartic volume divergence cancels in matched SUSY species; does not predict physical cosmological constant or Newton constant, no dynamical lapse from microscopic stresses.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_induced_harmonic_curvature.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
