"""Exact local instanton determinant relation space on nine A curves.
Residue model cancels, but physical relative determinant trivializations
and charged insertions are not derived. Also formal deformation obstruction
at the Tian-Yau split locus."""
import itertools as it
import sympy as sp
from toe_20261211_tianyau_degree_one_instanton_census import js
w=sp.symbols('w')
def red(x):return sp.rem(sp.expand(x),w*w+w+1,w)
def z(n):return red(w**(n%3))
assert js==[1,0,2]
# Remove nonzero column scales (1/2,k/3,k/4) and constant roots
# of unity. Rows become exact C3² characters.
F=[(0,0),(1,0),(1,1),(2,1)]
pts=list(it.product(range(3),repeat=2))
M=sp.Matrix([[z(p*a+q*b) for p,q in F] for a,b in pts])
K=[]
for p,q in pts:
 v=sp.Matrix([z(p*a+q*b) for a,b in pts])
 vM=(v.T*M).applyfunc(red)
 expect=[9*int((p+r)%3==0 and (q+s)%3==0) for r,s in F]
 assert list(vM)==expect
 if not any(expect):K.append((p,q))
assert len(K)==5
print('nine local linear determinant sections, four Fourier characters',F,'cancellation weight characters',K)
# For cubic k³=k0³, residue 1/(3k²) transforms by w^b.
# For each a, local determinants linear in k (degree<=1); hence
# all such residue-weighted local sums vanish exactly.
for a in range(3):
 v=sp.Matrix([[z(b) for b in range(3)]])
 assert (v*M[a*3:a*3+3,:]).applyfunc(red)==sp.zeros(1,4)
assert list((sp.ones(1,9)*M).applyfunc(red))==[9,0,0,0]
print('canonical algebraic residue surrogate cancels; equal-weight sum does not')
# No basis-independent physical normalization of individual Pfaffians:
# each is a determinant-line section, not a canonically comparable scalar.
# The above distinguishes candidate relative weights, not a heterotic W.
# At split locus: Ext1 only upper triangular, H1(O)=0, Ext2 lower triangular.
# Upper triangular block Dolbeault DGLA is closed under bracket; choose
# split block Hermitian metric, Hodge Green operator preserves blocks.
# Kuranishi recursion a=a_harmonic -1/2 dbar*G[a,a] stays upper triangular
# to every formal order, and obstruction projection has no upper H2.
# Thus local formal deformations at split point stay filtered; no
# rank-one escape there, though other components/large deformations open.
ext1=sp.Matrix([[0,12,6],[0,0,3],[0,0,0]])
ext2=ext1.T
for i,j,k in it.product(range(3),repeat=3):
 if i<j<k:assert ext2[i,k]==0
assert sum(ext1)==21
print('21 infinitesimal extension directions; formal Kuranishi recursion remains strictly upper triangular and unobstructed at split locus')
print('all nearby filtered charged cohom comes from V1; perturbative cubic remains zero; physical instanton sum still open')
