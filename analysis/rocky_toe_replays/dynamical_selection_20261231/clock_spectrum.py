"""Two-clock calibrated Hamiltonian inversion and Fibonacci near-alias witnesses."""
import json
import numpy as np
from scipy.linalg import expm
from math import sqrt,pi,comb
phi=(1+sqrt(5))/2
def lower(R):
 X=R/(2*pi)
 if X<=.5:return 2/pi
 return (2/pi)*min(1,1/(X*(phi+1)*(sqrt(5)*(X+.5)+(phi+1)/2)))
def chord(d):return np.hypot(2*np.sin(d/2),2*np.sin(phi*d/2))
rng=np.random.default_rng(20261231)
def herm(d,E):
 a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); h=(a+a.conj().T)/2
 h-=np.trace(h).real/d*np.eye(d);return h*E/np.linalg.norm(h,2)
def op(H,t):return expm(-1j*t*H)
def adj(H):return np.kron(np.eye(len(H)),H)-np.kron(H.T,np.eye(len(H)))
def channel(H,t):
 U=op(H,t);return np.kron(U.conj(),U)
worst=1e100;identity=0;chanworst=1e100;channelidentity=0
for d in (2,3,4,6):
 for E in (.1,1,5,20,100):
  for _ in range(8):
   H=herm(d,E);K=herm(d,E)
   a,V=np.linalg.eigh(H);b,W=np.linalg.eigh(K)
   wt=abs(V.conj().T@W)**2;dif=a[:,None]-b[None,:]
   D=np.linalg.norm(H-K,'fro');D2=np.sum(wt*dif**2)
   target=sum(np.linalg.norm(op(H,t)-op(K,t),'fro')**2 for t in (1,phi))
   formula=np.sum(wt*chord(dif)**2)
   identity=max(identity,abs(target-formula),abs(D**2-D2)/(1+D2))
   assert abs(target-formula)<1e-9 and abs(D**2-D2)<1e-8
   worst=min(worst,sqrt(target)/(lower(2*E)*D))
   assert sqrt(target)+1e-12>=lower(2*E)*D
   J=adj(H-K)
   assert abs(np.linalg.norm(J,'fro')**2-2*d*D**2)<1e-8
   c=sqrt(sum(np.linalg.norm(channel(H,t)-channel(K,t),'fro')**2 for t in (1,phi)))
   chanworst=min(chanworst,c/(lower(4*E)*sqrt(2*d)*D))
   assert c+1e-12>=lower(4*E)*sqrt(2*d)*D
   for t in (1,phi):channelidentity=max(channelidentity,np.linalg.norm(channel(H,t)-expm(-1j*t*adj(H)),'fro'))
assert channelidentity<1e-10
# Full scalar spectrum on dense grids, as control only.
ranges=[]
for R in (.1,1,pi,10,100,1000,10000):
 x=np.linspace(R/100001,R,100001)
 r=min(chord(x)/x);lb=lower(R);assert r>=lb*(1-1e-12)
 ranges.append(dict(R=R,dense_min=float(r),proved_constant=lb))
# Fibonacci near aliases prove sharp asymptotic R^{-2} exponent.
F=[0,1]
for n in range(2,25):F.append(F[-1]+F[-2])
for n in range(24):assert F[n+1]==sum(comb(n-j,j) for j in range(n//2+1))
fib=[]
for n in range(2,23):
 q,p=F[n],F[n+1];assert p*p-p*q-q*q==(-1)**n
 # x = 2*pi*q, at first time exact alias. Second phase error |phi*q-p|=phi^{-n}.
 err=2*np.sin(pi*phi**(-n))
 fib.append(dict(n=n,q=q,p=p,phase_error=float(err),inverse_ratio=float(2*pi*q/err),scaled_inverse=float((2*pi*q/err)/q**2)))
# Explicit rational ratio aliases (nontrivial trace-free generator, channels)
rational=[]
for p,q in [(3,2),(5,3),(8,5),(13,8)]:
 H=np.diag([-pi*q,pi*q])
 res=max(np.linalg.norm(channel(H,t)-np.eye(4),'fro') for t in [1,p/q])
 assert res<1e-11
 rational.append(dict(p=p,q=q,channel_residual=float(res)))
# The energy-branch comparator from old local excitation ambiguity H'=H+2piQ.
# For two times even the nearest alias 2pi is visible at phi.
H=np.diag([0.,1.,2.]);K=H+2*pi*np.diag([0.,1.,2.])
single=np.linalg.norm(channel(H,1)-channel(K,1),'fro')
second=np.linalg.norm(channel(H,phi)-channel(K,phi),'fro');assert single<1e-13 and second>1
print(json.dumps(dict(matrix_pairs=160,scalar_controls=700007,max_spectral_identity_residual=float(identity),max_channel_identity_residual=float(channelidentity),minimum_bound_ratio=float(worst),minimum_channel_bound_ratio=float(chanworst),ranges=ranges,fibonacci=fib,rational_aliases=rational,local_alias_single=float(single),local_alias_two=float(second)),indent=2))
