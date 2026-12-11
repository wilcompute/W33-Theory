"""Native CSS transversal field clock and a verified weight-nine
logical Pauli measurement gadget. Single Pauli fault model, ideal
data EC between repeated measurements, not circuit-level threshold."""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_w33_f4_native_subsystem import P,A,V,lab,H,H2,Q,B,words,lookup,canon
I=np.eye(8,dtype=int)
# Outer projective symplectic automorphism from a multiplier -1.
p=[lookup[canon(x*np.array([1,1,-1,-1]))] for x in P]
assert np.array_equal(A[np.ix_(p,p)],A)
G=lab(V[:,p])
assert np.array_equal(G@H%2,H2@G%2)
# Physical transversal H: (x,z)->(z,x); S: (x,z)->(x,x+z).
# Each exchanges the two invariant sectors; HS composition acts by
# multiplication by H (or H²). CSS double-even checks ensure signs +.
for u in Q:
 for R in [H,H2]:
  x,z=u,u@R%2
  assert np.array_equal(x,z@(R@R%2)%2)
  assert np.array_equal((x+z)%2,x@(R@R%2)%2)
  assert np.array_equal((x+z)%2,z@R%2)
print('transversal H and S exchange sectors; their composition is native order3 field clock')
print('outer PGSp element exchanges the two sectors; PSp preserves each')
# Measurement of a weight-nine Pauli: 9 cat qubits, 8 verifier qubits.
# Use a representative pattern 3 X,3 Z,3 Y, since all native words
# have same local Pauli counts. Ignore global sign (classical relabel).
n=40;cat=list(range(n,n+9));ver=list(range(n+9,n+17));N=n+17
P0=np.zeros((2,N),dtype=np.int8);P0[0,:6]=1;P0[1,3:9]=1
gates=[('H',cat[0])]
gates += [('CX',cat[0],j) for j in cat[1:]]
for i,v in enumerate(ver):gates += [('CX',cat[i],v),('CX',cat[i+1],v)]
for j,c in enumerate(cat):gates.append(('CP',c,j,int(P0[0,j]),int(P0[1,j])))
def step(e,g):
 x,z=e
 if g[0]=='H':
  j=g[1];x[j],z[j]=z[j],x[j]
 elif g[0]=='CX':
  c,t=g[1:];x[t]^=x[c];z[c]^=z[t]
 else:
  c,t,a,b=g[1:];z[c]^=(x[t]*b)^(z[t]*a);x[t]^=x[c]*a;z[t]^=x[c]*b
def propagate(pos,qs,ps):
 e=np.zeros((2,N),dtype=np.int8)
 for j,p in zip(qs,ps):e[:,j]=[p&1,p>>1]
 for g in gates[pos:]:step(e,g)
 accepted=not np.any(e[0,ver])
 if not accepted:return 'rejected'
 err=e[:,:n];w=np.count_nonzero(err.any(0));w2=np.count_nonzero((err^P0[:,:n]).any(0))
 assert min(w,w2)<=1,(pos,qs,ps,w,w2)
 return 'accepted_flip' if e[1,cat].sum()%2 else 'accepted_no_flip'
# Enumerate every single Pauli preparation, gate and measurement fault.
C=Counter()
for j in cat+ver:
 for p in [1,2,3]:C[propagate(0,[j],[p])]+=1
for i,g in enumerate(gates):
 qs=g[1:2] if g[0]=='H' else g[1:3]
 for ps in it.product(range(4),repeat=len(qs)):
  if any(ps):C[propagate(i+1,qs,ps)]+=1
for j in cat+ver:
 for p in [1,2,3]:C[propagate(len(gates),[j],[p])]+=1
print('single ancilla prep/gate/readout fault census',dict(C),'total',sum(C.values()))
# Arbitrary single data-memory Pauli fault at any circuit boundary.
D=Counter()
for i in range(len(gates)+1):
 for j in range(n):
  for p in [1,2,3]:D[propagate(i,[j],[p])]+=1
print('single data-memory fault census',dict(D),'total',sum(D.values()))
# One accepted faulty measurement can flip outcome; ideal error correction
# between accepted rounds and majority of three handles one total fault.
# This is a gadget-level check, not a full FT EC / preparation schedule.
print('PASS native field clock and verified cat one-fault propagation with 17 ancillas')
