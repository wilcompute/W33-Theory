"""Exact commutant of the 216-dimensional sector extension and its
consequence for symmetry-preserving geometry tunneling."""
import numpy as np,itertools as it
from collections import Counter,deque
from toe_20261211_native_sixer_sector_extension_hardcore import basis,Six,P,m,L,gen,si,action
B=np.array(list(basis.values()),int);N=3*m
# Sector phase symmetry already forces operator support on equal chars.
allowed={(i,j) for i,j in it.product(range(N),repeat=2) if np.array_equal(B[:,i//3],B[:,j//3])}
assert len(allowed)==24*9*9
# Monomial conjugation sends E_ij -> omega^(phase_i-phase_j)
# E_{perm_i,perm_j}. An orbit supports invariant iff phase holonomy
# is trivial. Exact arithmetic over F3, no floating group average.
unseen=set(allowed);orbs=[];invariants=[]
while unseen:
 seed=min(unseen);q=deque([seed]);phase={seed:0};good=True
 while q:
  i,j=q.popleft()
  for g in gen:
   p,v=L[g];k=(int(p[i]),int(p[j]));s=(phase[i,j]+int(v[i])-int(v[j]))%3
   assert k in allowed
   if k in phase:
    if phase[k]!=s:good=False
   else:phase[k]=s;q.append(k)
 unseen-=phase.keys();orbs.append((len(phase),good))
 if good:invariants.append(phase)
print('matrix-unit orbits size/consistent counts',dict(Counter(orbs)),'commutant dimension',len(invariants))
w=np.exp(2j*np.pi/3);M=[]
for O in invariants:
 Q=np.zeros((N,N),complex)
 for (i,j),z in O.items():Q[i,j]=w**z
 M.append(Q)
# Exact support claims and numerical unitary realization check.
for g in gen:
 p,v=L[g];U=np.zeros((N,N),complex);U[p,np.arange(N)]=w**v
 for Q in M:assert np.allclose(U@Q@U.conj().T,Q,atol=1e-10)
assert max(np.linalg.norm(a@b-b@a) for a,b in it.product(M,repeat=2))<1e-9
# Invariant algebra is commutative; hence multiplicity-free.
# Generic Hermitian linear combination separates its primitive blocks.
rng=np.random.default_rng(1211);H=sum(rng.normal()*(a+a.conj().T)+1j*rng.normal()*(a-a.conj().T) for a in M)
e=np.linalg.eigvalsh(H);groups=[]
for x in e:
 if not groups or abs(x-groups[-1][0])>1e-8:groups.append([x])
 else:groups[-1].append(x)
assert len(groups)==len(M)
print('multiplicity-free irreducible block dimensions',[len(x) for x in groups])
# Within each signed phase character all three sixers are disjoint.
for i,j in it.combinations(range(m),2):
 if np.array_equal(B[:,i],B[:,j]):assert not Six[i]&Six[j]
print('same-character sixer Hamming distance12; all distance6 bare transitions forbidden')
# A symmetry-invariant ground-manifold Hamiltonian can mix within
# equal-character sectors only; bare flips are not extension-invariant.
# No microscopic extension to excited occupancy states is assumed.
print('PASS exact commutant orbit count and superselection restriction; no dynamical derivation of extension symmetry')
