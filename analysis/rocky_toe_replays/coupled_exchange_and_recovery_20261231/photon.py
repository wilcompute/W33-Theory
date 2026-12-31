"""Integer-record Villain photons and second-order monopole pair response."""
import numpy as np
import scipy.linalg as la
from scipy.integrate import quad
from itertools import product,combinations
import json, math

def finite_incidence(L):
 sites=list(product(range(L),repeat=3));ix={x:i for i,x in enumerate(sites)};V=L**3
 def step(x,i):return tuple((a+(i==j))%L for j,a in enumerate(x))
 B=np.zeros((3*V,V),int);C=np.zeros((3*V,3*V),int);D=np.zeros((V,3*V),int);ps=list(combinations(range(3),2))
 for x in sites:
  v=ix[x]
  for i in range(3):B[3*v+i,v]=-1;B[3*v+i,ix[step(x,i)]]=1
  for a,(i,j) in enumerate(ps):
   C[3*v+a,3*v+i]=1;C[3*v+a,3*ix[step(x,i)]+j]=1;C[3*v+a,3*ix[step(x,j)]+i]=-1;C[3*v+a,3*v+j]=-1
  for a,(i,j) in enumerate(ps):
   h=3-i-j;s=(-1)**h
   D[v,3*ix[step(x,h)]+a]=s;D[v,3*v+a]=-s
 assert not np.any(C@B) and not np.any(D@C)
 rank=np.linalg.matrix_rank(C);assert rank==2*(V-1)
 P=C@np.linalg.pinv(C);diag=np.diag(P);target=2*(V-1)/(3*V)
 assert max(abs(diag-target))<1e-10
 # Integer shifts preserve field strength, monopole charge and parity
 rng=np.random.default_rng(L);n=rng.integers(-2,3,size=3*V);m=rng.integers(-2,3,size=3*V);a=rng.normal(size=3*V)
 assert not np.any(D@(n-C@m)-D@n) and np.max(abs((C@a+2*np.pi*n)-(C@(a+2*np.pi*m)+2*np.pi*(n-C@m))))<1e-10
 assert (sum(n-C@m)-sum(n))%2==0
 assert np.all(np.sum(abs(D),axis=0)==2)
 # distinct directed local record shifts generate distinct monopole signatures
 assert len({tuple(s*D[:,i]) for s in (-1,1) for i in range(3*V)})==6*V
 # harmonic forms 3; nonzero singular spectrum exactly cubic two polarizations
 lam=np.linalg.eigvalsh(C@C.T);expected=np.sort(np.repeat(lambdas(L),2));actual=lam[lam>1e-8]
 assert np.max(abs(actual-expected))<1e-10
 # one plaquette coexact+harmonic residual, static monopole cost
 r=np.eye(3*V)[:,0]-P[:,0]
 assert abs(r@r-(V+2)/(3*V))<1e-10
 q=D[:,0];coexact=D.T@np.linalg.pinv(D@D.T)@q;harmonic=r-coexact
 assert abs(coexact@coexact-q@np.linalg.pinv(D@D.T)@q)<1e-10
 assert max(abs(D@harmonic))<1e-10 and max(abs(C.T@harmonic))<1e-10 and abs(coexact@harmonic)<1e-10
 assert abs(harmonic@harmonic-1/(3*V)*3)<1e-10
 return dict(L=L,V=V,rank_C=int(rank),shift_signatures=6*V,projector_diagonal=target,residual_norm_squared=float(r@r),coexact_pair_norm_squared=float(coexact@coexact),harmonic_pair_norm_squared=float(harmonic@harmonic),singular_spectrum_residual=float(max(abs(actual-expected))))
def lambdas(L):
 x=4*np.sin(np.pi*np.arange(L)/L)**2
 a=(x[:,None,None]+x[None,:,None]+x[None,None,:]).ravel()
 return a[a>1e-12]
