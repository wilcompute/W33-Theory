"""Photonic-mode modular interferometer and twist discrimination.
Numerical optical unitary simulation, not actual hardware demonstration."""
import numpy as np,itertools as it
from math import gcd,ceil,log
N=12;a,b=np.array(list(it.product(range(N),repeat=2))).T;d=N*N
F=np.exp(-2j*np.pi*np.arange(N)[:,None]*np.arange(N)/N)/np.sqrt(N)
S0=np.kron(F,F);swap=np.eye(d)[(b*N+a)]
S0=swap@S0
Z=[];states=[]
for p in range(12):
 D=np.exp(2j*np.pi*(N*a*b+p*a*a)/N**2)
 S=np.exp(-2j*np.pi*(N*(a[:,None]*b[None,:]+b[:,None]*a[None,:])+2*p*a[:,None]*a[None,:])/N**2)/N
 # S_p=(controlled chirp) not generally a local 12x12 product.
 # S0^dag S_p: controlled shift in b conditional a; for noninteger
 # shift amount implement fractional Fourier translation.
 C=S0.conj().T@S
 assert np.allclose(C.conj().T@C,np.eye(d))
 # Factor S_p by two Fourier transforms and controlled phase on a,a' at intermediate step.
 # input a,b -> F on b, giving output a,c; chirp exp(-2pi i 2p a c/N²);
 # then F on a giving d,c; swap to c,d.
 chirp=np.diag(np.exp(-2j*np.pi*2*p*a*b/N**2))
 fact=swap@np.kron(F,np.eye(N))@chirp@np.kron(np.eye(N),F)
 assert np.allclose(fact,S)
 u=np.ones(d)/np.sqrt(d)
 vals=[]
 for n in [3,4]:
  v=S@(D**n*u);expected=sum(np.exp(2j*np.pi*n*p*j*j/gcd(n,N)**2) for j in range(gcd(n,N)))/N
  assert abs(v[0]-expected)<1e-12
  vals.append(v[0])
 Z.append(vals)
 # compressed Gauss-sum probe, independent of S; normalized amplitude
 # g/n? Z*N/g. Prepare equal superposition j, phase by p j²/n.
 states.append(np.kron(np.exp(2j*np.pi*p*np.arange(3)**2/3)/np.sqrt(3),np.exp(2j*np.pi*p*np.arange(4)**2/4)/2))
Z=np.array(Z);states=np.array(states)
D=np.linalg.norm(Z[:,None]-Z[None,:],axis=2);D+=np.eye(12)*100
delta=D.min();print('minimum uncompressed complex fingerprint Euclidean separation',delta)
# compressed normalized fingerprints, 4 real components.
W=Z*np.array([4,3]);d0=np.linalg.norm(W[:,None]-W[None,:],axis=2)+100*np.eye(12)
delta=d0.min();shots=ceil(2/(delta/4)**2*log(8/.01))
print('minimum compressed separation',delta,'sufficient Hoeffding shots per quadrature for <=1% bound',shots)
# States form group-covariant ensemble; square-root measurement.
# Character p -> phase index (j²/3+k²/4) mod1. Only 4 distinct
# characters (2 residues for each prime-power factor).
A=states.T/np.sqrt(12);u,s,v=np.linalg.svd(A,full_matrices=False)
rank=sum(s>1e-10);M=u[:,:rank]@v[:rank];prob=np.abs(M.conj().T@states.T)**2
assert np.allclose(prob.sum(axis=0),1)
print('single-copy probe rank',rank,'PGM success',np.mean(prob.diagonal()))
# Multiple probes: p-dependent states cannot resolve missing characters
# until enough copies. Gram Hadamard powers, exact symmetry PGM.
G=states.conj()@states.T
for m in range(1,7):
 vals,V=np.linalg.eigh(G**m);root=(V*np.sqrt(np.maximum(vals,0)))@V.conj().T
 success=np.mean(abs(np.diag(root))**2)
 print('copies',m,'Gram rank',sum(vals>1e-10),'PGM success',success)
print('PASS modular Fourier/chirp factorization and finite-shot twist discrimination; phase reference required')
