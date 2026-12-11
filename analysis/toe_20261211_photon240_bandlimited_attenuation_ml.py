"""Additional direction: finite-band mode attenuation and maximum
likelihood recovery for the 240-mode one-photon Weyl code.
Exact conditional recovery for bounded Fourier loss amplitude,
not recovery of the lost photon."""
import numpy as np,itertools as it
from toe_20261211_single_photon_240_rectangular_weyl_code import U,V,labels
rng=np.random.default_rng(121102);N=240;d=16
z=np.exp(2j*np.pi*np.arange(N)/N)
psi=rng.normal(size=d)+1j*rng.normal(size=d);psi/=np.linalg.norm(psi)
for eps in [.1,.3,.49]:
 # amplitude profile is positive, <=1; physical passive attenuation.
 a=(1+eps*np.cos(2*np.pi*np.arange(N)/N))/(1+eps)
 D=np.diag(a);Q=U.conj().T@D@V
 coeff=np.zeros(15,complex)
 for b,w in [(-1,eps/2),(0,1),(1,eps/2)]:coeff[labels.index((0,b))]=w/(1+eps)
 assert np.allclose(Q,np.kron(coeff[:,None],np.eye(d)))
 eta=np.vdot(coeff,coeff).real;assert np.allclose(V.conj().T@D@D@V,eta*np.eye(d))
 assert np.allclose((Q@psi).reshape(15,d),coeff[:,None]*psi)
 print('sinusoidal attenuation amplitude eps',eps,'survival',eta,'conditional fidelity1')
# Second Fourier harmonic aliases to an uncorrectable logical clock
# in syndrome b=-1. Conditional residual pure loss of coherence
# unless channel calibrated/inverted via extra information.
eps=.3;a=(1+eps*np.cos(4*np.pi*np.arange(N)/N))/(1+eps)
Q=(U.conj().T@(a[:,None]*V)).reshape(15,d,d)
for j,(aa,bb) in enumerate(labels):
 if aa==0 and bb in [-1,1]:assert abs(np.trace(Q[j]))<1e-10
f=sum(abs(np.trace(q))**2 for q in Q)/d**2
eta=sum(np.trace(q.conj().T@q).real for q in Q)/d
assert np.isclose(f/eta,1/(1+eps**2/2))
print('second harmonic attenuation conditional entanglement fidelity under standard decoder',f/eta)
# Enumerate independent/correlated Weyl errors and maximum-likelihood
# recovery by syndrome and logical alias. For N=d*r*s, a mod s,b mod r
# identify syndrome, remaining shifts/clocks label d² logical actions.
def ml(r,s,sx,sz,rho):
 a=np.arange(-45,46);aa,bb=np.meshgrid(a,a,indexing='ij')
 p=np.exp(-.5*((aa/sx)**2+(bb/sz)**2-2*rho*aa*bb/(sx*sz))/(1-rho*rho));p/=p.sum()
 x=(aa+s//2)%s-s//2;y=(bb+r//2)%r-r//2
 arr=np.zeros((s,r,d,d))
 np.add.at(arr,(x+s//2,y+r//2,((aa-x)//s)%d,((bb-y)//r)%d),p)
 return arr[:,:,0,0].sum(),arr.max(axis=(2,3)).sum() if False else arr.reshape(s,r,-1).max(2).sum()
for noise in [(1,.5,0),(2,.5,.8),(.5,2,0),(2,2,.8)]:
 results=[(r,s,*ml(r,s,*noise)) for r,s in [(1,15),(3,5),(5,3),(15,1)]]
 assert all(y>=x-1e-12 for r,s,x,y in results)
 print('noise sigma_x,sigma_z,rho',noise,'r,s,centered,ML',results)
print('PASS structured attenuation conditional correction and ML allocation; no arbitrary optical loss recovery')
