# Complementary quartics make a new characteristic-seven code

## Archaeology and literature

The repository already established the binary Klein quadric, Conwell
heptads, finite Radon/ruling transforms, Grassmann evaluation codes,
binary CSS [[35,14,3]] and [[28,15,3]], 30 E8 Hamming lifts, and the
distinct ternary Gaussian Pascal [[35,7,6]] code. We do not claim these
as new. We searched Klein quadric, Plucker/Plücker codes, Q+(5,2),
Grassmannian codes, Klein AG code, Klein/toroidal, twistor/Klein and
Reed Solomon/Grassmann separately. Key earlier material:
- analysis/w33_BREAKTHROUGH_41_PG32_klein_quadric_audit.py
- analysis/w33_BREAKTHROUGH_42_grassmann_ag_codes_substrate.py
- analysis/w33_BREAKTHROUGH_45_klein_quartic_ag_codes.py
- analysis/2026-10-28_twistor_klein_AG_CSS_six_frontiers.md
- analysis/2026-10-29_klein_e8_hamming_twistor_transform.md
- analysis/2026-10-29_conwell_k8_erasure_radon_five_frontiers.md
- analysis/PASS7001_7016_bent_biplane_klein.md
- analysis/TOE_20261204_PASCAL_INCIDENCE_QUTRIT.md
- analysis/2026-10-29_doily_polarity_twistor_involution.md
- analysis/rocky_toe_replays/plucker_pascal_regular_matter_20261223/PLUCKER_CURVATURE.md

The October packet already explicitly distinguishes Klein quadric
from Klein quartic (curve), and finite incidence from the actual
Penrose transform. Classical external work: Nogin, *Codes associated
to Grassmannians*, https://www.researchgate.net/profile/Dmitrii-Nogin-2/publication/245681409_Codes_associated_to_Grassmannians/links/00b7d53c7b444ea3fc000000/Codes-associated-to-Grassmannians.pdf ;
Saniga, https://www.mdpi.com/2227-7390/3/2/481 ;
Adamo et al., https://pmc.ncbi.nlm.nih.gov/articles/PMC5666237/ .
None of these standard Grassmann codes is the following factorization
construction. We make no priority claim for the abstract algebraic variety.

## 1. Complementary branch quartics

Use the eight actual torus parameters 0,1,infinity,2,6,4,3,5 established
in Life 0.131. For each four-subset S of P^1(F7), normalized homogeneous
quartic f_S is the product of (X-tY) for finite t and Y for infinity.
For its complement T, f_S f_T = F = X^7 Y - X Y^7. There are 35 unordered
factorizations. They are the same abstract labels as the binary Klein
points, but here we represent them in characteristic seven.

Let V=Sym^4(F7^2). Each factorization gives w_S=f_S f_T in Sym^2 V
(the symbolic symmetric product, not multiplication into Sym^8).
Its image under the multiplication map is F. In coordinates use
15 monomials e_i e_j, i<=j. This defines a 35-point set spanning a
seven-dimensional linear space and a six-dimensional affine space,
the fiber of multiplication over F (kernel dimension six).
The symmetric matrix corresponding to w has off-diagonal entries
one-half the coefficient and diagonal entries the coefficient.
Every 4+4 partition has the classical binary quartic invariant I
or J zero, respectively equianharmonic/harmonic, yielding the
14 and 21 points.

For A in GL2(7), F(A[X,Y])=det(A)F. Thus determinant-normalized
Sym^2(Sym^4 A) acts on the affine fiber. Scalar matrices act trivially
since F7* has order six. The three elementary substitutions used
in the verifier generate the 336 permutations PGL2(7).

A striking obstruction: there is no translation-invariant origin
in the full affine fiber. The linear equations for w to be fixed
by X->X+Y and to map to F have coefficient rank13 and augmented
rank14. Thus this affine realization is genuinely non-split under
the order-seven action, even before demanding full PGL symmetry.

