"""Finite relational-clock resonance, irrational golden obstruction, and conserving reference."""
import json,itertools as it,math
import numpy as np
from fractions import Fraction
from decimal import Decimal,getcontext
getcontext().prec=70
phiD=(1+Decimal(5).sqrt())/2
phi=float(phiD)
# Exact irrational obstruction: differences represented by integer pairs (a,b) with a+b phi=0 iff a=b=0.
# Rational clock total-energy sector integer labels q n+p m.
rational=[]
for p,q in [(1,1),(2,1),(3,2),(5,3),(8,5),(13,8)]:
 for NA,NB in [(p,q),(p+1,q+1),(2*p+1,2*q+1),(3*p+2,4*q+1)]:
  sectors={}
  for n,m in it.product(range(NA),range(NB)):sectors.setdefault(q*n+p*m,[]).append((n,m))
  K=min((NA-1)//p,(NB-1)//q)+1
  assert max(map(len,sectors.values()))==K
  for sec in sectors.values():
   sec.sort()
   assert all((b[0]-a[0],b[1]-a[1])==(p,-q) for a,b in zip(sec,sec[1:]))
  T=np.diag(np.ones(max(0,K-1)),1) if K>1 else np.zeros((1,1))
  opt=np.cos(np.pi/(K+1))
  psi=np.sqrt(2/(K+1))*np.sin(np.pi*(np.arange(K)+1)/(K+1))
  assert abs(psi@T@psi-opt)<1e-12
  assert abs(np.linalg.eigvalsh((T+T.T)/2)[-1]-opt)<1e-12
  # Uniform unknown relative phase, canonical covariant phase measurement yields cosine score sharpness.
  rational.append(dict(p=p,q=q,NA=NA,NB=NB,max_sector_dimension=K,optimal_first_harmonic=float(opt),max_relative_phase_QFI=(K-1)**2))
# Golden exact second-kind best approximation: F_(k+1)/F_k, error phi^-k.
F=[0,1]
for k in range(1,22):F.append(F[-1]+F[-2])
golden=[]
for k in range(2,15):
 p,q=F[k+1],F[k];err=abs(Decimal(p)-phiD*Decimal(q))
 assert abs(err-phiD**(-k))<Decimal('1e-60')
 # exact check for every denominator until next convergent; nearest numerator in decimal precision.
 for j in range(1,F[k+1]):
  z=phiD*j;t=int(z+Decimal('.5'))
  assert abs(Decimal(t)-z)+Decimal('1e-60')>=err
 # algebraic Pell-like product (p−φq)(p−φ' q) = p²−pq−q² = ±1 here
 assert abs(p*p-p*q-q*q)==1
 for ratio in [1,3,10]:
  sigma=float(ratio/err)
  v=math.exp(-.5*ratio**2)
  # arbitrary phase measurement after Gaussian time origin averaging bounded by row sum
  rowbound=min(1.,2*sum(math.exp(-.5*(ratio*j)**2) for j in range(1,100)))
  golden.append(dict(k=k,p=p,q=q,min_detuning=float(err),sigma=sigma,near_resonant_cat_visibility=v,universal_phase_distinguishability_bound=rowbound))
# Numeric Gaussian and box twirl tests: phase shifted clock states initially share populations.
# Compare arbitrary trace distance against dimension-independent sorted-energy gap bound.
rng=np.random.default_rng(313);twirls=[]
for NA,NB in [(4,3),(8,5),(14,9),(22,14)]:
 E=np.array([n+phi*m for n,m in it.product(range(NA),range(NB))])
 sortedE=np.sort(E);delta=np.min(np.diff(sortedE));D=len(E)
 # unique finite energy levels; sorted gap difference bound
 assert delta>0 and all(abs(sortedE[i]-sortedE[j])+1e-10>=abs(i-j)*delta for i in range(D) for j in range(D))
 cat=rng.normal(size=D)+1j*rng.normal(size=D);cat/=np.linalg.norm(cat)
 ph=np.exp(1j*(np.repeat(np.arange(NA),NB)*.21+np.tile(np.arange(NB),NA)*.61))
 rho=np.outer(cat,cat.conj());tau=np.outer(ph*cat,(ph*cat).conj())
 for ratio in [.5,1,2,4]:
  sigma=ratio/delta
  R=np.exp(-.5*(sigma*(E[:,None]-E[None,:]))**2)
  gap=R*(rho-tau)
  dist=np.sum(abs(np.linalg.eigvalsh(gap)))/2
  bound=min(1.,2*sum(np.exp(-.5*(ratio*j)**2) for j in range(1,100)))
  assert dist<=bound+1e-12
  twirls.append(dict(NA=NA,NB=NB,delta=delta,ratio=ratio,trace_distance=float(dist),bound=float(bound)))
# Exact irrational gauge: finite charge-degenerate reference cannot restore cross-clock energy coherence.
# Demonstrate near-resonant cat optimal discrimination after Gaussian and rectangular twirls.
cats=[]
for k in [3,4,7,8,11,12]:
 p,q=F[k+1],F[k];delta=float(abs(Decimal(p)-phiD*q))
 for x in [.2,1,3,10]:
  sig=x/delta
  c=np.exp(-.5*x*x)
  rho=np.array([[.5,.5*c],[.5*c,.5]])
  tau=np.array([[.5,-.5*c],[-.5*c,.5]])
  assert abs(np.sum(abs(np.linalg.eigvalsh(rho-tau)))/2-c)<1e-12
  # rectangular time uncertainty centered interval length T
  box=np.sinc(x/(2*np.pi))
  cats.append(dict(k=k,p=p,q=q,dimension_A=p+1,dimension_B=q+1,gaussian_contrast=float(c),box_contrast=float(box),commutator_norm=delta,sigma=sig))
# Auxiliary battery gap δ matches chosen rational approximant; exact energy invariant
# exchange acts between |p,0,r-1> and |0,q,r>, r in 1..R-1.
# If p−φq<0, reverse battery shift (choose even convergents, positive detuning).
refs=[]
for k in [2,4,8]:
 p,q=F[k+1],F[k];delt=float(Decimal(p)-phiD*q)
 # errors sign: k even gives +?
 assert delt>0
 for R in [2,3,7,15,31]:
  E=np.r_[phi*q+np.arange(R)*delt,p+np.arange(R)*delt]
  M=np.zeros((2*R,2*R))
  for r in range(1,R):M[R+r-1,r]=M[r,R+r-1]=1
  assert np.max(abs(E[:,None]*M-M*E[None,:]))<1e-12
  psi=np.sqrt(2/(R+1))*np.sin(np.pi*(np.arange(R)+1)/(R+1))
  for ang in [0,.3,1.2,3.14]:
   v=np.r_[psi,np.exp(1j*ang)*psi]/np.sqrt(2)
   val=(v.conj()@M@v).real
   assert abs(val-np.cos(ang)*np.cos(np.pi/(R+1)))<1e-12
  refs.append(dict(k=k,p=p,q=q,battery_levels=R,gap=delt,energy_width=(R-1)*delt,max_phase_contrast=float(np.cos(np.pi/(R+1)))))
# If exact energy exchange consumes one battery gap, finite reusable battery trace-distance lower bound.
# Sine reference gives high coherent phase contrast, but a one-step exact upward translated
# truncated state (start with zero top support) changes energy and cannot return uncorrelated.
battery=[]
for R in [3,7,15,31,63]:
 # state on levels 0..R-2 (sine reference over R-1 levels), then shift upward unitarily on support
 x=np.r_[np.sqrt(2/R)*np.sin(np.pi*(np.arange(R-1)+1)/R),0.]
 y=np.r_[0.,x[:-1]]
 d=np.sqrt(max(0.,1-(x@y)**2));assert d+1e-12>=1/(R-1)
 assert abs(sum(j*(y[j]**2-x[j]**2) for j in range(R))-1)<1e-12
 battery.append(dict(levels=R,one_gap_energy_shift=1,trace_distance=float(d),universal_lower_bound=1/(R-1),coherent_overlap=float(x@y)))

# True fixed-total-energy relational resources need no initial external phase:
# rational resonant chain is invariant, a supplied energy-conserving interaction prepares coherence.
from scipy.linalg import expm
chain=[]
for K in range(2,11):
 H=np.zeros((K,K))
 for j in range(K-1):H[j+1,j]=H[j,j+1]=np.sqrt((j+1)*(K-1-j))
 U=expm(-1j*np.pi/2*H)
 assert abs(abs(U[-1,0])**2-1)<1e-12
 # Uniform unknown local phase translations encoded in fixed-energy sine state, relative phase POVM.
 T=np.diag(np.ones(K-1),1)
 psi=np.sqrt(2/(K+1))*np.sin(np.pi*(np.arange(K)+1)/(K+1))
 # prepare ground of supplied -adjacency (sine state), same bare energy.
 assert np.max(abs((T+T.T)@psi-2*np.cos(np.pi/(K+1))*psi))<1e-12
 # FS phase statistics via finite quadrature, no assumption of external absolute time origin.
 grid=2*np.pi*np.arange(128)/128
 pdf=abs(np.exp(1j*grid[:,None]*np.arange(K))@psi)**2
 assert abs(np.mean(pdf)-1)<1e-12
 assert abs(np.mean(pdf*np.cos(grid))-np.cos(np.pi/(K+1)))<1e-12
 chain.append(dict(sector_dimension=K,perfect_transfer_probability=float(abs(U[-1,0])**2),phase_score=float(np.mean(pdf*np.cos(grid)))))
print(json.dumps(dict(rational_reference_cases=rational,golden_best_approximation_cases=golden,finite_time_random_state_bounds=twirls,near_resonant_pair_controls=cats,gap_matched_reference_cases=refs,finite_battery_return_obstruction_samples=battery,energy_conserving_relational_chain_comparators=chain,all_assertions_passed=True),indent=2))
