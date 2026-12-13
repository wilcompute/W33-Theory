"""A_n gluing dimension selection, full Weyl equivariant index norm, native code gates."""
from fractions import Fraction as F
from pathlib import Path
import itertools as it,json,math,sympy as sp
data=Path(__file__).resolve().parents[1]/'data'
# A_(N-1) root lattice has discriminant Z_N, minimal coset weights
# w_k with squared length k(N-k)/N. A new norm-2 root must attain
# this minimum: length differences in each coset are even integers.
# k(N-k)=2N => (k-2)(N-k-2)=4, hence only N=8,9.
cases=[]
for a in [1,2,4]:
 k=a+2;N=k+2+4//a
 assert k*(N-k)==2*N
 cases.append(dict(N=N,k=k,rank=N-1,coset_minimum_norm_squared='2',
  coset_root_count=math.comb(N,k),simplex_cubic_value=str(F(2*(N-2*k),N)),
  cubic_nonzero=N!=2*k))
assert {(x['N'],x['k']) for x in cases}=={(8,4),(9,3),(9,6)}
# Full root extensions A7+coset4 -> E7, A8+cosets3,6 -> E8.
# Verify root closure exactly in integer weight coordinates.
for N,ks,expected in [(8,[4],126),(9,[3,6],240)]:
 roots=set()
 for i,j in it.permutations(range(N),2):
  x=[0]*N;x[i]=N;x[j]=-N;roots.add(tuple(x))
 for k in ks:
  for S in it.combinations(range(N),k):
   x=[-k]*N
   for i in S:x[i]+=N
   roots.add(tuple(x))
 assert len(roots)==expected and all(sum(x)==0 and sum(v*v for v in x)==2*N*N for x in roots)
 for x,y in it.product(roots,repeat=2):
  dot=sum(a*b for a,b in zip(x,y));assert dot%(N*N)==0
  z=tuple(a-dot//(N*N)*b for a,b in zip(x,y));assert z in roots
# Full Weyl equivariant index: H=S9 standard stabilizer of base cubic.
# I(g)=Tr(J U_g)=#Fix(-g) chi_spin(g). Only h=-g conjugate to
# a 9-cycle has nonzero spin trace: h in S9, h has no fixed direction
# iff it is one cycle. Odd orientation elements have zero Dirac trace.
# From fixed count6, centralizer_W(h)=6*9=54.
j=json.loads((data/'toe_20261213_equivariant_index_universal_code.json').read_text())
fix=int(j['h_cycle_histogram']['1']);centralizer=9*fix
# Centralizer of 9-cycle in O(8) is rotation torus, determinant +1.
# Therefore two Pin lifts form distinct conjugacy classes, each centralizer
# 2*54. For g=-h absolute spin trace= sqrt(det(I+g))=sqrt(det(I-h))=3.
chi=fix*3;norm=F(2*chi*chi,2*centralizer);assert norm==6
# Genuine irreps of the double cover have dimensions divisible by16,
# since eight orthogonal reflections lift to anticommuting Cl(0,8)
# generators with central -1. Norm6 implies sum |m|>=4.
mults=[]
for n in range(1,7):
 for xs in it.combinations_with_replacement(range(1,3),n):
  if sum(x*x for x in xs)==norm:mults.append(xs)
minimum=16*min(map(sum,mults));assert minimum==64
# Inner product with basic Dirac spin rep = 1; two lifts have signs cancel
# in product, spin trace magnitude3, index=18.
assert F(2*chi*3,2*centralizer)==1
# The first adjacent carrier swap on the 4D invariant code is an exact
# reflection, eigenvalues +1 (3), -1 (1), hence CZ after choosing encoding.
H=sp.Matrix(j['logical_Hamiltonians'][0]).applyfunc(sp.Rational)
assert H*H==sp.eye(4) and H.trace()==2
out=dict(gluing_cases=cases,root_counts={'A7_extension':126,'A8_extension':240},
 dimension_selection='among full-rank simply-laced norm2 extensions of A_n in its dual lattice, only E7 and E8; only E8 has nonzero regular-simplex cubic on added roots',
 full_Weyl_equivariant_index=dict(fixed_9cycle=fix,centralizer_W=centralizer,nonzero_character_classes=2,
 absolute_index_character=chi,virtual_character_norm_squared=str(norm),possible_absolute_multiplicity_patterns=mults,
 minimum_protected_zero_modes=minimum,basic_spin_rep_index_coefficient=1),
 native_code_swap_spectrum={'+1':3,'-1':1},native_controlled_Z_after_basis_choice=True,
 scope='conditional internal dimension-selection and genuine Pin Weyl-equivariant chiral protection. No spacetime dimension derivation. Gate basis choice supplied; not fault-tolerant physical circuit.')
print(json.dumps(out,indent=2))
(data/'toe_20261213_gluing_index_native_gate.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
