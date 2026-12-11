"""FCC scalar-charge electrostatic and dipole mobility controls.
Gaussian inverse bi-Laplacian with supplied coupling; not derived gauge
dynamics, and finite-volume confinement not proof of physical QCD."""
import numpy as np,itertools as it
from scipy.linalg import eigh
R=np.array([np.eye(3,dtype=int)[i]+e*np.eye(3,dtype=int)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
A=np.rint(np.linalg.solve(B,R.T)).astype(int).T
# E8 roots scaled by 2, so squared length8. Coulomb matrix factor is
# inner product/4 in physical normalization.
roots=[tuple(2*(np.eye(8,dtype=int)[i]*a+np.eye(8,dtype=int)[j]*b)) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]
roots+=list(s for s in it.product([-1,1],repeat=8) if sum(x==-1 for x in s)%2==0)
assert len(set(roots))==240 and all(np.dot(a,a)==8 for a in roots)
a=np.array(roots[0]);b=np.array(roots);dots=b@a//4
from collections import Counter
assert Counter(dots)=={-2:1,-1:56,0:126,1:56,2:1}
# V(r)=G(0)-G(r) inverse K². Neutral pair energy q² V(r).
# K= sum(1-cos theta.r)/2, ~ |k|², density reciprocal cell volume factor.
for L in [32,64,128]:
 th=2*np.pi*np.fft.fftfreq(L);g=np.meshgrid(th,th,th,indexing='ij',sparse=True)
 K=sum((1-np.cos(sum(int(a[j])*g[j] for j in range(3))))/2 for a in A)
 K[0,0,0]=np.inf;G=np.fft.ifftn(1/K**2).real
 # FCC cell volume=2, so infinite volume coefficient 2/(8pi) per physical radius.
 V=np.array([G[0,0,0]-G[j,0,0] for j in range(1,L//4+1)])
 slope=(V[-1]-V[len(V)//2])/(np.sqrt(2)*(len(V)-1-len(V)//2))
 print('L',L,'first energy factor',V[0],'last radius',np.sqrt(2)*len(V),'last V',V[-1],'long-distance finite volume slope',slope,'continuum',1/(4*np.pi))
 # single charged excitation with neutralizing background energy divergent ~L.
 print('zero-mode-subtracted self G0',G[0,0,0])
 if L==128:
  for j in [1,2,4,8,16]:
   print('radius',j*np.sqrt(2),'root-antiroot energy',2*V[j-1])
# Exact two-body sector with a penalty Delta for deviation from selected
# dipole vector r0. Momentum-space relative-coordinate Hamiltonian on
# periodic FCC primitive 3^3 torus. Single hopping changes relative
# coordinate; two hops yield translation of pair with t_eff=2t²/Delta.
L=5;pts=list(it.product(range(L),repeat=3));lk={a:i for i,a in enumerate(pts)};N=len(pts);r0=(1,0,0);i0=lk[r0]
Delta=1.
def H(K,t):
 h=Delta*np.eye(N,dtype=complex);h[i0,i0]=0
 for i,r in enumerate(pts):
  for a in np.vstack([A,-A]):
   j=lk[tuple((np.array(r)+a)%L)]
   # q+ shift changes relative r, q- opposite shift; COM indexed by q-.
   h[j,i]+=-t*(1+np.exp(-1j*K@a))
 assert np.allclose(h,h.conj().T)
 return h
ks=[np.zeros(3),np.array([2*np.pi/L,0,0]),np.ones(3)*2*np.pi/L]
for t in [.001,.003,.01]:
 for k in ks:
  h=H(k,t);e=eigh(h,eigvals_only=True,subset_by_index=[0,0])[0]
  e2=-sum(abs(h[:,i0])**2)/Delta
  assert abs(e-e2)<.1*abs(e2)
  print('t',t,'K',k,'exact',e,'second order',e2,'ratio',e/e2)
print('PASS root inner product electrostatics, finite-size linear-potential diagnostic, and quadratic dipole hopping; penalty imposed')
