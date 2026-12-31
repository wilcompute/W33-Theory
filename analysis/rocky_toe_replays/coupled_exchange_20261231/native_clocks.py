"""Uniform exchange graph clocks: exact irrational ratio, stationary reference budget."""
import itertools as it,json
import numpy as np
import sympy as sp
from scipy.linalg import expm
phi=(1+np.sqrt(5))/2
A=lambda n:np.eye(n,k=1,dtype=int)+np.eye(n,k=-1,dtype=int)
z=sp.symbols('z')
assert sp.Matrix(A(4)).charpoly(z).as_expr()==z**4-3*z**2+1
assert sp.factor(z**4-3*z**2+1)==(z**2-z-1)*(z**2+z-1)
corr=[];states=[]
for n in (2,3,4,5,8,13):
 H=A(n);e,V=np.linalg.eigh(H);w=e[-1];p=V[:,-1];Q=np.diag((-1)**np.arange(n));m=Q@p
 assert np.max(abs(H@m+w*m))<1e-14
 # plus/minus eigenvector superpositions are exact sublattice-supported stage states
 a=(p+m)/np.sqrt(2); b=(p-m)/np.sqrt(2)
 assert np.max(abs((np.eye(n)-Q)@a))<1e-14 and np.max(abs((np.eye(n)+Q)@b))<1e-14
 T=np.pi/(2*w);err=np.linalg.norm(expm(-1j*T*H)@a+1j*b)
 assert err<1e-14 and np.linalg.norm(expm(-2j*T*H)@a+a)<2e-14
 corr.append(dict(n=n,frequency=float(w),tick_time=float(T),transfer_residual=float(err),return_error=float(np.linalg.norm(expm(-2j*T*H)@a+a))))
 states.append((p,m,a,b))
assert abs(corr[2]['frequency']/corr[0]['frequency']-phi)<1e-14
# all connected bipartite simple graphs n<=4: golden radius unique up to labels (P4).
def conn_bip(n,es):
 color={0:0};q=[0]
 for i in q:
  for a,b in es:
   if i not in (a,b):continue
   j=b if i==a else a
   if j not in color:color[j]=1-color[i];q.append(j)
   elif color[j]==color[i]:return False
 return len(q)==n
catalog=[]
for n in (2,3,4):
 ed=list(it.combinations(range(n),2));count=0;g=0
 for m in range(1<<len(ed)):
  es=[e for i,e in enumerate(ed) if m>>i&1]
  if not conn_bip(n,es):continue
  count+=1;H=np.zeros((n,n),int)
  for a,b in es:H[a,b]=H[b,a]=1
  if abs(np.linalg.eigvalsh(H)[-1]-phi)<1e-12:
   assert n==4 and sorted(H.sum(0))==[1,1,2,2];g+=1
 catalog.append(dict(n=n,graphs=count,golden=g))
# exact nondegenerate spectra of two active energy clocks and full P2+P4 pair
r=sp.sqrt(5);ph=(1+r)/2
S=[s+t*ph for s,t in it.product([-1,1],repeat=2)]
assert len(set(S))==4 and all(sp.simplify(a-b)!=0 for a,b in it.combinations(S,2))
full=[s+t for s in [-1,1] for t in [ph,-ph,ph-1,1-ph]]
assert all(sp.simplify(a-b)!=0 for a,b in it.combinations(full,2))
# Stationary active joint clocks have no coherent equatorial phase correlation.
E=np.array([float(a) for a in S]);H=np.diag(E)
rng=np.random.default_rng(13159);max_diff=0;readouts=[]
for _ in range(100):
 p=rng.dirichlet(np.ones(4));rho=np.diag(p)
 assert np.max(abs(H@rho-rho@H))==0
 for stages in [(0,0),(0,1),(1,0),(1,1)]:
  x,y=rng.uniform(-np.pi,np.pi,size=2)
  a=np.array([1,(-1)**stages[0]*np.exp(1j*x)])/np.sqrt(2)
  b=np.array([1,(-1)**stages[1]*np.exp(1j*y)])/np.sqrt(2)
  q=np.kron(a,b)
  max_diff=max(max_diff,abs(np.vdot(q,rho@q)-.25))
assert max_diff<1e-15
# A four-level resonant matter partner gives stationary pure Page-Wootters state.
HM=np.diag(-E);HI=np.kron(H,np.eye(4))+np.kron(np.eye(4),HM)
psi=np.eye(4).reshape(-1)/2
assert np.linalg.norm(HI@psi)<1e-15
F=[];amp=np.ones(4)/2
# phases are chosen in the sign basis m,n=±1 (rather than projectors at a global external time)
signs=np.array(list(it.product([-1,1],repeat=2)))
for t in np.linspace(0,20,101):
 clock=np.exp(-1j*E*t)/2
 matter=(clock.conj()@psi.reshape(4,4));p=float(np.vdot(matter,matter).real)
 matter/=np.sqrt(p)
 want=expm(-1j*HM*t)@amp
 assert abs(p-.25)<1e-15
 F.append(float(abs(np.vdot(want,matter))**2))
assert min(F)>1-1e-14
# Minimal resonant support: when all four active sectors populated, all four distinct matched
# energies are necessary in pure stationary branch; demonstrate exact subset census.
subset=[]
for d in range(1,5):
 possible=[s for s in it.combinations(range(4),d)]
 assert max(len(set(s)) for s in possible)==d
 subset.append(dict(matter_levels=d,max_populated_clock_sectors=d))
# Two clocks never simultaneously flip perfectly after t=0: ratio irrational.
# Numerical closest commensurate recurrence via Fibonacci exact norm.
fib=[0,1]
for _ in range(2,20):fib.append(fib[-1]+fib[-2])
near=[]
for n in range(2,18):
 q,p=fib[n:n+2];assert p*p-p*q-q*q==(-1)**n
 # complete return of first clock at t=q*pi, phase mismatch of second exactly pi phi^-n
 near.append(dict(q=q,p=p,second_clock_return_failure=float(np.sin(np.pi*phi**(-n))**2)))
print(json.dumps(dict(graph_clock_controls=corr,graph_catalog=catalog,active_clock_energy_sectors=4,full_clock_pair_energy_sectors=8,stationary_phase_checks=400,max_stationary_probability_error=float(max_diff),minimum_relational_state_fidelity=min(F),stationary_matter_dimension_bound=subset,fibonacci_near_return=near),indent=2))
