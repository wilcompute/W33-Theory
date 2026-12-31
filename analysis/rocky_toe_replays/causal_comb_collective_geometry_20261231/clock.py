"""Reciprocal sector mixing: common Floquet cone, exact battery return, static locking comparator."""
import numpy as np, json,itertools as it,math
from scipy.linalg import expm
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
def U(a,k):return (np.cos(a)*I+1j*np.sin(a)*(np.cos(k)*X+np.sin(k)*Y))@(np.cos(a)*I+1j*np.sin(a)*X)
def h(a):return -np.sin(a)*(np.cos(a)*Y+np.sin(a)*Z)
def blocks(V):
 d=sum(v.shape[0] for v in V);R=np.zeros((d,d),complex);i=0
 for v in V:n=len(v);R[i:i+n,i:i+n]=v;i+=n
 return R
def cyc(r):
 C=np.zeros((r,r))
 for i in range(r):C[(i+1)%r,i]=1
 return C
cases=[];rng=np.random.default_rng(12031)
# Exact r-sector cyclic product spectra for arbitrary unitary blocks, slope average at common crossing.
for r in (2,3,4,7):
 for trial in range(12):
  angles=rng.uniform(.1,1.4,size=r);k=rng.uniform(-np.pi,np.pi)
  V=[U(a,k) for a in angles];W=np.kron(cyc(r),I)@blocks(V)
  power=np.linalg.matrix_power(W,r)
  assert np.max(abs(power-blocks([power[2*j:2*j+2,2*j:2*j+2] for j in range(r)])))<1e-12
  traces=[np.trace(power[2*j:2*j+2,2*j:2*j+2]) for j in range(r)]
  assert max(abs(t-traces[0]) for t in traces)<1e-12
  # similarity relation V_j P_j V_j† or next block P_(j+1)
  for j in range(r):
   l=(j+1)%r
   assert np.max(abs(V[j]@power[2*j:2*j+2,2*j:2*j+2]@V[j].conj().T-power[2*l:2*l+2,2*l:2*l+2]))<1e-12
  speed=np.linalg.norm(sum(h(a) for a in angles),2)/r
  dk=1e-5
  Wn=np.kron(cyc(r),I)@blocks([U(a,np.pi+dk) for a in angles]);Pn=np.linalg.matrix_power(Wn,r)[:2,:2]
  eig=np.linalg.eigvals(Pn); observed=max(abs(np.angle(x))/r/dk for x in eig)
  assert abs(observed-speed)<1e-5
  cases.append(dict(sectors=r,angles=angles.tolist(),bare_speeds=np.sin(angles).tolist(),common_speed=float(speed),numerical_speed=float(observed)))
a=np.arcsin(1/np.sqrt(5));b=np.pi/3
v=np.linalg.norm(h(a)+h(b),2)/2
exact=.5*np.sqrt(np.sin(a)**2+np.sin(b)**2+2*np.sin(a)*np.sin(b)*np.cos(a-b))
assert abs(v-exact)<1e-12
# Partial reciprocal mixer: projection onto ± tau_x gives same average generator for both.
partial=[]
for lam in (.001,.03,.3,.8,1.5):
 def W(k):return np.kron(expm(1j*lam*X),I)@blocks([U(a,k),U(b,k)])
 for dk in (1e-6,1e-4):
  ang=np.angle(np.linalg.eigvals(W(np.pi+dk)))
  slopes=[]
  for s in (-1,1):
   sel=sorted(ang,key=lambda x:abs(x-s*lam))[:2]
   slopes.extend([(q-s*lam)/dk for q in sel])
  if dk==1e-6:assert max(abs(abs(x)-v) for x in slopes)<5e-4
  partial.append(dict(mixing_angle=lam,dk=dk,slopes=slopes))
# Exact battery accounting, A gap a0, B gap phi*a0. Species+3-state battery.
# Logical source arbitrary species and sublattice with blank r=1; fixed swap returns blank after two updates.
phi=(1+np.sqrt(5))/2;delta=phi-1;Benergy=np.array([s*delta+r*delta for s,r in it.product(range(2),range(3))])
P=np.eye(6)
for r in (1,2):
 i=r;j=3+r-1
 P[[i,j],:]=P[[j,i],:]
