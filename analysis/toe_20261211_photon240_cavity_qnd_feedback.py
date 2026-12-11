"""Cavity-assisted four-bit syndrome measurement for 240-mode code.
One-sided weak-excitation single-photon input-output model.
Finite bandwidth shared across four reflections; classical feedforward
and repeated displacement noise. No hardware demonstrated."""
import numpy as np,itertools as it
from numpy.polynomial.hermite import hermgauss
from math import log2
S=list(it.product(range(-2,3),range(-1,2)));zero=S.index((0,0))
# Four bits encode 15 labels (unused 15 rejected). Label zero encoded
# as bits 0 to minimize scattering of no-error photon.
labels=[zero]+[i for i in range(15) if i!=zero]
bits=np.array([[(j>>k)&1 for k in range(4)] for j in range(16)])
# Off-resonant amplitudes, kappa=1, gamma/kappa given; C=4g²/kappa gamma.
# Input-output convention r=1-kext/(kappa/2-iD+g²/(gamma/2-iD)).
def channel(C,esc,bw,gamma=.1,deph=.001,nq=48):
 x,w=hermgauss(nq);delta=np.sqrt(2)*bw*x;w=w/np.sqrt(np.pi)
 r0=1-esc/(.5-1j*delta)
 r1=1-esc/(.5-1j*delta+C*gamma/4/(gamma/2-1j*delta))
 assert max(np.max(abs(r0)),np.max(abs(r1)))<=1+1e-12
 # Route syndrome bit1 modes to cavity; bit0 bypass. Memory prepared
 # |+>, measure X. For bit1 probabilities (r0 +/- r1)/2 squared;
 # for bit0, deterministic zero before independent readout flips.
 P=np.zeros((16,15))
 for col,s in enumerate(labels):
  a=bits[col];z=[]
  for k in range(4):
   u=np.stack([abs((r0+r1)/2)**2,abs((r0-r1)/2)**2],axis=1) if a[k] else np.tile([1.,0.],(nq,1))
   z.append((1-deph)*u+deph*u[:,::-1])
  for row,b in enumerate(bits):
   P[row,s]=w@np.prod([z[k][:,b[k]] for k in range(4)],axis=0)
 assert np.all(P>=0) and np.all(P.sum(0)<=1+1e-12)
 return P
def metric(P):
 surv=P[:15].sum(0);correct=np.zeros(15);correct[labels]=[P[k,s] for k,s in enumerate(labels)]
 return min(surv),np.mean(surv),min(correct/surv),np.mean(correct/surv)
for C in [10,30,100,300,1000]:
 P=channel(C,.995,.02)
 print('C',C,'min/mean survival, min/mean conditional syndrome accuracy',metric(P))
for bw in [0,.01,.02,.05,.1]:
 P=channel(100,.995,bw)
 Q=channel(100,.995,bw,nq=96)
 assert np.max(abs(P-Q))<1e-8
 print('bandwidth/kappa',bw,'metrics',metric(P))
# Simulate stochastic phase-space displacement walk modulo physical
# Weyl periods 80 and48. Feedback acts by inverse measured displacement,
# not just relabeling modes; wrong syndrome can accumulate logical errors.
# Spectral shape assumed restored between cycles (not by cavity alone).
# Noise X±1 with prob .1, Z±1 with prob .025, identity .75.
def evolve(P,rounds):
 D=np.zeros((80,48));D[0,0]=1
 synd=np.array([S.index((((a+2)%5)-2,((b+1)%3)-1)) for a,b in it.product(range(80),range(48))]).reshape(80,48)
 logical=np.array([((a-S[s][0])%80==0 and (b-S[s][1])%48==0) for a,b,s in [(a,b,synd[a,b]) for a,b in it.product(range(80),range(48))]]).reshape(80,48)
 for _ in range(rounds):
  N=.75*D+.1*(np.roll(D,1,0)+np.roll(D,-1,0))+.025*(np.roll(D,1,1)+np.roll(D,-1,1))
  D=np.zeros_like(N)
  for row,s in enumerate(labels):
   a,b=S[s];D+=np.roll(N*P[row,synd],(-a,-b),axis=(0,1))
  assert D.sum()<=N.sum()+1e-12
 return D.sum(),D[logical].sum()/D.sum()
I=np.zeros((16,15))
for row,s in enumerate(labels):I[row,s]=1
assert np.allclose(evolve(I,32),(1,1))
for C in [30,100,300,1000]:
 P=channel(C,.995,.02)
 for n in [1,8,32,128]:
  a,b=evolve(P,n);print('C',C,'cycles',n,'survival',a,'conditional entanglement fidelity',b)
# Uniform syndrome Landauer lower bound (in units k_B T) ln15;
# actual nonuniform distribution and memory erasure depend on source.
print('uniform syndrome reset entropy bits',log2(15),'kBT units',np.log(15))
print('PASS cavity scattering model + repeated syndrome feedback; no hardware or spectral-reset implementation')
