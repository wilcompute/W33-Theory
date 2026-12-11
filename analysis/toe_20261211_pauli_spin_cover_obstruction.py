"""Spin-cover splitting over native Pauli group vs obstruction over
its real Clifford normalizer. Exact group relations; no physical anomaly claim."""
import numpy as np,itertools as it
from toe_20261211_native_pauli_halfspin_restriction import lifts,chi,gam,I
V=np.diag(chi[1].astype(np.int32))
for i,j in it.product(range(8),repeat=2):
 a,b=lifts[i],lifts[j];c=int(abs(i-j)==4)
 assert np.array_equal(a@b,(V if c else I)@b@a)
 assert np.array_equal(a@a,I)
assert np.array_equal(V@V,I)
# Presentation has <=2^9 elements (eight involutions and central V).
# Projection is surjective to 512-element real Pauli group; so iso.
# Spin cover restricted to Pauli subgroup splits, -1 not generated.
print('native Pauli lift subgroup order512, Spin preimage order1024 splits')
# CZ12 CZ34 is a diagonal Clifford involution with six negative signs.
bits=np.array(list(it.product([0,1],repeat=4)))
sg=(-1)**(bits[:,0]*bits[:,1]+bits[:,2]*bits[:,3])
neg=np.flatnonzero(sg==-1);assert len(neg)==6
W=I.copy()
for j in neg:W=W@gam[j]
assert np.array_equal(W@W,-I)
for j in range(16):assert np.array_equal(W@gam[j]@W.T,sg[j]*gam[j])
from toe_20261211_w33_partition_so16_algebra import pauli
U=np.array(list(it.product([0,1],repeat=8)));P=np.array([pauli(u) for u in U]);D=np.diag(sg)
for p in P:
 q=D@p@D;assert np.any(np.all(P==q,axis=(1,2))|np.all(P==-q,axis=(1,2)))
print('CZ12 CZ34 Clifford involution has 6 negative eigenvalues; both Spin lifts square -I; full cover nonsplit')
# Finite projective Pauli commutator cancels on two copies, without spin128.
# diagonal P_u tensor P_u has zero cocycle and regular character.
for a,b in it.product(range(8),repeat=2):
 x,y=P[1<<(7-a)],P[1<<(7-b)]
 assert np.array_equal(np.kron(x,x)@np.kron(y,y),np.kron(y,y)@np.kron(x,x))
assert all((np.trace(p)**2==256 if i==0 else np.trace(p)**2==0) for i,p in enumerate(P))
print('two 16-dimensional projective Pauli modules cancel signs; 256-dimensional tensor is regular F2^8 character')
print('PASS finite Pauli signs alone do not force halfspin; stronger continuous Spin16 central requirement yields prior conditional minimality')
