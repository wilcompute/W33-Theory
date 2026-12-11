#!/usr/bin/env python3
"""Protection of coherent reference and phase-kickback ancilla.
Exact stabilizer erasure checks; all-frame data code imported.
Encoding isometry and ideal logical gates, not a fault-tolerant gadget.
"""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_all_frame_exact_carrier import V,N,U,D,Ra,reps,pauli
from toe_20261211_d4_reference_phase_lift import Q
# [[6,4,2]] even parity CSS; fix one encoded qubit using logical Z
# by restricting bit 0 xor bit 1=0. Choose 8 complementary pairs.
bits=list(it.product(range(2),repeat=6))
labels=[b for b in bits if b[0]==b[1]==0 and sum(b)%2==0]
assert len(labels)==8
R=np.zeros((64,8))
for j,b in enumerate(labels):
 i=int(''.join(map(str,b)),2);R[i,j]=R[63-i,j]=1/np.sqrt(2)
assert np.allclose(R.T@R,np.eye(8))
for i in range(6):
 for x,z in [(1,0),(0,1),(1,1)]:
  a=np.zeros(6,int);b=a.copy();a[i]=x;b[i]=z
  assert np.allclose(R.T@pauli(a,b)@R,0)
print('reference [[6,3,>=2]] subcode, all18 Pauli compressions zero')
# qutrit [[3,1,2]] polynomial secret sharing.
T=np.zeros((27,3))
for j,a in it.product(range(3),repeat=2):T[9*a+3*((a+j)%3)+(a+2*j)%3,j]=1/np.sqrt(3)
omega=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(omega**np.arange(3))
assert np.allclose(T.T@T,np.eye(3))
for i in range(3):
 for x,z in it.product(range(3),repeat=2):
  if not (x or z):continue
  ops=[np.eye(3)]*3;ops[i]=np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z)
  E=np.kron(np.kron(*ops[:2]),ops[2]);assert np.allclose(T.T@E@T,0)
XL=np.kron(np.kron(np.eye(3),X),X@X)
assert np.allclose(XL@T,T@X)
print('qutrit [[3,1,2]], all24 weight1 Weyls detected; logical X transversal')
# For any Q_g with monomial phases implement frame perm and controlled
# logical X_L using phase-kickback. Verify on encoded reference and ancilla
# without forming huge tensor gate: logical matrices plus encoded action.
anc=omega**(-np.arange(3))/np.sqrt(3)
for q in Q:
 p=np.argmax(abs(q),axis=0);a=np.array([np.argmin(abs(q[p[i],i]-omega**np.arange(3))) for i in range(8)])
 for i in range(8):
  assert np.allclose(np.linalg.matrix_power(XL,a[i])@T@anc,q[p[i],i]*T@anc)
 # reference action on code subspace is R P R^T, extend by identity
 perm=np.eye(8)[:,p];u=R@perm@R.T+np.eye(64)-R@R.T
 assert np.allclose(u.T@u,np.eye(64)) and np.allclose(u@R,R@perm)
print('48 protected-subspace phase-kickback transformations')
# Combined output E(data,ref)=sum_i V_i tensor R_i controlled by frame.
# Data-only KL follows exact identical scalars of all frames; reference
# error compression zero even for cross-frame entries since R^T E R=0.
# Hence erasure of any one of 12 binary coordinates or 3 ternary
# coordinates is correctable, if ancilla treated as quantum register.
# Dimension 16 if ancilla fixed, 48 if arbitrary ancilla before gates.
# Gates between encoded blocks may spread faults; no circuit FT claim.
# Compute Shor-Laflamme enumerators for base carrier numerically using
# signed-permutation Pauli compression, without dense 64x64 matrices.
v=np.array(V,complex)/np.sqrt(float(N));A=np.zeros(7);B=np.zeros(7)
idx=np.arange(64)
for x,z in it.product(range(64),repeat=2):
 wt=(x|z).bit_count();phase=np.array([(-1)**((int(j)&z).bit_count()%2) for j in idx])
 m=v[idx^x].conj().T@(phase[:,None]*v)
 A[wt]+=abs(np.trace(m))**2/4;B[wt]+=np.linalg.norm(m)**2/2
assert np.isclose(A.sum(),32) and np.isclose(B.sum(),128)
assert np.allclose(A[:2],B[:2]) and B[2]>A[2]
print('base Shor-Laflamme A',A,'B',B,'B-A',B-A)
# Exact state preparation counts in prefix-controlled library.
p=abs(v[:,0])**2;counts=Counter()
for j in range(6):
 for pre in range(2**j):
  a=pre*2**(6-j);b=a+2**(5-j);c=a+2**(6-j)
  if p[a:c].sum()>1e-12 and p[b:c].sum()>1e-12:counts[j]+=1
print('prefix Ry counts',dict(counts),'total',sum(counts.values()),'leaf phase gates',sum(abs(np.angle(a))>1e-12 for a in v[:,0] if abs(a)>1e-12))
print('PASS protected storage and ideal logical transformations, no arbitrary single fault correction or FT gate proof')
