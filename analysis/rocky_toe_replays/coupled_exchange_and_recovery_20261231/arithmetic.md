# Fully coupled Fano–Klein arithmetic: an exact 21-channel quantum frame

## Scope and sources

This extends Life 0.135's actual Fano projector commutator and
norm-2/norm-7 arithmetic (f3a247d0b77), the preceding higher-torsion
mod8 Jacobian matrices, and the septit winding geometry. Earlier
results matched the full mod8 Frobenius to three separate exchange
planes but did not determine the high-bit action of its norm-two
companion, or couple the planes into the irreducible complex Klein
representation.

We checked the latest parallel reservation f0ddb25e: clocks,
trinification, noise/vacuum energy, star growth, light gap. It is
a reservation without a substantive diff at lookup; we do not
claim results from it. Our construction is complementary to the
previous local growth and entropy-curvature work. The underlying
Klein complex/Hermitian lattice is classical. Primary references:
Elkies, [The Klein Quartic in Number Theory](https://plouffe.fr/OEIS/archive_in_pdf/elkies.pdf),
§1.4, §2.1, §3.3; Pokora and Róe, [The 21 reducible polars of
Klein's quartic](https://arxiv.org/abs/1803.06411). The latter
distinguishes the fixed line/hyperplane of an involution from its
fixed normal point. Our actual rank-one quantum directions are
normal vectors, not physical classical lines in space.

## 1. All norm-two high bits fixed

Let F denote the actual six-dimensional mod8 arithmetic Frobenius
from the previous divisor calculation. The geometric endomorphism
pi satisfies pi²=−7 and, since its action on J[2] is identity,
(pi+1) kills J[2]. In odd characteristic it factors uniquely
through multiplication by two, giving the actual Jacobian
endomorphism a=(1+pi)/2. It obeys

    a²−a+2=0, a†=1−a,

where dagger is the adjoint with respect to the principal
polarization. Square-determinant Möbius lifts centralize a;
nonsquare lifts send a to 1−a (since they send pi to −pi);
these identities follow from the curve lift formula and
Galois conjugation, also explaining the earlier mod8 identity.

Knowing F modulo eight only determines a modulo four. Write
a=A0+4X with X binary, and impose these polynomial, symplectic
adjoint, and three generator covariance identities modulo eight.
The correction equations are linear over F2. All 36 unknown
bits are fixed by a consistent rank-36 system. Frozen exact
matrix A and witness T are provided. T has both the required
alternating-pairing identity and

    A T = T (A_pair ⊕ A_pair ⊕ A_pair) mod8,
    A_pair=[[1,2],[-1,0]].

This T is new: the earlier T that intertwined F did not
intertwine A. Thus the complete mod8 norm-two action is
identified from the structural endomorphism laws, not by
dividing a representative matrix entrywise.

The two roots of x²−x+2 modulo eight are 3 and 6, distinct
by a unit. They give complementary rank-three primitive
eigenmodules via E3=5(A−6I), E6=I−E3. Both are isotropic for
the actual Weil pairing. Square determinant lifts preserve
each, nonsquare lifts exchange them.

## 2. The coupled three-dimensional quantum representation

The previous actual curve automorphisms generate 672 matrices.
The normal closure of an order-seven generator gives a subgroup
of size 168, with 48 order-seven conjugates and the PSL(2,7)
order census (1,21,56,42,48) at orders 1,2,3,4,7.
Restrict all of these genuine matrices to the A=3 eigenspace.

The traces (mod8), together with the element orders, identify the
ordinary 3-dimensional Klein character in the ring O=Z[a],
a²−a+2=0. Its values in the two order-seven conjugacy classes
are a−1 and −a. With ordinary complex root a=(1+i√7)/2,
these have different imaginary parts; the other character
values are 3,−1,0,1.

Now select an actual involution t and denote its rank-one fixed
projection in the characteristic-zero representation by P_t.
Every other involution is g_i t g_i^{-1}; choose one actual
g_i for each normal direction. The exact Gram matrix of the
21 unnormalized norm-two vectors has entries

    G2_ij = chi(g_i^{-1}g_j)+chi(t g_i^{-1}g_j),

using P_t=(I+rho(t))/2. This expression is computed in O from
the actual arithmetic group, with no fitted phases or coupling
matrix.

The first three vectors in the constructed ordering already
give a unimodular triple:

    H = [[2, 1−a, −a],
         [a, 2, 1−a],
         [a−1, a, 2]],    determinant H=1.

The 21 frame coordinates C=H^{-1}G2_basis lie entirely in O.
Verify C† H C=G2 exactly. The 168 group elements act through
explicit 3×3 O matrices constructed by the action on these
normal vectors. The stabilizer acts on the one-dimensional
fixed line by ±1, determined by the same character average.
All matrices have determinant one, preserve H, and intertwine
the entire 21-vector frame. This independently reconstructs
the classical Klein Hermitian lattice in a concrete basis.

The corresponding real rank-six metric (twice the norm,
so integral) has determinant 343. Positive definiteness
follows from its exact principal minors. By bounding each
integer coordinate with the inverse Gram diagonal, the full
norm-at-most-two search reduces to 3,375 integer points.
No norm-one vector exists; all 42 norm-two vectors are
exactly the signed 21 frame vectors. Thus no other directions
of the same geometric energy were discarded.

To verify beyond equal characters, solve the actual mod8
matrix intertwiner equations against this O representation
evaluated at a=3. Their mod2 rank is eight, giving precisely
one nonzero solution direction, which lifts through mod4 and
mod8. The resulting invertible X has

    X=[[0,3,3],[6,6,7],[7,6,1]].

Every one of the 168 actual restricted automorphisms passes
the matrix identity. No independent numerical unitary
similarity fit is used. Complex physical qutrit gates are
obtained by an orthonormal change of basis from H; this is
a supplied three-mode Hilbert-space realization, not a claim
that the earlier eight-state logical register is a qutrit.

## 3. Complete six-dimensional arithmetic bridge

The two split eigenmodules are dual under the Weil pairing.
Use the rank-three X intertwiner on A=3; the complementary
A=6 basis is uniquely paired against it to match the
alternating form obtained as the coefficient of a in
the O-valued Hermitian inner product.

In the O-basis ordered (1,a) at each coordinate, this form
J_H is an exact integral unimodular skew matrix. The
complete linear map from the coupled O-lattice reduced
mod8 to the actual six-dimensional eight-torsion is

    Phi=[[6,5,2,6,5,2],
         [6,1,4,3,0,2],
         [1,1,5,4,2,1],
         [2,2,6,4,2,1],
         [6,1,6,1,1,2],
         [0,0,3,0,7,5]].

Independent exact calculations certify

    Phi^T J Phi=J_H,
    A Phi=Phi M_a,
    g Phi=Phi rho_O(g)

modulo eight for all 168 actual square-det PSL transformations,
where M_a is the integral multiplication-by-a matrix, and
rho_O is written in six real integer coordinates. Thus
F=2A−I is also intertwined. This is a full additive,
paired-module and group-action correspondence on all
8^6=262144 labels, with a *coupled* Hermitian metric,
rather than three unrelated scalar spectral matches.

The same abstract normal direction has an actual Fano incident
flag at characteristic two: a nonidentity rank-one
transvection's difference from identity specifies its image
point and kernel line. At the ramified prime a=4 mod7 the
21 vectors give the 21 square-norm projective directions
of H_7. Of all 57 projective directions, exactly 8 are
isotropic and 28 have nonsquare norm. All 21 flags/lines
are distinct and 3,528 full group-equivariance identities
pass across these two reductions. This realizes the actual
cross-prime 21-channel map rather than a counts-only match.
The classical split/ramified representation theory itself
is known; the additional result is the explicit identification
with this divisor-derived eight-torsion and physical frame.

## 4. Fixed geometric coupling ratios and orientation witness

Normalize each norm-two frame vector to norm one and let P_i
be its rank-one projector. Across all 210 unordered distinct
pairs the squared overlaps are exactly

    0: 42 pairs; 1/4: 84 pairs; 1/2: 84 pairs.

For example a sequential projection exchange realizes these
transition probabilities, and a hopping model using a common
coefficient times the signed overlap has amplitude ratios
0 : 1/2 : 1/sqrt(2). The ratio sqrt(2) is geometric, not
fitted. The common physical interaction coefficient and the
choice of exchange dynamics are still supplied; these
numbers are not observed particle couplings.

The gauge-invariant triple loop amplitude is
tr(P_i P_j P_k) = (G2_ij G2_jk G2_ki)/8.
Across all 1,330 unordered triples in the fixed coordinate
orientation:
- 938 have zero imaginary part;
- 196 have imaginary part +sqrt(7)/16;
- 196 have imaginary part -sqrt(7)/16.

Thus the oriented commutator response i tr(P_k[P_i,P_j])
has nonzero magnitude exactly sqrt(7)/8 for all 392
orientation-sensitive triples, identical to the previous
isolated Fano-pair chirality magnitude. Field conjugation
reverses the signs; pair transition probabilities cannot
resolve this orientation, but triple loops can. This gives
a quantitative experimental target for a supplied 3-mode
interferometric implementation: any phase gauge leaves
these loop products fixed. It also falsifies uniform
replacement of all overlaps by real positive amplitudes.
The balanced census is evidence against spontaneous absolute
orientation selection by the symmetric geometry alone.

## 5. Exact qutrit measurement, but no symmetry-selected splitting

Let W=4|G_normalized|². It has diagonal four, row sum 28,
and the exact relation

    W²−7W=28 J_21.

Consequently its eigenvalues are 28 (once), 7 (eight),
and zero (twelve). The 21 projectors sum to 7I and
span the full nine-dimensional real Hermitian operator
space, forming a complex projective 2-design. The effects
E_i=P_i/7 are an informationally complete qutrit POVM.
The reconstruction and discarded-outcome Lüders channel are

    rho=4 sum_i p_i P_i − I,
    E(rho)=(rho + tr(rho) I)/4.

The second identity follows from the frame operator
eigenvalues seven on identity and 7/4 on the traceless
space. Thus a specific supplied measurement/update has
traceless contraction factor 1/4, a parameter-free
information loss law. Its inverse amplifies traceless
statistical errors by four; this is not error correction
of an unknown state. The unitary continuous generators
iP_i span u(3), but the all-channel equally weighted
static Hamiltonian is exactly proportional to identity.
Therefore bare full-symmetry equal coupling cannot
generate physical mass splittings, despite the nontrivial
pair and triple structure. Symmetry breaking or another
degree of freedom is necessary.

## 6. Full lifted orientation cannot be a single qutrit

The actual two nonsquare lifts in the stored 672 group
each square to the central −I. If a physical three-mode
representation were to implement one as a conjugate-linear
unitary UK while preserving the central action, its
square would be U U*, with determinant |det U|²=1.
But det(−I_3)=−1. This is impossible, irrespective of
phase convention. Consequently the actual full arithmetic
orientation lift cannot faithfully act as antiunitaries
on the single three-mode representation preserving the
centre. The classical conjugate-linear action of the
Klein lattice automorphism group may factor through a
different central extension; it is not a counterexample
to this specific arithmetic relation.

A concrete doubled repair exists: induce the complex
unitary representation of the order-336 subgroup
PSL×centre (centre acting by −I) to the full group
of order 672, using the two cosets I and one nonsquare
lift. We build the explicit six-complex-mode matrices
with block metric H⊕H; the nonsquare exchanges the two
rank-three sectors with one negative sign. Every matrix
preserves this metric; all 672 are distinct, and 2,016
exact multiplication identities with the three actual
generators pass. Hence the full arithmetic symmetry
admits a faithful ordinary *linear* doubled physical
unitary realization, with no forbidden unknown-state
antiunitary. This is a model of a doubled orientation
register, not an assumption that nature realizes six
physical modes, nor a mechanism selecting chirality.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json
and compare to arithmetic.json. The sole dependency is NumPy.
All ring computations, intertwiners, pair/loop amplitudes,
frame identities and finite norm enumeration use exact integer
arithmetic. Ordinary floating determinant is used only when
locating odd pivots of small matrices (subsequent modular
identities explicitly verify them). Nothing here derives
an autonomous interaction schedule, fundamental constants,
the full gravitational constraint algebra, or a physical TOE.

Late parallel reconciliation: completed Pass 13165 (7ea9958) maps
the ten pentagram **E6 weight reflections** to three nine-state
trinification sectors under the six short gates. This is a different
27-dimensional permutation representation from our faithful coupled
three-/six-mode Klein arithmetic. The 21 normal-line frame and its
mod8 Jacobian bridge do not assign a physical generation or Standard
Model representation to those three blocks. The companion trini
certificate tests the hidden block memory and finite return schedule.
