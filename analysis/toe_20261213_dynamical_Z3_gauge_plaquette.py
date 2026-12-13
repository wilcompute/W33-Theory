"""Dynamical Z3 link fields and fermionic Gauss-law-preserving local swaps on a BCC plaquette."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.linalg import expm
# BCC four-cycle, two fermionic rails per vertex, one oriented link per edge.
pos=np.array([[0,0,0],[1,1,1],[2,0,0],[1,-1,-1]])
assert np.all(abs(np.roll(pos,-1,axis=0)-pos)==1)
n=4;bg=np.array([1,0,1,0]);matter=[sum(1<<i for i in I) for I in it.combinations(range(8),2)]
def occ(m):return np.array([(m>>i)&1 for i in range(8)])
def gauss(m,e):return (np.array(e)-np.roll(e,1)-occ(m).reshape(4,2).sum(1)+bg)%3
states=[(m,e) for m in matter for e in it.product(range(3),repeat=4) if not gauss(m,e).any()]
assert len(states)==84
idx={s:i for i,s in enumerate(states)};N=len(states)
# Gauge invariant FSWAP of rail0 at x with rail1 at x+1.
# If particle travels forward, decrease oriented electric flux by one.
# Fock permutation signs include occupied intervening modes.
def gate(x):
 y=(x+1)%4;i=2*x;j=2*y+1
 U=np.zeros((N,N),complex)
 for k,(m,e) in enumerate(states):
  a,b=(m>>i)&1,(m>>j)&1;mm=m
  ee=list(e);sign=1
  if a!=b:
   mm=m^(1<<i)^(1<<j)
   sign=(-1)**sum((m>>l)&1 for l in range(min(i,j)+1,max(i,j)))
   ee[x]=(ee[x]+b-a)%3
  elif a:sign=-1
  assert not gauss(mm,ee).any()
  U[idx[mm,tuple(ee)],k]=sign
 assert np.array_equal(U@U,np.eye(N)) and np.array_equal(U,U.conj().T)
 return U
gates=[gate(i) for i in range(4)]
# Number-preserving continuous fermionic hopping on each link through
# exp(-i theta FSWAP), and gauge electric/magnetic dynamics.
M=np.zeros((N,N),complex)
for i,(m,e) in enumerate(states):M[idx[m,tuple((x+1)%3 for x in e)],i]=1
assert np.array_equal(np.linalg.matrix_power(M,3),np.eye(N))
UE=np.diag([np.exp(-.21j*sum(1-np.cos(2*np.pi*x/3) for x in e)) for m,e in states])
UB=expm(.33j*(M+M.conj().T))
U=UB@UE
for V in gates:U=(np.cos(.41)*np.eye(N)-1j*np.sin(.41)*V)@U
assert np.max(abs(U.conj().T@U-np.eye(N)))<1e-12
start=next(i for i,(m,e) in enumerate(states) if m==17 and e==(0,0,0,0))
psi=np.eye(N)[:,start].astype(complex)
for _ in range(5):psi=U@psi
assert abs(np.linalg.norm(psi)-1)<1e-12
# Entanglement across matter vs dynamical link fields.
allE=list(it.product(range(3),repeat=4));ix={e:i for i,e in enumerate(allE)}
C=np.zeros((len(matter),len(allE)),complex)
for k,(m,e) in enumerate(states):C[matter.index(m),ix[e]]=psi[k]
p=np.linalg.svd(C,compute_uv=False)**2;p=p[p>1e-14]
entropy=float(-np.sum(p*np.log2(p)))
assert entropy>0.5
# Gauss sector preserved by all gates exactly, not just in expectation.
out=dict(BCC_plaquette=pos.tolist(),full_fixed_number_dimension=len(matter)*81,physical_Gauss_dimension=N,
 link_gates_exact_involutions=True,magnetic_loop_order=3,evolution_steps=5,
 unitarity_residual=float(np.max(abs(U.conj().T@U-np.eye(N)))),matter_link_entropy_bits=entropy,
 scope='Dynamical finite Z3 gauge comparator with fermionic Fock signs and exact Gauss constraint on BCC plaquette. Supplied gate angles, background charges, not continuum SU(3), chiral anomaly cancellation, gravitational metric backreaction or hardware fault tolerance.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_dynamical_Z3_gauge_plaquette.json').write_text(json.dumps(out,indent=2))
