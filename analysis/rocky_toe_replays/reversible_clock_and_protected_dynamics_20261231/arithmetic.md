# The Klein frame on exceptional matter: precise symmetry and protection gates

## Scope and parallel reconciliation

This continues the actual 21-direction complex Klein frame and the paired
eight-torsion correspondence from Life v0.137 (72f64eafa80). The latest
parallel c433e70d687 is a reservation on forces-as-repair, Standard Model
paths and clocks. The substantive preceding parallel pass 7ea9958263
finds short exchange histories preserving three nine-state drawers and
45 monomials in their exceptional cubic (27 cross-drawer, 18 within).
It also finds long histories can mix those drawers at unacceptable rates
under the proposed matter identification. We address a different question:
which operators are licensed by the actual arithmetic symmetry, when can
finite symmetry stand in for continuous trinification, and can the added
Klein degree of freedom supply genuine orientation without destroying
continuous protection?

The known cubic and group representations are not new:
see [Chevalley groups of type E6 in the 27-dimensional representation](https://mahalex.net/about/publications/minie6.pdf),
§on the 3A2 model, and the standard triplet quartic in
[The family group PSL(2,7)](https://arxiv.org/abs/0709.1447), Eq. (78).
We independently verify their detailed interaction with the actual coupled
Klein frame. The frozen O_K coordinates and two generators in the
verifier are from the preceding arithmetic certificate; all 168 matrices
are regenerated and checked.

## 1. Finite versus continuous gauge symmetry, exactly

Take three independent complex three-dimensional factors A,B,C. The
supplied 27 register is the standard trinification sum:

    R = Hom(B,A) ⊕ Hom(C,B) ⊕ Hom(A,C).

Write its three 3x3 matrix blocks X,Y,Z. Allow each factor either the
actual Klein group PSL(2,7) or the full continuous SU(3). The action on
the blocks is g_A X g_B†, g_B Y g_C†, g_C Z g_A†.

For the finite case, use the six exact character classes over
O=Z[a], a²−a+2=0. Newton identities compute symmetric-power characters;
averaging over all 216 triples of conjugacy classes, with their class
sizes, gives the invariant count. For the continuous case independently
compute weights of all symmetric powers in SU(3)^3 and extract the
constant coefficient after multiplying by the Weyl denominator.
The holomorphic, multigraded dimensions are:

| Degree | Independent Klein³ | SU(3)³ |
|---|---:|---:|
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 4 | 4 |
| 4 | 3 | 0 |
| 5 | 0 | 0 |

The degree-three invariants have precisely the four multidegrees
(3,0,0), (0,3,0), (0,0,3), (1,1,1). They are det X, det Y, det Z,
tr(XYZ). No new pure cubic coupling is licensed by the finite Klein
symmetry. The degree-four finite invariants are exactly one per isolated
matrix block. Continuous symmetry forbids all three.

For number-conserving invariant operators on n symmetric copies
(the invariants of End(Sym^n R), corresponding to bidegree (n,n)),
the independent calculation gives:

| n | Klein³ | SU(3)³ |
|---|---:|---:|
| 0 | 1 | 1 |
| 1 | 3 | 3 |
| 2 | 18 | 18 |
| 3 | 98 | 83 |
| 4 | 711 | 363 |

Since the continuous commutant is included in the finite one,
equality of dimensions proves equality of operator spaces for one and
two symmetric copies. There are 15 *additional* directions at three
copies and 348 at four. This is not true in arbitrary tensor powers
without the symmetric-copy assumption. Distinguishing the two
mechanisms operationally requires sufficiently collective interactions.

The finite 21-channel frame therefore supplies an exact regime where
low-degree symmetry selection matches continuous trinification. It
does not establish continuous gauge bosons or a route to particle masses.

## 2. What fixes the actual exceptional cubic?

The four permitted cubic coefficients are independent under both
trinification groups. To see what forces the exceptional relationship,
construct the actual off-diagonal epsilon maps of the 27:

For a parameter t=(a,b,c) in A tensor B tensor C,
one of the 27 maps takes X to Z by
(delta Z)_{c,d} = sum_e epsilon(d,a,e) X_{e,b};
cyclically it also takes Y to X and Z to Y with the same coefficient.
Its transpose gives another 27 maps. Add the 24 traceless intra-factor
matrices (eight per SU3).

For the cubic D = u det X + v det Y + w det Z + s tr(XYZ),
one such epsilon map already gives three independent coefficient
equations. Its unique nonzero solution up to scale is (1,1,1,-1).
This reconstructs the classical exceptional cubic

    D(X,Y,Z)=det X+det Y+det Z−tr(XYZ).

Every one of the 78 explicit 27x27 basis matrices preserves D.
All 3,003 pairwise commutators were checked for exact closure
via a rational Gram projection. Moreover the full derivative
matrix acting on all 729 possible infinitesimal 27x27 matrices
has exact rank 651: modular rank at prime 1009 supplies the lower
bound, while the 78 independent generators supply the matching
upper bound. Thus the complete cubic stabilizer Lie algebra has
dimension 78, not just an observed subgroup.

The primitive epsilon and intra-factor off-diagonal generators
both have Hilbert-Schmidt norm squared six in this same conventional
basis. The symmetrized cubic tensor has squared norm 45/6=15/2
(the 45 distinct monomials each occur in six permutations).
If normalized as a three-copy coupling resource, the norm weights
are 2/15 for each individual determinant and 3/5 for the loop.
These are exact representation-dependent normalization ratios,
not measured coupling constants. Actual dynamics must still
generate the simultaneous epsilon exchange maps, and the parallel
proton-stability concern is not eliminated by identifying the cubic.

## 3. Actual new quartic and the protected-copy limit

In the preceding Klein arithmetic the actual 21 norm-two vectors
are columns c_i in the unimodular O-Hermitian form H. Pass to
orthonormal physical coordinates v_i by H^(1/2)c_i/sqrt(2).
The 168 regenerated matrices act by signed permutations on the frame.
The symmetric holomorphic tensor

    T = sum_i v_i ⊗ v_i ⊗ v_i ⊗ v_i

is nonzero and invariant under the finite group because each sign
appears four times. Its exact O-coordinate tensor (scaled by four)
is generated from the actual frame. Its squared Hilbert norm,
computed from the fourth powers of the 21x21 normalized Gram
matrix, is exactly 147/4.

This supplies a concrete invariant on an individual link X:

    Q(X)=sum_{i,j} (<v_i|X|v_j>)^4.

Both ends transform independently by signed permutations, so Q is
a holomorphic Klein³ invariant. Direct O-arithmetic gives
Q(I)=147/4 and Q(P_i)=49/16 for every frame rank-one projector.
At equal Hilbert-Schmidt normalization the ratio between
Q(I/sqrt(3)) and Q(P_i) is exactly 4/3. These are response
ratios of this particular supplied polynomial; it is not a
continuous-gauge-invariant physical potential. Our previous
invariant census proves no nonzero such invariant exists under
continuous SU(3)³.

Contract the tensor T with an input to define an isometry from
the conjugate logical qutrit into Sym³ of three physical qutrits.
The normalized tensor is its four-party Choi ket. It is a genuine
three-copy finite-symmetry code-like channel. The single-party
marginal is I/3 by irreducibility. The two-party marginal is,
exactly,

    rho_12 = Pi_sym / 6 = (I+SWAP)/12.

Proof: the tensor is invariant and symmetric, the two-party
space lies in Sym²3, whose character has norm one (irreducible
dimension six). Schur's lemma fixes its marginal. Independently
we constructed the complete 81-dimensional ket and found maximum
marginal residuals below 6e-16. Thus tracing out two of the three
shares gives the exact single-share channel

    E(rho) = (rho^T + tr(rho) I)/4.

All nine logical matrix units agree numerically below 1e-15.
For a pure input its fidelity to the complex conjugate state
is 1/2, the usual approximate universal conjugation value.
This does not implement an antiunitary on unknown data, and
the symmetric Choi matrix is positive and separable. Most
importantly it is *not erasure-protected*: perfect loss of one
share would require the reference/share joint state to be I/9.
Its actual trace distance from I/9 is 1/3. A product of two
such encoders for one nine-dimensional link yields reference/
one-loss joint state (Pi_sym/6) tensor (Pi_sym/6), whose distance
from I/81 is 5/9. These are strict locality/protection failures,
not approximation errors in the computation.

Nevertheless, the three-copy channel gives a concrete
number-conserving invariant absent from continuous gauge
symmetry. On one link the product of the two three-qutrit
isometries embeds the conjugate nine-dimensional link into
Sym³ of the original link, with rank-nine image projector.
For continuous SU3×SU3, this image lies in the irreducible
Sym³3 tensor Sym³bar3 of dimension 100 (separately symmetric
row and column tensors); a rank-nine projector cannot commute
with that representation. This provides an explicit example
among the additional three-copy finite-only operator directions,
and explains why the finite-specific channel cannot at once
be an exactly continuous-gauge-protected encoding.

## 4. An E6 invariant oriented loop, and its limitations

Place the actual rank-one frame projectors on the three
oriented matrix links, after choosing a common frame. Every
individual determinant vanishes, so their exceptional cubic
is exactly the negative Bargmann loop amplitude:

    D(P_i,P_j,P_k) = −tr(P_i P_j P_k).

The 9,261 ordered triples, including repeated indices, have
imaginary part zero in 6,909 cases and ±sqrt(7)/16 in 1,176
each. The earlier 392 distinct unordered orientation-sensitive
triangles occur in all six orderings here. These imaginary
amplitudes are *invariant* under continuous independent
trinification transformations of the three links, because
the matrix multiplications contract all local gauge actions.
Unlike the quartic anisotropy, this chirality signal does not
require relaxing continuous symmetry. It is invariant under
the full supplied E6 action through D when the three blocks
are allowed to mix, rather than requiring the transformed
blocks to remain rank one.

The natural loop coupling is a trilinear complex amplitude,
not an ordinary one-copy Hermitian quantum observable.
An isolated overall phase of a quantum state is unobservable:
to measure this phase as a three-particle cubic transition
requires a coherent vacuum/reference or an interferometric
relative phase. As a prepared matrix loop of rank-one
projectors the Bargmann response itself is phase-gauge
invariant in the frame vectors. The equal positive and
negative census shows that a conjugation-even Hamiltonian
cannot prefer one sign merely from the loop geometry.
The actual interaction/potential and spontaneous selection
mechanism are open.

## 5. A central-extension obstruction to keeping all orientations

The physical three-mode Klein group can implement the 168
square-det arithmetic matrices. The preceding pass showed
that the two nonsquare lifts square to central -I and cannot
each act as a faithful antiunitary on three complex modes;
its six-mode linear induced representation repaired this
at the cost of doubling the carrier.

There is a further obstruction at exceptional matter. Suppose
the three local centres of these lifted groups act independently
by signs s_A,s_B,s_C on the fundamental carriers. On the
nine-state link matrices, their signs are s_A s_B,
s_B s_C, s_C s_A. Every trace loop is invariant, while every
determinant acquires the sign of its link. We checked all
eight central patterns. Only the two diagonal sign patterns
preserve all four cubic terms simultaneously. In fact the
independent central signs, which are not the Z3 centre of
ordinary SU3, would eliminate all three determinant
couplings, leaving only the loop. Thus the independent full
lift cannot be appended to the known E6 cubic without a
correlated centre restriction, compensating charged fields or
a changed representation. Using three full six-mode carriers
would also give 108 link coordinates, not 27.

We have a concrete distinction between:
- low-degree finite Klein selection matching continuous trinification;
- a fully continuous invariant oriented loop obtained from the frame;
- the finite-only collective quartic tensor and its explicit loss
  channel; and
- a genuine obstruction to independent arithmetic orientation lifts
  in the exceptional 27.

These results sharpen rather than complete the physical theory.
Neither the full exceptional gauge dynamics nor the geometry that
forces a global correlated orientation has been derived.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json
and compare to arithmetic.json. Exact integer/ring identities and
character enumerations supply the proof; numerical results are
explicitly identified as supplementary marginal checks. NumPy
is the only third-party dependency.

Late parallel 6e29d574 (Pass13166) finds that the short tetrahedral
law wins within its 40-law trinification family but loses when rival
SU(6)xSU(2) and SO(10) embeddings compete; a three-edge path determines
color/weak algebra and additional blind-charge conditions fix
hypercharge in the supplied E6 representation. Our explicit finite vs
continuous invariant-space, center and E6 cubic computations do not
select the family, path or physical matter masses; they specify added
operator/protection constraints for any such proposed dynamics.