assert np.array_equal(P@P,np.eye(6))
assert np.max(abs(P@np.diag(Benergy)-np.diag(Benergy)@P))<1e-15
emb=np.zeros((12,4))
emb[2:4,:2]=I;emb[8:10,2:]=I
energy=np.kron(np.diag(Benergy),I)
battery=[]
for k in np.linspace(-np.pi,np.pi,21):
 F=blocks([U(a,k)]*3+[U(b,k)]*3)
 W=np.kron(P,I)@F
 assert np.max(abs(W@energy-energy@W))<1e-14
 want=blocks([U(b,k)@U(a,k),U(a,k)@U(b,k)])
 assert np.max(abs(W@W@emb-emb@want))<1e-12
 state=rng.normal(size=4)+1j*rng.normal(size=4);state/=np.linalg.norm(state)
 after=(W@emb@state).reshape(2,3,2)
 red=np.einsum('sra,tra->st',after,after.conj())
 assert abs(red[0,1])<1e-14
 # fixed-energy relational pair A,r=1 & B,r=0: shift is exact joint exchange.
 K=np.zeros((12,4));K[2:4,:2]=I;K[6:8,2:]=I
 assert np.max(abs(energy@K-delta*K))<1e-14
 assert np.max(abs(W@K-K@(np.kron(X,I)@blocks([U(a,k),U(b,k)]))))<1e-12
 battery.append(dict(k=float(k),one_tick_species_coherence_abs=float(abs(red[0,1])),two_tick_blank_reset=True,fixed_energy_pair=True))

# Produce an internal relational phase directly from a bare energy eigenstate:
# A,r=1 and B,r=0 span an exactly degenerate pair.
pair=np.zeros((6,2));pair[1,0]=1;pair[3,1]=1
assert np.max(abs(np.diag(Benergy)@pair-delta*pair))<1e-14
R=expm(1j*np.pi/4*P)
state=R@pair[:,0]
expect=(pair.conj().T@state)
assert np.max(abs(expect-np.array([1,1j])/np.sqrt(2)))<1e-14
jointY=pair@Y@pair.T
assert np.max(abs(np.diag(Benergy)@jointY-jointY@np.diag(Benergy)))<1e-14
assert abs((state.conj()@jointY@state).real-1)<1e-14
# Partial exchange generally fails to return a COMMON middle battery blank at crossing k=pi.
# Exact reset probability cos²(Nλ), whereas paired total-energy encoding remains invariant.
partialreset=[]
for lam in (.1,.3,np.pi/4,np.pi/2):
 for ticks in (1,2,3,4,10):
  W=expm(1j*ticks*lam*P)
  blank=np.eye(6)[:,[1,4]]
  amp=blank.T@W@blank
  # both logical bare species are in distinct conserved total energies, so no cross mixing on blank return.
  assert np.max(abs(amp-np.cos(ticks*lam)*I))<1e-13
  partialreset.append(dict(angle=float(lam),ticks=ticks,blank_return_probability=float(np.cos(ticks*lam)**2)))
# General static positive harmonic locking: common acoustic speed is kinetic-mass-weighted average.
# For connected locking graph, exactly one acoustic mode, not two independent gapless sectors.
harm=[]
for n in (2,3,5,7):
 for trial in range(4):
  m=rng.uniform(.5,2,n);vel=rng.uniform(.2,1.5,n)
  edges=[(j,j+1,rng.uniform(.2,2)) for j in range(n-1)]
  L=np.zeros((n,n))
  for i,j,g in edges:L[i,i]+=g;L[j,j]+=g;L[i,j]-=g;L[j,i]-=g
  B=np.diag(1/np.sqrt(m))
  H0=B@L@B;ev=np.linalg.eigvalsh(H0)
  assert abs(ev[0])<1e-12 and ev[1]>1e-6
  c2=float(m@(vel**2)/m.sum())
  k=1e-4
  H=H0+np.diag(vel**2)*(2*np.sin(k/2))**2
  estimate=float(np.linalg.eigvalsh(H)[0]/k**2)
  assert abs(c2-estimate)<1e-5
  harm.append(dict(sectors=n,bare_speeds=vel.tolist(),common_acoustic_speed=np.sqrt(c2),relative_gap=np.sqrt(ev[1]),estimated_speed=np.sqrt(estimate),gapless_count=1))
# Disconnected comparators preserve multiple independent acoustic speeds, generally distinct.
M=np.array([1.,2.,1.,1.]);vel=np.array([.3,.5,1.,1.2]);L=np.array([[1,-1,0,0],[-1,1,0,0],[0,0,2,-2],[0,0,-2,2]])
B=np.diag(1/np.sqrt(M));D=B@L@B
assert np.sum(np.linalg.eigvalsh(D)<1e-10)==2
print(json.dumps(dict(cyclic_sector_tests=cases,representative_bare_speeds=[float(np.sin(a)),float(np.sin(b))],representative_common_speed=float(v),partial_mixing_slopes=partial,energy_conserving_battery_tests=battery,generated_fixed_energy_relative_phase_Y=float((state.conj()@jointY@state).real),partial_exchange_blank_reset_controls=partialreset,connected_harmonic_tests=harm,disconnected_acoustic_speeds=[float(np.sqrt(M[:2]@(vel[:2]**2)/sum(M[:2]))),float(np.sqrt(M[2:]@(vel[2:]**2)/sum(M[2:])))],all_assertions_passed=True),indent=2))
