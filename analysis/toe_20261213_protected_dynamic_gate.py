"""Exact three-state reduction of protected interblock gates; pulse dynamics and BCC logical hopping."""
import numpy as np,json
from pathlib import Path
from scipy.integrate import solve_ivp,quad
from scipy.linalg import eigh
from fractions import Fraction as F
# P S1 P=P S2 P=I/8; P S1S2 P=D; commuting involutions.
# On full collective singlet, one block singlet implies both, H0=2Delta(I-P).
# Compressed spectral projectors of V=S1+S2 are polynomials in D.
ds=[F(0),F(1),F(1,8),F(1,27),F(1,28)]
def weights(d):return [(F(5,4)+d)/4,(1-d)/2,(F(3,4)+d)/4]
for d in ds:
 p=weights(d);assert sum(p)==1 and 2*(p[0]-p[2])==F(1,4)
 assert 4*(p[0]+p[2])==2+2*d
 # Exact second-order coefficient for penalty2.
 assert -(4*(p[0]+p[2])-F(1,16))/2==-F(31,32)-d
def sector(d):
 p=np.array(weights(d),float);keep=p>0;p=p[keep];v=np.sqrt(p)
 return v,2*(np.eye(len(v))-np.outer(v,v)),np.diag(np.array([2,0,-2])[keep])
def eig(d,j):
 v,H0,V=sector(d);return eigh(H0+j*V)
def evolve(d,j,t,ramp=0):
 v,H0,V=sector(d);ee,uu=eigh(H0+j*V)
 def evolve_const(v):return uu@(np.exp(-1j*t*ee)*(uu.T@v))
 if not ramp:return np.vdot(v,evolve_const(v))
 def H(t,rev):
  x=np.sin(np.pi*t/(2*ramp))**2
  return H0+j*(1-x if rev else x)*V
 def step(v,rev):return solve_ivp(lambda t,y:-1j*H(t,rev)@y,(0,ramp),v.astype(complex),rtol=1e-11,atol=1e-12).y[:,-1]
 return np.vdot(v,step(evolve_const(step(v,False)),True))
rows=[]
for j in [.1,.05,.02,.01,.005]:
 t2=8*np.pi/(9*j*j)
 e={d:float(eig(d,j)[0][0]) for d in ds}
 rate=e[F(1)]+e[F(1,8)]-2*e[F(0)]
 tc=np.pi/abs(rate)
 amp={d:evolve(d,j,t2) for d in ds}
 d0,d1,d8=F(0),F(1),F(1,8)
 def metrics(a):
  phase=np.angle(a[d1]*a[d8]/a[d0]**2)
  return dict(max_leakage=float(max(1-abs(z)**2 for z in a.values())),controlled_phase_error=float(abs(np.angle(np.exp(1j*(phase-np.pi))))))
 const=metrics(amp);cal=metrics({d:evolve(d,j,tc) for d in ds})
 # smooth ramps with phase-calibrated plateau from adiabatic eigenvalue.
 ramp=40.
 def rate_at(x):
  return eig(d1,x)[0][0]+eig(d8,x)[0][0]-2*eig(d0,x)[0][0]
 integ=quad(lambda x:rate_at(j*np.sin(np.pi*x/(2*ramp))**2),0,ramp,epsabs=1e-12)[0]
 plateau=(-np.pi-2*integ)/rate
 assert plateau>0
 ad=metrics({d:evolve(d,j,plateau,ramp) for d in ds})
 rows.append(dict(J_over_Delta=j,exact_rate=rate,leading_rate=-9*j*j/8,
 square_pulse_leading_time=t2,square_pulse_leading=const,square_pulse_calibrated_time=tc,
 square_pulse_calibrated=cal,ramp_duration=ramp,calibrated_plateau=plateau,smooth_pulse=ad))
assert all(r['smooth_pulse']['max_leakage']<1e-6 for r in rows)
assert all(r['smooth_pulse']['controlled_phase_error']<1e-3 for r in rows)
# One excitation hopping on the BCC quotient from synthesized XY exchange.
# Nearest-neighbor directions (±1,±1,±1), hopping coefficient t.
# E(k)=8t cos kx cos ky cos kz, lowest band near its minimum is quadratic.
rng=np.random.default_rng(317)
for _ in range(100):
 k=rng.normal(size=3)
 assert abs(sum(np.exp(1j*np.dot(k,s)) for s in __import__('itertools').product([-1,1],repeat=3))-8*np.prod(np.cos(k)))<1e-12
out=dict(sector_weights={str(d):list(map(str,weights(d))) for d in ds},total_reachable_dimension=47,
 microscopic_reduction='2 Delta (I-vv^T)+J diag(2,0,-2) on each logical eigenline; at d=1 two states, others three',
 dynamics=rows,logical_BCC_hopping_dispersion='8 t cos(kx)cos(ky)cos(kz)',logical_BCC_band_edge='quadratic, not Weyl',
 scope='Exact ideal microscopic two-block Hamiltonian in reachable invariant subspace (assuming supplied singlet penalties and swaps), numerical smooth-pulse dynamics. No hardware noise or full fault tolerance. XY hopping is a supplied synthesized control comparator, not autonomous relativistic propagation.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_protected_dynamic_gate.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