## 2. Recover the actual Heawood geometry by matrix rank, and a midpoint proof

Among all 595 distinct unordered pairs of points, the difference
of symmetric matrices has rank three exactly 63 times and rank
four 532 times. Compare with the actual mapped vertices and edges
frozen by the preceding independent torus/graph construction.
Every rank-three pair is exactly one of:
- the 21 adjacent vertex pairs,
- the 42 vertex-edge incidences.

No other difference has rank three. Thus purely symbolic quartic
factorization geometry reconstructs the Heawood graph with a triangle
on each edge. Stronger, the 21 harmonic points are literally the
midpoints of their two equianharmonic endpoints over F7:
2 w_edge = w_vertex1 + w_vertex2.
All 6545 triples were checked; exactly these 21 are collinear.
The result is much stronger than knowing the binary 35-point
incidence geometry: a characteristic-seven additive coordinate
representation has been recovered with the same actual graph.

## 3. Evaluation code and genuine stabilizer memories

Choose seven independent linear coordinate rows. Evaluate their
F7 combinations on these 35 tensors. All 7^7=823543 words give
the exact [35,7,14]_7 linear code, with 6 minimum words supported on
precisely the 14 vertex positions; the edge-only restriction has
rank6 and distance12, vertex-only restriction rank7 and distance6.
This is a projective-system code from the factorization locus, not
the standard [35,6,16]_2 Grassmann code. The dual has distance3
because all columns are projectively distinct and there are exactly
21 collinear triples. The midpoint provides local three-site dual
checks directly from the Heawood geometry.

For the resulting check matrix G, GG^T has rank5 and the nondegenerate
principal 5x5 determinant of -GG^T is 3 (nonsquare in F7).
Hence completing G by additional columns B satisfying BB^T=-GG^T
needs at least six columns: five could only work if the determinant
were square, and rank requires at least five. The certificate gives
a six-column solution with no repeated projective columns or zeros.

The resulting self-orthogonal seven-row matrix defines CSS
[[41,27,3]]_7. Both check types use the same matrix. Distance is
exactly three: distinct projective columns rule out dual weights
one and two, a midpoint relation gives a weight-three dual word,
and no nonzero check row combination has weight below 14 on the
original 35 positions, so that dual word is not a stabilizer.

This minimally extended code cannot retain the order-seven translation
as an orthogonal signed-permutation on the extra columns: a group
of signed permutations on six positions has order not divisible by 7,
so the translation would fix each new column. Its fixed subspace
has dimension two, insufficient for rank5 cancellation. One explicit
seven-column orbit of the translation does cancel Gram exactly,
giving [[42,28,3]]_7. The 7-column extension is thus minimal
under this explicit signed-coordinate covariance.

Finally a full PGL-equivariant 14-column appended orbit cancels
Gram, has distinct nonzero projective columns and is equivariantly
identified with the actual 14 Heawood vertices by stabilizer equality.
All 336 permutation/signed-permutation checks pass.
This yields [[49,35,3]]_7, which preserves the full eight-torus group
on its 35+14 physical addresses. A complete orbit census on all
137257 projective points of the seven-dimensional representation
gives precisely one fixed projective line and one orbit of eight
points below size14. This latter becomes 24 points modulo sign; its
monomial multipliers are not restricted to ±1. Thus fewer than 14
extra addresses preserving the full induced signed-permutation
action could use only fixed-line columns and cannot cancel the
rank-five Gram. This proves minimality within that specific
extension model, not a general quantum coding bound. The shared
PGL action is an actual code automorphism, not a proposed physical
hardware symmetry.

The three CSS codes are mathematical septit memories; no hardware
measurement circuit or threshold has been obtained. In particular
the original binary/ternary codes from prior work are different.
The number 49 is an output of the symmetry requirement, not a
chosen target or proof of physics.

Replay: OPENBLAS_NUM_THREADS=1 python klein.py > replay.json.
Every rank, weight and orbit calculation is exact modulo seven.
