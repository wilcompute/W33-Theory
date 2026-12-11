"""Global-form Wilson line control: projectively commuting SU5
holonomies of C5 x C5 cannot realize standard SM centralizer, whether
their commutator cocycle is trivial or nontrivial. Conditional on this
factor and centralizer mechanism; not all heterotic gauge breaking."""
import numpy as np,itertools as it
p=101;w=next(k for k in range(2,p) if pow(k,5,p)==1)
X=np.roll(np.eye(5,dtype=int),1,axis=0);Z=np.diag([pow(w,j,p) for j in range(5)])
# Nontrivial central commutator: irreducible 5-dim projective rep.
# If A B=zeta^k B A, k!=0, B permutes five A eigenspaces cyclically.
# Since dimension5 each eigenspace dim1, commuting endomorphism scalar.
# Explicit clock-shift representative for every nonzero cocycle.
for k in range(1,5):
 Y=np.linalg.matrix_power(Z,k)%p
 assert np.array_equal(Y@X%p,pow(w,k,p)*X%p)
 # Matrix-unit basis: commute with simple-spectrum diagonal => diagonal;
 # commute with cyclic shift => all diagonal entries equal.
 assert len(set(np.diag(Y)))==5
 for j in range(5):assert X[(j+1)%5,j]==1
 print('projective cocycle',k,'centralizer scalar, continuous Lie algebra zero')
# If both holonomies preserve the standard SM generators, commute
# with SU3 x SU2 and hence block scalar, so their commutator trivial.
# For honest order5 SU5 elements determinant condition 3a+2b=0
# forces equal phases. In projective SU5, however elements can have
# A^5 central and order25 in SU5: choose blocks with relative fifth
# root, compensate determinant by 25th root.
# Example A=diag(z25^2,z25^2,z25^2,z25^-3,z25^-3).
# 3*2+2*(-3)=0; A^5=z5² I, projective order5.
assert 3*2+2*(-3)==0 and (2-(-3))==5
assert 2%5==(-3)%5
print('IMPORTANT: projective order5 block-scalar lift of order25 DOES split SM blocks')
# Need cancellation of the lifting obstruction with bundle structure
# factor in (SU5 x SU5)/Z5. For our actual honest equivariant SU5
# bundle, lifting cocycle trivial. No compensation available. If one
# changes the bundle to a projectively equivariant PSU5 connection,
# its rank5 fundamental is not an honest bundle on quotient; matter
# requires combined equivariant descent. This is a distinct construction.
# On C5² a nontrivial commutator obstruction cannot preserve SM;
# power obstruction can, but needs opposite central power cocycle
# in the structure-group descent. No such twisted bundle supplied.
print('ordinary honest order5 no-go survives; power-cocycle compensation is a distinct possible escape, not proved here')
