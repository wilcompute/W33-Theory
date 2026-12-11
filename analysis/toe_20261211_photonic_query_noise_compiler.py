"""Compile coherent 3-query twist oracle into mode routing and evaluate loss/noise.
Single-particle simulation with oracle access; no physical topology sensor."""
import numpy as np,itertools as it
from scipy.linalg import block_diag
# Four distinct residues per query, encode as two binary labels a,b.
Q=list(it.product(range(2),repeat=2));keys=list(it.product(range(3),range(4)))
choices={k:[] for k in keys}
for t in it.product(Q,repeat=3):
 k=(sum(a for a,b in t)%3,sum(b for a,b in t)%4);choices[k].append(t)
assert all(choices.values())
# 12 routed paths; encode label into three 4-state registers (64 total).
def encode(t):return sum(Q.index(a)*4**i for i,a in enumerate(t))
rng=np.random.default_rng(12883)
def cost(T):
 T=np.array(T);return np.sum(np.any(T[:,None]!=T[None,:],axis=-1))
best=[choices[k][0] for k in keys];initial=cost(best)
# coordinate descent minimizes mean dephasing from independent phase errors.
for _ in range(20):
 T=[choices[k][rng.integers(len(choices[k]))] for k in keys]
 for i in range(10):
  for j,k in enumerate(keys):
   old=T[j];T[j]=min(choices[k],key=lambda v:cost(T[:j]+[v]+T[j+1:]))
 if cost(T)<cost(best):best=T[:]
ids=[encode(t) for t in best];assert len(set(ids))==12
V=np.eye(64)[:,ids];psi=V@np.ones(12)/np.sqrt(12)
F=np.exp(-2j*np.pi*np.arange(12)[:,None]*np.array([4*a+3*b for a,b in keys])[None,:]/12)/np.sqrt(12)
assert np.allclose(F@F.conj().T,np.eye(12))
for p in range(12):
 D=np.ones(64,complex)
 for i in range(3):
  digit=np.array([Q[j//4**i%4] for j in range(64)])
  D*=np.exp(2j*np.pi*p*(digit[:,0]/3+digit[:,1]/4))
 out=F@V.T@(D*psi);assert np.allclose(out,np.eye(12)[:,p])
print('64 mode direct register compiler; 12 occupied paths; pairwise Hamming cost initial/optimized',initial,cost(best))
# independent Gaussian phase offsets per query and residue symbol:
# coherence exp(-sigma²*d_H) because variance difference=2sigma².
T=np.array(best);D=np.sum(np.any(T[:,None]!=T[None,:],axis=-1),axis=-1)
for eta in [.7,.9,.99]:
 for sig in [0,.05,.15,.3]:
  P=np.mean(np.exp(-sig**2*D));print('per-query survival',eta,'phase rms',sig,'conditional success',P,'unconditional',eta**3*P)
# Unitary 12-mode prepare/decode plus routing to 4-symbol oracle port and
# protected path label: 48 path-port modes if materialized, only 12 occupied.
for j in range(3):
 perm=np.arange(48).reshape(12,4)
 # each row cyclically shifted by the required port symbol.
 perm=np.array([np.roll(row,-Q.index(best[i][j])) for i,row in enumerate(perm)]).ravel()
 assert len(set(perm))==48
# gate injection resource is a permutation of 6 Bell-pair amplitudes.
U=np.zeros((6,6))
for a,b in it.product(range(2),range(3)):U[3*a+(b+a)%3,3*a+b]=1
choi=(np.eye(6)@U.T).ravel()/np.sqrt(6);assert np.count_nonzero(choi)==6
# With independently surviving resource and perfect heralded replacement before
# interacting with data, expected prepared resource attempts=2/eta_resource.
# Loss after Bell interaction is an erasure of input; not repeatable.
for eta in [.7,.9,.99]:print('ideal heralded resource survival',eta,'mean preparation attempts',2/eta)
print('PASS phase-query mode compiler and ideal loss/noise tradeoff; not a fault tolerant optical hardware design')
