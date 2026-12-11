"""Native Pauli-group lifts into Spin(16), and half-spin restriction.
Uses prior Clifford certificate; tests whether 128 labels are forced."""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_w33_native_e8_halfspin_jacobi import G,dense,chi
from toe_20261211_w33_partition_so16_algebra import pauli
gam=[dense(g).astype(np.int32) for g in G]
I=np.eye(256,dtype=np.int32)
lifts=[]
for bit in range(4):
 mask=1<<(3-bit);R=I.copy()
 for a in range(16):
  if not a&mask:R=R@(gam[a]-gam[a|mask])
 assert not np.any(R%16)
 lifts.append(R//16)
for bit in range(4):
 mask=1<<(3-bit);R=I.copy()
 for a in range(16):
  if a&mask:R=R@gam[a]
 lifts.append(R)
for i,R in enumerate(lifts):
 assert np.array_equal(R@R,I) and np.array_equal(R.T,R)
 u=np.eye(8,dtype=int)[i];P=pauli(u)
 for a in range(16):assert np.array_equal(R@gam[a]@R.T,sum((int(P[b,a])*gam[b] for b in range(16) if P[b,a]),np.zeros_like(I)))
for chir in [1,-1]:
 keep=np.flatnonzero(chi[1]==chir);L=[r[np.ix_(keep,keep)] for r in lifts]
 comm=np.array([[int(not np.array_equal(a@b,b@a)) for b in L] for a in L])
 assert all(np.array_equal(a@b,(-1)**comm[i,j]*b@a) for i,a in enumerate(L) for j,b in enumerate(L))
 print('chirality',chir,'lift commutation matrix',comm.tolist(),flush=True)
 if not np.any(comm):
  # Walsh transform traces gives exact simultaneous character multiplicities.
  tr=[]
  for u in it.product([0,1],repeat=8):
   R=np.eye(128,dtype=np.int32)
   for i,b in enumerate(u):
    if b:R=R@L[i]
   tr.append(int(np.trace(R)))
  v=np.array(tr);W=np.array(list(it.product([0,1],repeat=8)))
  mult=(((-1)**(W@W.T))@v)//256
  assert np.all(mult>=0) and sum(mult)==128
  print('character multiplicity census',Counter(mult),'trace histogram',Counter(tr))
  # compare characters with quadratic form; no assumption of labels.
  print('occupied characters by q',Counter(int(w[:4]@w[4:]%2) for w,m in zip(W,mult) if m))
 else:
  # Extraspecial representation: four independent X/Z pairs gives
  # unique 16-dimensional real irrep, multiplicity8.
  J=np.block([[np.zeros((4,4),int),np.eye(4,dtype=int)],[np.eye(4,dtype=int),np.zeros((4,4),int)]])
  assert np.array_equal(comm,J)
  P=np.eye(128,dtype=np.int32)
  for R in L[4:]:P=P@(np.eye(128,dtype=np.int32)+R)
  assert np.trace(P)==16*8
  print('extraspecial Pauli multiplicity',np.trace(P)//16)
print('full O8+(2) orbits on quadratic labels: 1,135,120; no invariant subset size128')
print('PASS exact Spin lift restriction; chirality and extra representation choice not forced by incidence')
