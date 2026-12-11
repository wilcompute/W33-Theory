#!/usr/bin/env python3
"""Additional exact obstructions and symmetry-complete Yukawa cubic audit.
No new physical masses or full nonlinear gravity claim.
"""
import sympy as s,itertools as it
from toe_20261211_tianyau_cayley_residue import B,C
perm=[0,1,3,2]
# Residual diagonal automorphism (Z3)^3: x phases (0,a,b,c),
# paired y coordinates opposite phase. Preserves all equations,
# volume form and commutes with quotient generator.
wt=lambda m:tuple((m[i]-m[4+perm[i]])%3 for i in range(1,4))
W=list(map(wt,B[0]))
allowed={a for a in it.combinations_with_replacement(range(9),3) if all(sum(W[i][j] for i in a)%3==0 for j in range(3))}
assert allowed==set(C) and len(allowed)==27
Y=[s.Matrix(9,9,lambda i,j:C.get(tuple(sorted([i,j,k])),0)) for k in range(9)]
assert [m.rank() for m in Y]==[5,5,9,5,9,5,5,5,9]
M=sum((m*(i+1) for i,m in enumerate(Y)),s.zeros(9));assert M.det()!=0
print('diagonal symmetry weights',W,'all 27 permitted triples nonzero, slice ranks',[m.rank() for m in Y])
# Primitive staggered derivative q_i=2sin(theta_i/2); ordinary canonical
# unit kinetic vector E must be K*(I-qq^T/q²) if both transverse modes
# have K and gauge null q. On complex torus q²=0 yet K!=0.
# half phases z=(i,sqrt2-1,1), q=(2,2i,0).
z=[s.I,s.sqrt(2)-1,s.Integer(1)]
def q(a):return s.simplify((a-1/a)/s.I)
def F(a):
 u=q(a)/2;return s.expand(2*u*(1+u*u/6+3*u**4/40))
qq=[q(a) for a in z];assert s.simplify(sum(v*v for v in qq))==0
# FCC primitive root coordinates: single axes and pair differences.
zz=z+[z[i]/z[j] for i,j in it.combinations(range(3),2)]
K=s.simplify(sum(F(a)**2 for a in zz)/4)
assert K!=0
print('complex q² zero',qq,'causal K',K)
# Rational transverse projector entry q1*q2*K/q² cannot be a Laurent
# polynomial since its numerator is nonzero at this complex torus point.
# This is a restricted no-go: unit kinetic, fixed q, no auxiliary fields.
print('PASS no local pure polynomial Maxwell potential with specified q/unit kinetic and exact K')
# Improved derivative Jacobiator witness stable for n>=7; its translates
# form circulant with diagonal dominance. Exact universal result for n>=7.
from toe_20261211_jacobi_homotopy_obstruction import der,J
import numpy as np
for n in [7,8,9,10,13,64]:
 D=der(n,True);v=J(D,*np.eye(n,dtype=np.int64)[:3])
 assert list(v[:3])==[5078125,-4625,-35875] and not np.any(v[3:])
assert 5078125>4625+35875
# For every N>=7 stencil entries for differences 0, +/-1,+/-2
# are unaliased. J of three basis vectors has support only these three;
# coefficients are therefore independent of N. Gershgorin diagonal
# dominance proves translated Jacobiator full rank for every N>=7.
print('PASS analytic all-N>=7 Jacobiator rank via diagonal dominance')
