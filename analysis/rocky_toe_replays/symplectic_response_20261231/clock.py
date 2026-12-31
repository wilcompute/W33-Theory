"""Independent irrational clock phase readout under exact additive energy conservation."""
import itertools as it, math, json
import numpy as np
from scipy.linalg import expm,eigvalsh
from numpy.polynomial import polynomial as pol
from collections import defaultdict
rng=np.random.default_rng(41231)
phi=(1+math.sqrt(5))/2
# Geometry-generated energy gaps and matched ladder: actual P2/P4 exchange spectra.
graph=[]
for n in [2,4]:
 H=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
 vals=eigvalsh(H);w=vals[-1]
 assert abs(w-(1 if n==2 else phi))<1e-14
 graph.append(dict(n=n,w=float(w),gap=float(2*w)))
# Exact algebraic energy charge sectors: (n,m) + (a,b), unique irrational pair.
# Group-covariant PGM on every total sector for a pure reference.
signs=list(it.product(range(2),repeat=2))
def success(c, check=True):
 # dict integer lattice -> coherent amplitudes. Set norm>0.
 c={k:v for k,v in c.items() if abs(v)>0}
 assert abs(sum(abs(v)**2 for v in c.values())-1)<1e-12
 blocks=defaultdict(list)
 for (x,y),v in c.items():
  for a,b in signs:blocks[(x+a,y+b)].append(((a,b),v))
 total=0.;explicit=0.
 for l in blocks.values():
  labels,vals=zip(*l);vals=np.array(vals);amps=abs(vals);phases=vals/amps
  total+=(sum(amps))**2/16
  if check:
   v=[];Ms=[]
   for s,t in signs:
    chi=np.array([(-1)**(s*a+t*b) for a,b in labels])
    v.append(chi*vals/2)
    u=chi*phases/2
    Ms.append(np.outer(u,u.conj()))
   assert np.max(abs(sum(Ms)-np.eye(len(labels))))<1e-12
   for u,M in zip(v,Ms):explicit+=np.vdot(u,M@u).real/4
 if check:assert abs(total-explicit)<1e-12
 return float(total)
def defects(c):
 dx=sum(abs(c.get((i+1,j),0)-c.get((i,j),0))**2 for i,j in set(c)|{(i-1,j) for i,j in c})/4
 dy=sum(abs(c.get((i,j+1),0)-c.get((i,j),0))**2 for i,j in set(c)|{(i,j-1) for i,j in c})/4
 return dx,dy
# Rectangular exact spectra and maximizing sine product support.
rect=[]
for d1,d2 in [(1,1),(1,3),(2,2),(2,5),(3,3),(4,4),(5,8),(8,8),(16,16),(32,32),(64,64)]:
 p=lambda d: np.sqrt(2/(d+1))*np.sin(np.pi*np.arange(1,d+1)/(d+1))
 c={(i,j):a*b for i,a in enumerate(p(d1)) for j,b in enumerate(p(d2))}
 expected=math.cos(math.pi/(2*(d1+1)))**2*math.cos(math.pi/(2*(d2+1)))**2
 got=success(c,check=d1*d2<=256);assert abs(got-expected)<1e-12
 if d1*d2<=64:
  make=lambda d:2*np.eye(d)+np.diag(np.ones(d-1),1)+np.diag(np.ones(d-1),-1)
  ev=eigvalsh(np.kron(make(d1),make(d2))/16)
  assert abs(ev[-1]-expected)<1e-12
 rect.append(dict(d1=d1,d2=d2,D=d1*d2,success=got,D_times_error=d1*d2*(1-got)))
