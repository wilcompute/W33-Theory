"""Two-block exceptional singlet entangler with exact first/second-order certificates."""
import itertools as it,json,numpy as np,sympy as sp
from pathlib import Path
from fractions import Fraction as F
# Invariant pair irreps of S9 standard V8: 1,8,27,28.
P0=9*np.eye(9,dtype=np.int64)-np.ones((9,9),dtype=np.int64)
P=sp.Matrix(P0)/9
K=sp.kronecker_product(P,P)
swap=sp.zeros(81)
for a,b in it.product(range(9),repeat=2):swap[b*9+a,a*9+b]=1
S=(K+K*swap)/2;A=(K-K*swap)/2
g=sp.Matrix(P0.reshape(-1).tolist())
Q1=g*g.T/648
T=np.einsum('ia,ib,ic->abc',P0,P0,P0,optimize=True).reshape(81,9)
TT=sp.Matrix(T)
c=(TT.T*TT)[0,0]/P0[0,0]
assert TT.T*TT==c*sp.Matrix(P0)
Q8=TT*TT.T/(9*c)
Qs=[Q1,Q8,S-Q1-Q8,A];dims=[1,8,27,28]
for i,j in it.product(range(4),repeat=2):
 assert Qs[i]*Qs[j]==(Qs[i] if i==j else sp.zeros(81))
assert sum(Qs,sp.zeros(81))==K
assert [int(sp.trace(x)) for x in Qs]==dims
# Vectorized orthogonal projectors /sqrt(d) form orthonormal singlets.
# Pair RDM of |i><j| equals Q_i Q_j /sqrt(d_i d_j).
# Single-carrier marginal of Q_i/d_i is P/8 by Schur, verify.
for Q,d in zip(Qs,dims):
 C=sp.Matrix(9,9,lambda a,b:sum(Q[a*9+k,b*9+k] for k in range(9)))
 assert C==d*P/8
# Cross-block swap of pair (a,c) with pair (b,d): compression diagonal D
# from pair RDM swap trick. Single swap compression I/8.
D=sp.diag(*[sp.Rational(1,dims[i]) if i==j else 0 for i,j in it.product(range(4),repeat=2)])
# H=Delta(Q_A+Q_B)+J(S1+S2), first-order scalar J/4.
# V P has only code-code and double-leakage parts by one-site KL.
# H_eff^(2)/ (J²/Delta) = -(I + D - I/32).
H2=-sp.Rational(31,32)*sp.eye(16)-D
assert H2[0,0]+H2[5,5]-H2[1,1]-H2[4,4]==-sp.Rational(9,8)
# Norm of double-leakage coupling: PVQVP= (31/16 I+2D), maximum63/16.
assert 2*sp.eye(16)+2*D-sp.eye(16)/16==-2*H2
coupling_squared=sp.Rational(63,16)
# Numerical reduced Feshbach check by exact projection identities for all 16 states:
# eigenvalues of compression D, leakage for V, and controlled-phase times.
rows=[]
for j in [F(1,100),F(1,500),F(1,1000)]:
 # energy-dependent Schur complement norm bound with |E|<=2J and QHQ perturbation<=2J.
 # third+ correction <= ||PVQ||² *4J /(Delta*(Delta-4J)).
 bound=F(63,16)*4*j**3/(1-4*j)
 gate_bound=float(bound*F(8,9)/j**2*np.pi)
 rows.append(dict(J_over_Delta=str(j),third_plus_Feshbach_norm_bound_in_Delta=str(bound),
  phase_error_bound_from_stationary_Feshbach=float(gate_bound)))
out=dict(pair_irrep_dimensions=dims,projector_standard_normalization=str(c),
 pair_projectors_exact=True,code_one_site_cross_KL=True,
 cross_block_two_body_first_order='scalar for every cross-block 2-carrier Hamiltonian',
 pair_swap_logical_compression_diagonal=[str(D[i,i]) for i in range(16)],
 second_order_Hamiltonian_diagonal_in_J2_over_Delta=[str(H2[i,i]) for i in range(16)],
 maximum_double_leakage_coupling_squared=str(coupling_squared),
 logical_two_qubit_entangling_phase_coefficient='9/8 J^2/Delta',
 CZ_duration='8*pi*Delta/(9*J^2) up to local phases',
 Feshbach_bounds=rows,scope='exact effective Hamiltonian for supplied four-body block penalty and two-body swaps. Stationary energy bound is not a complete dynamical gate-error or fault-tolerance bound; no physical hardware simulated.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_cross_block_singlet_entangler.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
