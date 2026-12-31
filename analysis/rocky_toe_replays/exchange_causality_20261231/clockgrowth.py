"""Ordered Lorentz holonomy as a metaplectic quiet clock; reversible admissible births."""
import itertools as it,json,math
import numpy as np
from scipy.linalg import expm,eigh
O=np.array([[0.,1.],[-1.,0.]])
J=[O,np.array([[0.,1.],[1.,0.]]),np.diag([1.,-1.])]
eta=np.diag([-1.,1.,1.])
X=lambda u:sum(float(a)*m for a,m in zip(u,J))
def u(v):
 v=np.array(v,float);return np.r_[1.,v]/np.sqrt(1-v@v)
def hol(a,v):return np.cos(a)*np.eye(2)+np.sin(a)*X(v)
def ell(H):
 c=np.trace(H)/2
 assert -1<c<1
 a=np.arccos(c); j=(H-c*np.eye(2))/np.sin(a);Q=-O@j
 assert np.linalg.eigvalsh(Q)[0]>0
 assert np.max(abs(j@j+np.eye(2)))<1e-10
 assert abs(np.linalg.det(Q)-1)<1e-10
 assert np.max(abs(expm(a*O@Q)-H))<1e-10
 return a,Q
# Exact ordered triple comparator from previous packet.
ms=(1,.8,.6);us=[u((0,0)),u((.6,0)),u((0,.5))];g=.15
Hs=[hol(g*m,v) for m,v in zip(ms,us)]
H0=Hs[0]@Hs[1]@Hs[2];H1=Hs[0]@Hs[2]@Hs[1]
data=[]
for H in [H0,H1]:
 a,Q=ell(H);cov=np.linalg.inv(Q)/2
 assert np.max(abs(H@cov@H.T-cov))<1e-12
 data.append(dict(alpha=a,mass=a/g,covariance=cov.tolist(),ground_phase=[float(np.cos(a/2)),float(-np.sin(a/2))]))
Q0,Q1=[ell(H)[1] for H in [H0,H1]]
C0,C1=[np.linalg.inv(Q)/2 for Q in [Q0,Q1]]
Fg=1/np.sqrt(np.linalg.det(C0+C1))
assert np.linalg.norm(H0@H1-H1@H0)>1e-6
# Fock numerical check of full metaplectic word and vacuum overlap. No physical finite-rep claim.
N=36;aop=np.diag(np.sqrt(np.arange(1,N)),1);qd=(aop+aop.T)/np.sqrt(2);pd=(aop-aop.T)/(np.sqrt(2)*1j)
def ham(Q):return .5*(Q[0,0]*(qd@qd)+Q[1,1]*(pd@pd)+Q[0,1]*(qd@pd+pd@qd))
unitaries=[expm(-1j*g*m*ham(-O@X(v))) for m,v in zip(ms,us)]
fock=[]
for H,order in [(H0,[0,1,2]),(H1,[0,2,1])]:
 al,Q=ell(H);evals,E=eigh(ham(Q));vac=E[:,0]
 Uword=unitaries[order[0]]@unitaries[order[1]]@unitaries[order[2]]
 Uadapt=expm(-1j*al*ham(Q))
 z=Uword[0,0];Z=Uadapt[0,0]
 # For U† R U=H R, Bogoliubov μ=(a+d+i(c-b))/2; z^-2=μ*.
 pred=(H[0,0]+H[1,1]+1j*(H[0,1]-H[1,0]))/2
 assert abs(z**(-2)-pred)<1e-7
 assert abs(z-Z)<1e-7
 residual=np.linalg.norm(Uword@vac-np.exp(-1j*al/2)*vac)
 assert residual<1e-7
 fock.append(dict(overlap_real=z.real,overlap_imag=z.imag,trace_reconstruction=float((z**(-2)).real),ground_energy=float(evals[0]),adapted_quiet_residual=float(residual)))
# Reversible ordered split H -> (a, a^-1 H) preserves product.
# In rest frame parent α and child β, gamma_rel bound; restrict 0<β<α<π/2.
splits=[]
for alpha,beta in [(.4,.12),(.7,.2),(.3,.15)]:
 gamma_star=(1-np.cos(alpha)*np.cos(beta))/(np.sin(alpha)*np.sin(beta))
 H=hol(alpha,np.array([1.,0,0]))
 for frac in [0,.2,.5,.9,.99,1.01]:
  gam=1+frac*(gamma_star-1);ua=np.array([gam,np.sqrt(gam**2-1),0.]);A=hol(beta,ua)
  rem=np.linalg.solve(A,H);c=np.trace(rem)/2
  assert np.max(abs(A@rem-H))<1e-12
  assert abs(c-(np.cos(beta)*np.cos(alpha)+gam*np.sin(beta)*np.sin(alpha)))<1e-12
  out=dict(alpha=alpha,beta=beta,gamma=gam,gamma_star=gamma_star,elliptic=bool(c<1))
  if frac<1:
   ar,Q=ell(rem);assert beta+ar<=alpha+1e-10
   out.update(remainder=ar,clock_phase_deficit=(alpha-beta-ar)/2)
  else:assert c>1
  splits.append(out)