def spectral(L,U,K,mu):
 V=L**3;lam=lambdas(L);kap=np.sqrt(lam)
 # exact spectral measure of a single face by cubic symmetry
 om=np.sqrt(U*K)*kap
 aw=(4*np.pi**2/3)*np.sqrt(K/U)/(V*kap)
 alpha2=sum(aw)
 # exact Gaussian variance of each B face; photon vacuum Wilson residue.
 sig2=np.sqrt(U/K)*sum(kap)/(3*V)
 overlap=np.exp(-alpha2/2)
 # integer pair creates 2 monopole charges plus harmonic background.
 delta=2*np.pi**2*K*(V+2)/(3*V)+mu
 w0=np.sqrt(U*K)*2*np.sin(np.pi/L)
 assert delta>w0
 # sum of squared coherent displacements of all 2P shifts for any min mode.
 total_alpha=4*np.pi**2*np.sqrt(K/U)/(2*np.sin(np.pi/L))
 # evaluate low-ω kernel without cancellation.
 def F(t):return math.exp(float(np.dot(aw,np.expm1(-t*om))))
 def fun(t):
  if t>700/(delta-w0):return 0.
  # exp(-delta*t)*2(cosh(w0*t)-1) rewritten stably
  return math.exp(-(delta-w0)*t)*(-math.expm1(-w0*t))**2*F(t)
 integ=quad(fun,0,np.inf,epsabs=1e-12,epsrel=1e-10)[0]
 I2=quad(lambda t:t*t*math.exp(-delta*t)*F(t),0,np.inf,epsabs=1e-12,epsrel=1e-10)[0]
 rel=total_alpha*integ/w0;bound=8*np.pi**2*K/(delta-w0)**3
 assert rel<=bound+1e-12
 # actual acoustic Wilson field quadrature at normalized mode:
 # e^{-sig²} * ||B_k|0>||², ||B_k|0>||²=(U λ)/(2ω).
 k0=2*np.sin(np.pi/L);weight=np.exp(-sig2)*U*k0*k0/(2*w0)
 chi=2*w0*weight/(w0*w0+K*U*k0*k0)
 # shell overlap uniform upper (loose, volume-independent)
 R=L//2;shell=13*R*(R+1)/(4*L*L)
 assert sum(1/kap)/V<=shell+1e-12
 overlap_bound=np.exp(-np.pi**2*np.sqrt(K/U)*(2/3)*shell)
 assert overlap>=overlap_bound-1e-13
 return dict(L=L,U=U,K=K,core_mu=mu,omega_min=w0,static_pair_delta=delta,overlap=float(overlap),shell_overlap_lower=float(overlap_bound),alpha2=float(alpha2),flux_variance=float(sig2),electric_fisher_over_sqrt_lambda=float(2*np.sqrt(K/U)),wilson_pole_weight_over_sqrt_lambda=float(weight/k0),wilson_scaled_imaginary_chi=float(chi),second_order_relative_speed_reduction=float(rel),bound=float(bound),small_omega_integral_coefficient=float(4*np.pi**2*K*I2))
def direct(omegas,alphas,delta,N=18):
 # independent literal oscillator Fock displacement/resolvent with two modes
 mats=[]
 for a in alphas:
  d=np.diag(np.sqrt(np.arange(1,N)),1);mats.append(la.expm(a*(d.T-d)))
 disp=np.kron(*mats);idx=np.array(list(product(range(N),repeat=2)));eng=idx@np.array(omegas)
 v=disp[:,0];E0=np.sum(v*v/(delta+eng));vals=[]
 for j,w in enumerate(omegas):
  ind=N if j==0 else 1
  x=disp[:,ind];E1=np.sum(x*x/(delta+eng-w));dif=E1-E0
  def F(t):return np.exp(np.dot(np.asarray(alphas)**2,np.expm1(-np.array(omegas)*t)))
  q=quad(lambda t: math.exp(-(delta-w)*t)*(-math.expm1(-w*t))**2*F(t)*alphas[j]**2,0,np.inf,epsabs=1e-13)[0]
  assert abs(dif-q)<1e-11
  vals.append(dict(mode=j,exact_fock_difference=float(dif),resolvent_integral=float(q),residual=float(abs(dif-q))))
 return dict(omegas=omegas,alphas=alphas,delta=delta,N=N,checks=vals)
if __name__=='__main__':
 out=dict(incidence=[finite_incidence(L) for L in (3,4)],spectral=[spectral(L,U,K,mu) for U,K,mu in [(1.,1.,1.),(1.,.25,1.),(.5,2.,.5)] for L in (3,4,6,8,12,16,24,32,48,64)],direct=[direct([.3,.7],[.25,.5],2.),direct([.1,.4],[.6,.7],1.5),direct([.05,.15],[.9,.2],.8)])
 print(json.dumps(out,indent=2))
