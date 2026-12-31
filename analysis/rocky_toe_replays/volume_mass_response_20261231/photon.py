"""Positive dual electric bridge and finite-window covariance response checks."""
import numpy as np,json
from scipy.linalg import eigh,expm
from scipy.optimize import brentq
rng=np.random.default_rng(131603)
U=1.;n=np.arange(-15,16);d=len(n);q=2*n;Q=np.diag(q)
rows=[]
for K in [.2,2.,10.]:
 H=np.diag(2*U*n*n+K)-K/2*(np.eye(d,k=1)+np.eye(d,k=-1))
 ev,P=eigh(H);g=np.abs(P[:,0]);g/=np.linalg.norm(g);om=ev[1:]-ev[0];w=(P[:,1:].T@(q*g))**2;S=2*U*np.sum(w/om)
 R=K/2*(np.eye(d,k=1)+np.eye(d,k=-1))*g[None,:]/np.maximum(g[:,None],1e-200)
 # restrict simulation to positive meaningful support; exact finite cutoff eigenvectors have numerical tails
 simn=np.flatnonzero(g>1e-12);Rs=R[np.ix_(simn,simn)];gs=g[simn];pi=gs**2;pi/=pi.sum()
 assert np.max(abs(pi[:,None]*Rs-Rs.T*pi[None,:]))<1e-13
 tests=[]
 for T in [.1,.4,1.,2.,4.,8.]:
  A=T*(ev[0]*np.eye(d)-H);B=T*Q;Z=np.zeros_like(A)
  M=expm(np.block([[A,B,Z],[Z,A,B],[Z,Z,A]]));M0=M[:d,:d];M1=M[:d,d:2*d];M2=2*M[:d,2*d:]
  prob=np.outer(g,g)*M0;good=(prob>1e-24)&(M0>0)
  conditional_mean=np.divide(M1,M0,out=np.zeros_like(M0),where=good)
  conditional_var=np.divide(M2,M0,out=np.zeros_like(M0),where=good)-conditional_mean**2
  meanvar=np.sum(prob[good]*conditional_mean[good]**2);bridge=np.sum(prob[good]*conditional_var[good])
  var=np.sum(np.outer(g,g)*M2);ref=2*np.sum(w*(T/om-(-np.expm1(-T*om))/om**2))
  assert abs(var-ref)<3e-9 and abs(var-(meanvar+bridge))<1e-10
  lower=U*bridge/T;box=U*var/T;assert 0<=lower<=box+1e-10 and box<=S+1e-10
  # time-refinement partition midpoint conditioning: both half-window bridge variances sum
  AA=A/2;BB=B/2;MM=expm(np.block([[AA,BB,Z],[Z,AA,BB],[Z,Z,AA]]))
  m0=MM[:d,:d];m1=MM[:d,d:2*d];m2=2*MM[:d,2*d:]
  pp=np.outer(g,g)*m0;gg=(pp>1e-24)&(m0>0)
  bridgehalf=np.sum(pp[gg]*(m2[gg]/m0[gg]-(m1[gg]/m0[gg])**2))
  assert 2*bridgehalf<=bridge+1e-10
  tests.append(dict(T=T,bridge_lower=float(lower),box_lower=float(box),susceptibility=float(S),coarsen_gain=float(U*(bridge-2*bridgehalf)/T),endpoint_mean_var=float(meanvar),variance=float(ref)))
 # exact continuous-time electric jump paths using vectorized event batching, integrate occupation
 N=16000;T=2.;states=rng.choice(len(simn),N,p=pi);time=np.zeros(N);occ=np.zeros(N);alive=np.ones(N,dtype=bool);rates=Rs.sum(axis=1)
 while np.any(alive):
  idx=np.flatnonzero(alive);st=states[idx];r=rates[st];tau=rng.exponential(1/r);dt=np.minimum(tau,T-time[idx]);occ[idx]+=q[simn[st]]*dt;time[idx]+=dt
  still=idx[time[idx]<T-1e-14];dead=idx[time[idx]>=T-1e-14];alive[dead]=False
  if len(still):
   st=states[still];rnd=rng.random(len(still))*rates[st];cum=np.cumsum(Rs[st],axis=1);states[still]=(rnd[:,None]>=cum).sum(axis=1)
 var_mc=np.var(occ);var_exact=2*np.sum(w*(T/om-(-np.expm1(-T*om))/om**2));se=np.std(occ**2)/np.sqrt(N);assert abs(var_mc-var_exact)<7*se+.001
 rows.append(dict(K=K,S=float(S),tests=tests,jump_MC=dict(paths=N,T=T,var=float(var_mc),exact=float(var_exact),se=float(se))))
# Optimal filter on single exponential, exact eigenvalue and independent Nyström mesh.
filters=[]
for x in [.1,1.,3.,10.,30.,100.]:
 T=1.;om=x;mu=2*brentq(lambda u:u*np.tan(u)-x/2,1e-12,np.pi/2-1e-12)
 frac=x*x/(x*x+mu*mu);box=1-(-np.expm1(-x))/x
 tt=(np.arange(800)+.5)/800;ker=np.exp(-x*np.abs(tt[:,None]-tt))/800
 lam=eigh(ker,subset_by_index=[799,799],driver='evr')[0][0];err=abs(lam*x/2-frac)
 assert frac>=box-1e-12 and err<.002
 filters.append(dict(omega_T=x,opt_fraction=frac,box_fraction=box,mesh_fraction=float(lam*x/2),residual=float(err)))
print(json.dumps(dict(rotors=rows,filters=filters),indent=2))