# Finite orthogonal-register comparator for coherent reversible births.
# Distinct labels identify full supplied matrices, not just their scalar traces.
# Use status bit to disjointly exchange blank and born records; inadmissible records remain fixed.
birth_labels=[];mat_pairs=[]
for ncase,out in enumerate(splits):
 alpha,beta,gam=out['alpha'],out['beta'],out['gamma']
 H=hol(alpha,np.array([1.,0,0]));A=hol(beta,np.array([gam,np.sqrt(gam**2-1),0]));Brem=np.linalg.solve(A,H)
 mat_pairs.append((H,A@Brem))
 birth_labels.append((ncase,0,1 if out['elliptic'] else 0))
perm=np.arange(2*len(splits))
for ncase,f,t in birth_labels:
 if t:perm[2*ncase],perm[2*ncase+1]=2*ncase+1,2*ncase
assert np.array_equal(perm[perm],np.arange(len(perm)))
assert all(np.max(abs(H-K))<1e-12 for H,K in mat_pairs)
# Finite harmonic graph birth: use holonomy phase as supplied child oscillator frequency.
# Newborn physical oscillator is first put into branch-adapted metaplectic clock frame;
# spring attachment comparator is in standard canonical coordinate with ω=alpha (supplied).
def mpow(M,p):
 e,u=eigh(M);assert e.min()>0
 return (u*(e**p))@u.T
def cov(V):return mpow(V,-.5)/2,mpow(V,.5)/2
def fid(X,P,Y,Q):
 # pure Gaussian states squared fidelity, centered, block-diagonal q,p
 return float(np.exp(-.5*(np.linalg.slogdet(X+Y)[1]+np.linalg.slogdet(P+Q)[1])))
n=32;Lap=2*np.eye(n)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0)
birth=[];branch_covs=[]
for sigma,H in enumerate([H0,H1]):
 alpha,_=ell(H)
 for mass in [.1,.4]:
  V=np.zeros((n+1,n+1));V[:n,:n]=Lap+mass**2*np.eye(n);V[n,n]=alpha**2
  v=np.eye(n+1)[0]-np.eye(n+1)[n];W=V+.3*np.outer(v,v)
  X0,P0=cov(V);Xw,Pw=cov(W)
  if mass==.1:branch_covs.append((Xw,Pw))
  S=mpow(W,-.25)@mpow(V,.25);Sp=np.linalg.inv(S).T
  assert np.max(abs(S@X0@S.T-Xw))<1e-10 and np.max(abs(Sp@P0@Sp.T-Pw))<1e-10
  for r in [0,1,2,4,8,16]:
   idx=[i for i in range(n) if min(i,n-i)<=r]+[n]
   SL=np.eye(n+1);sub=np.ix_(idx,idx);SL[sub]=mpow(W[sub],-.25)@mpow(V[sub],.25)
   PL=np.linalg.inv(SL).T;F=fid(SL@X0@SL.T,PL@P0@PL.T,Xw,Pw)
   assert F<=1+1e-10
   if r==16:assert abs(F-1)<1e-10
   birth.append(dict(branch=sigma,old_mass=mass,radius=r,squared_fidelity=F,coherent_branch_norm_error=float(np.sqrt(max(0,2-2*np.sqrt(F))))))
Fattach=fid(*branch_covs[0],*branch_covs[1])
# Child orbital phase superposition and quantum geometry does not require measuring adapted clock.
# Different invariant covariance reduces branch coherence if persistent child is not uncomputed.
print(json.dumps(dict(ordered_holonomy_clocks=data,adapted_child_vacuum_squared_overlap=float(Fg),adapted_child_retained_coherence=float(np.sqrt(Fg)),metaplectic_word_fock_checks=fock,ordered_split_cases=splits,reversible_birth_involution_labels=len(perm),admissible_coherent_birth_cases=sum(x["elliptic"] for x in splits),local_branch_birth_cases=birth,attached_vacuum_branch_squared_overlap=Fattach,all_assertions_passed=True),indent=2))
