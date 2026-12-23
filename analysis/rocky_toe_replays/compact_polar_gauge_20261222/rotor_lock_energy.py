"""Nonperturbative compact rotor locking: finite coupling bounds on integer flux sector."""
import math,json
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh_tridiagonal
N=27360;E=85050
# Exact rational lower gap for original q2 rank4 star via published gap polynomial.
r=7;z=F(17,100)
p=z**4-(r+9)*z**3+(8*r+21)*z*z-(15*r+9)*z+2*r+4
assert p>0 and 4*z**3+2*(8*r+21)*z-(15*r+9)<0
# Attach cell centers and point vertices to old graph; averaging norm <=1/15,
# min anchor degree15, hence gap >= 0.17/(1+2/15) =0.15
lam=F(3,20);assert F(17,100)/(1+F(2,15))==lam
var=1/3-2/math.pi**2;ec=E/N
rows=[]
for K in [1,10,100,1000,10000,1000000]:
 # U=1. Single-site cosine bump supported |theta|<=a.
 a=min(math.pi,(math.pi**2/(8*K*ec*var))**.25)
 etrial=math.pi**2/(8*a*a)+K*ec*var*a*a
 m2=max(0,1-2*etrial/(K*float(lam)))
 rows.append({'K_over_U':K,'a':a,'trial_energy_per_site_over_U':etrial,'M2_lower':m2,'charged_gap_lower_over_U':1/(2*N),'charged_gap_upper_over_U':(1/(2*N*m2) if m2 else None),'ratio_upper_to_ideal':(1/m2 if m2 else None),'insertion_weight_below_2ideal_lower':max(0,2-1/m2) if m2 else 0})
# Independent exact-sector Hamiltonian numeric two-rotor (one edge) benchmark.
# basis q1=n, q2=Q-n, phase locking cos difference transfers one integer flux.
bench=[]
for K in [0,.1,1,10,100,1000]:
 cut=160;n=np.arange(-cut,cut+1,dtype=float)
 e=[]
 for q in [0,1,2]:
  H=.5*(n*n+(q-n)**2)+K;off=np.full(len(n)-1,-K/2)
  e.append(float(eigh_tridiagonal(H,off,select='i',select_range=(0,0))[0][0]))
 assert e[1]-e[0]>=.25-1e-9 and e[2]-e[0]>=1-1e-9
 bench.append({'K_over_U':K,'Q1_gap':e[1]-e[0],'Q2_gap':e[2]-e[0]})
print(json.dumps({'fiber':{'vertices':N,'edges':E,'rigorous_L0_lower':str(lam)},'variational_finite_lock_bounds':rows,'two_rotor_ED':bench},indent=2))