# Arbitrary irregular supports (including holes), with random complex amplitudes;
# replace by abs for optimal POVM and verify Sobolev inequality and universal lower bound.
irreg=[];minscaled=math.inf
for _ in range(200):
 M=int(rng.integers(1,65));ids=rng.choice(100,size=M,replace=False)
 a=rng.normal(size=M)+1j*rng.normal(size=M);a/=np.linalg.norm(a)
 c={(int(k//10),int(k%10)):v for k,v in zip(ids,a)}
 prob=success(c);f={k:abs(v) for k,v in c.items()};dx,dy=defects(f)
 fourth=sum(v**4 for v in f.values())
 assert fourth+1e-12>=1/M and fourth<=4*math.sqrt(dx*dy)+1e-12
 assert 1-prob>=max(dx,dy)-1e-12 and (1-prob)*M>=.25-1e-12
 minscaled=min(minscaled,(1-prob)*M)
# Multiple energy cosets or degeneracies cannot improve this lower bound;
# verified stationary twirl probability equality on two finite reference ladders.
c={(i,j):v for (i,j),v in zip(it.product(range(2),range(3)),[1,2j,3,4j,5,6j])}
n=math.sqrt(sum(abs(v)**2 for v in c.values()));c={k:v/n for k,v in c.items()}
states=[(a,b,i,j) for a,b in signs for i,j in c]
tot=[(a+i,b+j) for a,b,i,j in states];N=len(states)
joint=[]
for s,t in signs:
 v=np.array([(-1)**(s*a+t*b)*c[(i,j)]/2 for a,b,i,j in states])
 rho=np.outer(v,v.conj())
 dephase=np.array([[u==w for w in tot] for u in tot])
 rho0=rho*dephase
 E=np.zeros((N,N),complex)
 for e in set(tot):
  idx=[i for i,E0 in enumerate(tot) if E0==e]
  q=np.array([(-1)**(s*states[i][0]+t*states[i][1])*c[states[i][2:]]/abs(c[states[i][2:]])/2 for i in idx])
  E[np.ix_(idx,idx)]=np.outer(q,q.conj())
 assert np.max(abs(E*(1-dephase)))==0
 assert abs(np.trace(rho@E)-np.trace(rho0@E))<1e-12
 joint.append(float(np.trace(rho@E).real))
assert abs(np.mean(joint)-success(c))<1e-12
# Matched-bank stationary pure state: a,b clock charges and complementary 1-a,1-b bank charges.
states=[(a,b,1-a,1-b) for a,b in signs];E=[a+i+phi*(b+j) for a,b,i,j in states];assert np.max(abs(np.array(E)-(1+phi)))<1e-14
F=np.array([[(-1)**(s*a+t*b)/2 for a,b in signs] for s,t in signs])
assert np.array_equal(F@F.T,np.eye(4))
# Pure QFI of two independent phase coordinates.
coords=np.array(signs);p=np.ones(4)/4;mu=p@coords
qfi=4*((coords-mu).T@(p[:,None]*(coords-mu)));assert np.array_equal(qfi,np.eye(2))
# Stationary sign readout via the earlier exact native triangle revival pointer.
# One distinguished marker gives 4 even phase patterns x 3 marker positions.
tags=[0,3,5,6];H=np.zeros((12,12),int)
for i,mask in enumerate(tags):
 for k in range(3):
  for a,b in it.combinations(range(3),2):
   hop=(mask>>a&1)!=(mask>>b&1);u=(b if k==a else a if k==b else k) if hop else k
   j=tags.index(mask^(1<<a)^(1<<b));H[j*3+u,i*3+k]+=1
assert np.array_equal(H,H.T)
# All data configurations one color-0, two color-2, same physical data charge.
s=np.ones(3)/math.sqrt(3);st=np.array([1,-1,0])/math.sqrt(2)
r0=np.r_[(s+st)/math.sqrt(2),np.zeros(9)]
r1=np.r_[(-s+st)/math.sqrt(2),np.zeros(9)]
assert abs(np.vdot(r0,r1))<1e-14
T=math.pi
U=expm(-1j*T*H);assert np.max(abs(U@r0-r1))<1e-14
# Data sign basis logical projectors onto minus for two bits.
P1=sum(np.outer(F[i],F[i]) for i,(s,t) in enumerate(signs) if s)
P2=sum(np.outer(F[i],F[i]) for i,(s,t) in enumerate(signs) if t)
assert np.array_equal(P1@P1,P1) and np.array_equal(P2@P2,P2) and np.array_equal(P1@P2,P2@P1)
# Block diagonal four sign sectors of H=Π1⊗H⊗I+Π2⊗I⊗H. Check complete coherent measurement isometry.
Ublocks=[]
for b1,b2 in signs:
 Hb=b1*np.kron(H,np.eye(12))+b2*np.kron(np.eye(12),H)
 V=expm(-1j*T*Hb);got=V@np.kron(r0,r0);expected=np.kron(r1 if b1 else r0,r1 if b2 else r0)
 assert np.max(abs(got-expected))<1e-13
 Ublocks.append(got)
assert np.max(abs(np.array(Ublocks)@np.array(Ublocks).conj().T-np.eye(4)))<1e-13
# Arbitrary coherent superpositions preserve amplitudes when pointer data retained.
coh=[]
for _ in range(20):
 c=rng.normal(size=4)+1j*rng.normal(size=4);c/=np.linalg.norm(c)
 y=sum(c[i]*np.kron(F[i],Ublocks[i]) for i in range(4))
 assert abs(np.vdot(y,y)-1)<1e-13
 coh.append(float(abs(np.vdot(y,y)-1)))
print(json.dumps(dict(graph_clocks=graph,rectangle_optima=rect,irregular_controls=200,minimum_sampled_D_times_error=minscaled,stationary_twirl_checks=len(joint),matched_bank_four_signs=True,matched_bank_qfi=qfi.tolist(),native_triangle_pointer_max_residual=float(np.max(abs(U@r0-r1))),coherent_pointer_checks=len(coh)),indent=2))
