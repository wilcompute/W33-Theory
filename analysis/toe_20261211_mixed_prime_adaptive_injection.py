"""Bonus: adaptive injection of mixed-prime controlled shift with
local order-three phase correction. Ideal resource and Bell measurement;
not a verified fault-tolerant resource factory."""
import numpy as np,itertools as it
d=6;w=np.exp(2j*np.pi/3)
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);A=np.roll(np.eye(3),1,axis=0);B=np.diag(w**np.arange(3))
U=np.zeros((6,6),complex)
for a,b in it.product(range(2),range(3)):U[3*a+(b+a)%3,3*a+b]=1
assert np.allclose(U@U@U,np.eye(d))
P=[(x,z,c,e,np.kron(np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z),np.linalg.matrix_power(A,c)@np.linalg.matrix_power(B,e))) for x,z,c,e in it.product(range(2),range(2),range(3),range(3))]
# Local correction set: qubit phase order6 and bit flip, qutrit Weyls.
local=[]
for x,z,c,e in it.product(range(2),range(6),range(3),range(3)):
 L=np.kron(np.linalg.matrix_power(X,x)@np.diag([1,np.exp(1j*np.pi*z/3)]),np.linalg.matrix_power(A,c)@np.linalg.matrix_power(B,e))
 local.append(L)
# Current state U^s psi; inject U^(1-s). Ideal teleportation
# introduces P* before injected gate. Find local L and new exponent s'.
trans={}
for s in [0,2]:
 t=(1-s)%3;V=np.linalg.matrix_power(U,t)
 counts={0:0,1:0,2:0}
 for x,z,c,e,p in P:
  M=V@p.conj()@np.linalg.matrix_power(U,s);s1=(s+(-1)**x*t)%3
  R=M@np.linalg.matrix_power(U,(-s1)%3)
  L=next(L for L in local if abs(np.trace(L.conj().T@R))>d-1e-8)
  assert np.allclose(abs(np.trace(L.conj().T@R)),d)
  trans[s,x,z,c,e]=s1
  counts[s1]+=1
 assert counts[1]==18 and counts[2-s]==18
 print('current exponent',s,'injected exponent',t,'next exponents',counts)
# Every Bell branch probability 1/36 independently of input.
# State after local correction is exactly one of U^0,U^1,U^2 psi.
# Failure alternates 0 and2; no destructive data rejection.
# Probability of no success after m rounds is 2^-m.
for m in [1,2,4,8,10]:print('rounds',m,'failure probability',2.**(-m))
print('PASS ideal adaptive injection, expected two resource states; local order-three qubit phase not a Clifford/Pauli correction')
