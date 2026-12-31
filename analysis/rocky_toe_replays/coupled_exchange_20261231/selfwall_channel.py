"""Operational channel no-go for the density-dependent parallel mean-field wall."""
import numpy as np,json,sympy as sp
from math import sqrt
I=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
ket0=np.array([1.,0]);ket1=np.array([0.,1]);plus=(ket0+ket1)/sqrt(2);minus=(ket0-ket1)/sqrt(2)
def rho(v):return np.outer(v,v.conj())
def f(v,g):
 z=abs(v[0])**2-abs(v[1])**2;s=g*z;c=sqrt(1-s*s)
 return np.array([[c,-s],[s,c]])@v
def dist(a,b):return sum(abs(np.linalg.eigvalsh(a-b)))/2
cases=[]
for g in [.05,.1,.25,.5,1/sqrt(2),.9,.99]:
 v=[f(x,g) for x in (ket0,ket1,plus,minus)]
 zavg=(rho(v[0])+rho(v[1]))/2;xavg=(rho(v[2])+rho(v[3]))/2
 delta=dist(zavg,xavg);expect=g*sqrt(1-g*g)
 assert abs(delta-expect)<2e-15
 # ensemble average X gap =2cg
 assert abs(np.trace(X@zavg)-2*expect)<2e-15
 cases.append(dict(g=g,ensemble_trace_distance=float(delta),worst_case_channel_error_lower=2*expect/3))
# at g=1/sqrt2: optimal CPTP measure/reprepare maps +X -> +X, -X -> (I-X/3)/2.
# (1/3) + (2/3)*x affine, plus state preserved, minus state set to -1/3.
def opt_channel(r):
 xp=np.trace(X@r).real
 return (I+(1/3+2*xp/3)*X)/2
errs=[dist(opt_channel(rho(v)),rho(f(v,1/sqrt(2)))) for v in (ket0,ket1,plus,minus)]
assert max(errs)<1/3+1e-15 and min(errs)<1e-15
# For any pure Bloch (±sqrt(1-z²),0,z), averaged output X=2g z² sqrt(1-g² z²).
r=[]
for g in [.15,.5,1/sqrt(2),.95]:
 for z in np.linspace(-1,1,101):
  a=np.array([sqrt((1+z)/2),sqrt((1-z)/2)])
  b=a*np.array([1,-1])
  val=(np.trace(X@rho(f(a,g)))+np.trace(X@rho(f(b,g))))/2
  want=2*g*z*z*sqrt(1-g*g*z*z)
  r.append(abs(val-want));assert abs(val-want)<2e-15
# Polynomial non-square: (2g z² sqrt(1-g²z²))² has simple roots at ±1/g for g!=0.
g,z=sp.symbols('g z',positive=True)
p=4*g*g*z**4*(1-g*g*z*z)
assert sp.simplify(p.subs(z,1/g))==0 and sp.simplify(sp.diff(p,z).subs(z,1/g))!=0
print(json.dumps(dict(cases=cases,sharp_four_state_g=1/sqrt(2),optimal_four_state_trace_errors=errs,exact_optimal_error=1/3,pure_state_average_controls=len(r),max_average_residual=float(max(r)),finite_copy_polynomial_obstruction=True),indent=2))
