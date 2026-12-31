# One Fano exchange generates the quadratic arithmetic of the Klein special fibres

## Scope

Life 0.133/0.134 supplied the actual symplectic Z/8 matrices of the
Jacobian y²=x⁷−x, the signed 336-element logical Pauli action and the
local doubled-register Frobenius comparator. We use those exact
matrices as frozen inputs (not another divisor calculation). The
previous rank-two PGL-invariant Frobenius-odd operator was abstract.
Here we find ordinary one-register exchange energy that performs
its orientation conversion, classify the full low-body invariant
operator space, and connect the actual Fano projector exchange to
both characteristic-two and characteristic-seven Frobenius.

Repo cross-check: facd4c53d43 (Life 0.134), b77f44129e (signed
higher torsion), 0a88749323 (pentagram extension, E6 spread), and
latest parallel a135d4b62ce (entropy/curvature refoliation test).
The parallel tetrahedral-label growth fixes unsigned Pauli
extensions but supplies no signed transport. Its entropy functional
does not in general close the normal algebra. Our construction is
instead a concrete signed local generator, not a curvature functional
or a proof that the growing cells implement this operator.
Primary reference: Elkies, [The Klein Quartic in Number Theory](https://plouffe.fr/OEIS/archive_in_pdf/elkies.pdf),
§1.4 and §3.3, especially (1.22), (3.13), and the reduction
in characteristics 2, 3 and 7. All classical curve and CM results
are cited rather than claimed as original; the operator realization
and exact mod8 intertwiner are the additional calculations.

## 1. Complete local Hamiltonian obstruction and repair

For the actual three group generators, enumerate signed Pauli orbits
by conjugation on a single three-qubit logical register. Exactly
three orbits permit invariant real coefficients: identity, one
21-label signed orbit and one 14-label signed orbit. Their invariant
Hermitian Pauli sums are K21 and K14, with all coefficients ±1
fixed by the orbit of a supplied seed. Each contains a one-site
logical seed, but the full orbit reaches three-site support.
The single-register invariant algebra is exactly span(I,K14,K21);
no nontrivial one- or two-site invariant Hamiltonian exists under
the full supplied group.

The Pauli products on the doubled register are P_a tensor P_b^T.
Conjugation by the group acts on the 4096 labels as a signed
permutation. Every surviving orbit gives a one-dimensional invariant
coefficient space; any orbit with a reversing stabilizer gives zero.
The full doubled invariant space has dimension 34.

The Frobenius comparator from the last pass sends product labels
(a,b) to (b,a) with sign (-1)^(q_F(a)+q_F(b)). Splitting the 34
commuting directions by this involution gives exactly:

| Maximal physical octit support | Frobenius-even | Frobenius-odd |
|---|---:|---:|
| 0 | 1 | 0 |
| 3 | 2 | 2 |
| 6 | 21 | 8 |

Each displayed basis direction has disjoint support in the Pauli
coefficient dictionary from every other basis direction. Hence
cancellation cannot reduce the maximum body size. In particular,
all odd Hamiltonians of body size <=5 are combinations of

    K14 tensor I − I tensor K14^T,
    K21 tensor I − I tensor K21^T.

Both are ordinary single-register Hamiltonian commutators after
vectorization. Genuinely inter-register odd invariant interactions
require all six octits in this exact code projection. The body
lower bound applies to operators on physical octits with arbitrary
onsite degrees, since the supplied physical embedding is a product
of local isometries. It excludes ancilla gadgets and encoded
time-dependent synthesis. Local physical Pauli realization uses
the earlier even octit Weyls; no assumption of local hardware
fault tolerance.

The two low-body Hamiltonians can be generated as the equal sum of
all signed conjugates of a single-site logical Pauli seed. One may
approximate that continuous sum by first-order product formulas
using actual geometric group operations and onsite pulses. This is
a supplied control mechanism; no theorem that uncontrolled native
hopping implements this twirl.

## 2. Two actual Fano projectors explain the invariant energy

The 14-label orbit splits uniquely into two closed sets of seven
nonzero labels, exactly the two conjugate Fano Pauli halves
(the rational/twist subgroups). Among the 3432 possible size-seven
subsets, only these two are closed under binary addition after
adjoining zero. The signed Pauli sums plus identity, divided by 8,
give rank-one projectors P,Q. Independent exact Gaussian-integer
matrix multiplication verifies

    P²=P, Q²=Q, tr(P)=tr(Q)=1,
    PQP=P/8, QPQ=Q/8.

The nonsquare determinant group generators exchange P and Q, and
the square determinant generators preserve each. The actual energy is

    K14=8(P+Q)−2I,
    2K21=14I+6K14−K14².

Consequently K14 has eigenvalues −2 (multiplicity six), 6±2√2,
and K21 has −1 (multiplicity six), 3±6√2. The two Fano vacua are
mutually unbiased; their amplitude overlap is 1/√8. This is a
spectral calculation from signed geometry, not a fitted coupling.

The determinant-character subspace of the doubled operator
register has exactly one Frobenius-even and one Frobenius-odd
direction from the preceding pass. Reconstruct them by exact group
projection: unnormalized Pauli sums E and O have supports 14 and 28.
Direct Gaussian-integer commutators give

    [K14,E]=−4i O,    [K14,O]=8i E,
    [K21,E]=12i O,    [K21,O]=−24i E.

Thus a *single* physical three-octit block with the PGL-invariant
Hamiltonian K14 dynamically rotates its operator space between
the two arithmetic parities. In the normalized E/O basis the
transfer rate is 4√2; an initially even normalized operator has
odd squared Hilbert-Schmidt magnitude sin²(4√2 t), reaching unity
at t=π/(8√2), in the supplied unit coupling. K21 gives the same
transition with three times the opposite signed frequency. The
operator evolution is an ordinary physical unitary conjugation,
not implementation of unknown-data time reversal. This is
coherent orientation transfer; it does not by itself select an
absolute thermodynamic handedness.

## 3. Literal reversal of an exchange order produces √−7

Choose normalized vectors p,q spanning the actual rank-one
projectors with positive real overlap 1/√8. The oriented commutator

    C=i[P,Q]

has nonzero eigenvalues ±√7/8. This follows from the projector
identities, independently checked by exact multiplication
(64[P,Q])³=−448(64[P,Q]). Exchange P and Q and the sign reverses.
A term selecting one C sign breaks determinant duality; a matching
dynamical pseudoscalar could make their product invariant, but that
would be another modeling choice. Under the original antiunitary
(Frobenius fixes both projectors) C is also odd. A real symmetric
Hamiltonian does not prefer one absolute sign merely because this
operator exists.

More strongly, use literal unitary reflections about the two
stabilizer states:

    R_P=I−2P, R_Q=I−2Q, U=R_P R_Q.

Both reflections can be compiled using the three commuting Pauli
checks specifying their stabilizer vacuum and a conditioned phase.
Reversing two exchanges gives U†. On the two-dimensional joint
span define B=8[P,Q]. Direct identities are

    B=2(U−U†),   B²=−7I,
    U+U†=−3I/2,
    U=(−3I+B)/4.

The product is identity on the orthogonal six-dimensional
complement; on the two-plane it has determinant 1 and trace −3/2.
It has infinite order, since the sum of a root of unity and its
inverse is an algebraic integer, whereas −3/2 is not.

The two possible exchange orders are now directly related to the
quadratic imaginary field, not through an analogy of spectra.

## 4. The exact integral lattice and the actual mod8 intertwiner

Use the ordered two-plane basis (p,√2 q). Its Hilbert-space metric,
scaled by two, is the integral Gram matrix

    G = [[2,1],[1,4]],   det G=7.

In this basis the above B and its norm-two companion are exactly

    B = [[1,4],[-2,-1]],
    A = (I+B)/2 = [[1,2],[-1,0]].

Both matrices are integral. Direct matrix identities:

    B² = −7I, B^T G B=7G,
    A²−A+2I=0, A^T G A=2G.

The metric norm form x²+xy+2y² and discriminant −7 are the ring
of integers of Q(√−7), with the generator A of norm two.
This is not an arbitrary choice of a quadratic integer: the
discriminant and the matrices come from the actual two Fano vacua.

Now take three copies of this integral module, each with the
alternating pairing J2=[[0,1],[-1,0]]. The previously computed
actual mod8 Frobenius F of the genus-three Jacobian is
symplectically conjugate to B⊕B⊕B. One concrete witness, in
the prior symplectic coordinates ordered x then z, is

    T=[[0,3,0,1,1,2],
       [0,2,0,7,0,0],
       [0,7,0,0,0,0],
       [0,0,0,3,0,1],
       [0,0,1,0,5,3],
       [1,3,2,1,2,1]].

We found T by choosing successive symplectic pairs (e,f) satisfying
F e=e−2f, F f=4e−f, and orthogonal to all prior pairs. For each
candidate e the 64 possible lifts f of (e−Fe)/2 suffice.
The replay certifies both exact identities modulo 8:

    T^T J T = J2 ⊕ J2 ⊕ J2,
    F T = T(B ⊕ B ⊕ B).

Thus the actual signed octit arithmetic and the commutator of
actual Fano exchanges have a *full paired-matrix* correspondence
on all 8^6 torsion labels, not merely equal eigenvalues.
The symmetric positive physical metric G is not the alternating
Weil pairing J2. Triplication and the lattice realization are
supplied mathematical identifications; we are not deriving three
physical spatial dimensions or a curve isogeny on hardware.
The identity is at eight torsion for Frobenius; it does not
determine the actual (I+F)/2 action on higher torsion because
division by two loses information modulo eight.

## 5. Characteristic two is independently recovered

Elkies §3.3 gives the characteristic polynomial of Frobenius on
the rational S3 Klein model in characteristic two as
(T²−T+2)^3. This is precisely the characteristic polynomial of
A⊕A⊕A derived from the exchange. Independently reduce equation
(1.22) modulo 2:

    x⁴+y⁴+z⁴ + x²y²+y²z²+z²x² + xyz(x+y+z)=0.

Enumerate every projective point over F_(2^m), m=1,...,8,
using independently verified finite-field multiplication tables.
The curve's exact point counts and the values

    2^m+1−3 tr(A^m)

agree in every case:

| m | point count |
|---|---:|
|1|0|
|2|14|
|3|24|
|4|14|
|5|0|
|6|38|
|7|168|
|8|350|

These are known curve counts, now derived anew from the specific
exchange matrix A. The norm polynomial A²−A+2 splits over F2,
is irreducible over F3, and has a repeated root 4 over F7,
recovering the split/inert/ramified distinction highlighted by
Elkies. The characteristic-three Klein fibre is known to be
isomorphic to the Fermat quartic over the appropriate field and
has scalar Frobenius −3 over F9; that scalar is not another
independently discovered orientation step in this model.

## 6. A modest but real quantum implementation of the similarities

The norm-two operator is also a linear combination of the actual
exchange product:

    A = 2(I+U) on the two-plane.

One coherent binary path control, with Hadamard preparation and
postselection, implements (I+U)/2. On the two-plane this is A/4,
a uniform success probability 1/8. Likewise the combination
(U−U†)/2=B/4 has uniform success 7/16 on that plane and
annihilates its complement. Exact integer matrix identities
verify both probabilities and no input dependence within the
plane. After normalization these are unitary rotations on the
real Hilbert plane. They are not the raw integral arithmetic
maps on a finite state register, nor deterministic antiunitaries.
The physical implementations of stabilizer reflections, coherent
controls and postselection remain supplied resources. No
circuit-level noise certificate is claimed.

This supplies a definite chain: signed Fano stabilizer geometry
→ two native exchange operations → order-sensitive commutator
→ discriminant minus seven → norm-two companion → exactly
the two Klein special-fibre Frobenius structures. The distinction
between the new exact matrix correspondence and a physical TOE
is essential; neither autonomous schedules, spatial geometry,
nor physical constants have been derived.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json
and compare to arithmetic.json. NumPy is the sole dependency.
All central orbit, matrix, curve and lattice checks are exact;
the numerical eigenvalue comparison is only a supplementary check.
