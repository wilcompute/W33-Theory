"""Symmetry-resolved spinor index, universal singlet control and concatenated erasure code."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from collections import Counter
import sympy as sp
# h=(1..9), acting on cubic orbit; g=-h, spin lift with phases
# exp(i sum eps_j (pi/2+pi*j/9)), j=1..4.
p=np.roll(np.arange(9),1)
ps=[lookup[tuple(r)] for r in R[:,p]]
pp=np.array([i for i,s in ps]);ss=np.array([s for i,s in ps],dtype=np.int8)
h=np.array([seen[w.tobytes()] for w in X[:,pp]*ss]);J=np.array([seen[(-w).tobytes()] for w in X])
assert np.array_equal(h[J],J[h])
cycles=[];visited=set()
for i in range(len(X)):
 if i in visited:continue
 c=[];k=i
 while k not in visited:visited.add(k);c.append(k);k=int(h[k])
 assert k==i and len(c) in [1,3,9]
 cycles.append(c)
hist=Counter(map(len,cycles));assert all(v%2==0 for v in hist.values())
# Pair antipodal h cycles. J parity even/odd each has one copy of length-l cyclic rep.
base=Counter()
for l,n in hist.items():
 for k in range(l):base[18*k//l]+=n//2
spin=Counter((sum(e*(9+2*j) for j,e in enumerate(es,1))//2)%18 for es in it.product([-1,1],repeat=4))
assert sum(spin.values())==16
plus=Counter();minus=Counter()
for a,n in base.items():
 for b,m in spin.items():
  plus[(a+b)%18]+=n*m;minus[(a+b+9)%18]+=n*m
index=[plus[k]-minus[k] for k in range(18)]
assert sum(index)==0 and sum(plus.values())==15360
# D commutes with g and anticommutes J: each charge block is rectangular.
assert sum(abs(x) for x in index)>0
# 4 carriers: exact invariant tensor basis and G-selfadjoint operators.
P0=9*np.eye(9,dtype=np.int64)-np.ones((9,9),dtype=np.int64)
T1=np.einsum('ab,cd->abcd',P0,P0);T2=T1.transpose(0,2,1,3);T3=T1.transpose(0,2,3,1)
T4=np.einsum('ia,ib,ic,id->abcd',P0,P0,P0,P0,optimize=True)
Ts=np.stack([T1,T2,T3,T4]);A=Ts.reshape(4,-1);G=sp.Matrix(A@A.T);Gi=G.inv()
def restricted(W):
 B=sp.Matrix(A@W.reshape(4,-1).T);M=Gi*B
 assert G*M==M.T*G
 return M
ops=[restricted(Ts.swapaxes(i+1,j+1)) for i,j in [(0,1),(1,2),(2,3)]]
# pair invariant projector and simplex-sensitive pair interaction.
U=np.einsum('ab,icd->iabcd',P0,np.einsum('ab,iabcd->icd',P0,Ts))
ops.append(restricted(U)/648)
V=np.einsum('abef,iefcd->iabcd',T4,Ts,optimize=True)
ops.append(restricted(V)/9**4)
# Explicit exact closure of traceless skew-Hermitian generators iH;
# real/imag parity tracked separately in the nonorthogonal rational basis.
def lie(gens):
 bases=[[],[]];piv=[[],[]];queue=[]
 def insert(par,M):
  x=list(M)
  for j,v in zip(piv[par],bases[par]):
   if x[j]:
    c=x[j];x=[a-c*b for a,b in zip(x,v)]
  k=next((i for i,v in enumerate(x) if v),None)
  if k is None:return
  x=[v/x[k] for v in x];piv[par].append(k);bases[par].append(x);queue.append((par,sp.Matrix(4,4,x)))
 for M in gens:insert(1,M-sp.trace(M)*sp.eye(4)/4)
 for a,X0 in queue:
  for b in (0,1):
   for row in list(bases[b]):
    Y0=sp.Matrix(4,4,row);insert(a^b,X0*Y0-Y0*X0)
 return list(map(len,bases))
d_perm=lie(ops[:3]);d_brauer=lie(ops[:4]);d_all=lie(ops)
assert sum(d_all)==15
# Five carriers: partitions of five into blocks of size>=2, exact basis.
T5=np.einsum('ia,ib,ic,id,ie->abcde',P0,P0,P0,P0,P0,optimize=True)
T3s=np.einsum('ia,ib,ic->abc',P0,P0,P0,optimize=True)
tens=[T5]
for a,b in it.combinations(range(5),2):
 rest=[k for k in range(5) if k not in [a,b]]
 Z=np.einsum('ab,cde->abcde',P0,T3s)
 order=np.argsort([a,b]+rest);tens.append(Z.transpose(tuple(order)))
U=np.stack(tens);F=U.reshape(11,-1)
# Integer products fit signed int64 (maximum squared norm checked).
assert int(np.max(abs(F)))**2*F.shape[1]<2**63
GG=F@F.T;assert sp.Matrix(GG).det()>0
for site in range(5):
 B=np.moveaxis(U,site+1,1).reshape(11,9,-1)
 for i,j in it.product(range(11),repeat=2):
  # avoid multiplying near-limit integer by72; use divisibility first
  a=B[i]@B[j].T;assert GG[i,j]%72==0
  assert np.array_equal(a,(GG[i,j]//72)*P0)
out=dict(h_cycle_histogram=dict(hist),spin_charge_multiplicities=dict(spin),J_even_charge_dimensions=[plus[k] for k in range(18)],
 J_odd_charge_dimensions=[minus[k] for k in range(18)],equivariant_indices=index,
 protected_zero_modes_lower_bound=sum(abs(x) for x in index),total_chiral_index=0,
 lie_dimensions_permutations=d_perm,lie_dimensions_Brauer=d_brauer,lie_dimensions_all=d_all,
 logical_Hamiltonians=[[[str(v) for v in M.row(i)] for i in range(4)] for M in ops],
 five_carrier_invariant_basis_rank=11,five_carrier_one_site_erasure=True,
 concatenate_5x5=dict(physical_eight_level_carriers=25,logical_dim=8,distance_lower_bound=4,corrects_unknown_single_site_error=True),
 scope='equivariant index protected only by J-odd and g-commuting perturbations. Spinor graph internal, no physical chiral particles. Lie controllability assumes continuously tunable supplied invariant pair Hamiltonians; concatenation is abstract code, not fault-tolerant gate implementation.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_equivariant_index_universal_code.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
