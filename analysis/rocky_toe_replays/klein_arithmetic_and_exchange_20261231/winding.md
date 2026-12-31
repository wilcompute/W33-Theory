# A two-characteristic winding geometry: the Klein reduction, dual Fano arithmetic, and local collective exchange

## Results and provenances

The previous `winding.py` in the prime-seven winding packet constructed the Heawood cycle Gram G=C^T C mod 7, with radical dimension 5 and image dimension 3. Eight torus planes quotient by im G to the projective Reed–Solomon [8,5,4]_7 quartic code; their 70 four-subset annihilators have harmonic and equianharmonic cross-ratios. `tetra.py` in the preceding packet had identified the 35 complementary four-subset partitions with PG(3,2) lines/Klein quadric, and 28 pairs with optical antiflags and Pauli bilinear labels.

Repository searches ("Heawood hyperelliptic Jacobian", "Klein Jacobian y^2 x^7", "toroidal conic winding", "Klein quartic maximal genus 3", "Heawood Reed Solomon") locate prior work on the genus-3 Klein quartic, shared PSL(2,7), and its geometry/coding connections: `analysis/w33_klein_quartic_genus3.py`, `analysis/w33_MCCI_MCCX_heawood_szilassi_symmetry_cascade.py`, `analysis/w33_macbeath_hexagon_functor.py`. Other prior work studied a genus-six Jacobian and Torelli obstructions (`analysis/W33_GENUS_SIX_EXECUTED_FIVE.md`, `analysis/W33_K12_GENUS_POLARIZATION.md`). This pass does not assert historical novelty for established arithmetic geometry. It makes new explicit connections among the measured graph winding modules, quartic code, neutral loop translators, and finite reduction.

**Key literature bridge:** Elkies, *The Klein Quartic in Number Theory* (1999), pp. 82–83 eqs. (3.22),(3.23), https://uat-library.msri.org/books/Book35/files/elkies.pdf , describes Serre's result that the Klein quartic acquires good reduction at seven over a ramified extension, with special fiber exactly

    H: y² = x⁷−x.

The degeneration of the plane equation toward a double conic is distinct from the smooth special fiber. Poonen, Schaefer, Stoll, *Twists of X(7) and primitive solutions to x²+y³=z⁷*, Duke Math. J. 137 (2007), Proposition 11.1, pp. 25–26 of preprint, https://klein.mit.edu/~poonen/papers/pss.pdf and https://doi.org/10.1215/S0012-7094-07-13714-1, gives the exact characteristic-zero bridge: the 24 ordinary flexes partition into eight triples (triangles) that specialize to the eight hyperelliptic branch points, and their 2-torsion differences specialize isomorphically with Weil pairing preserved. The actual Klein quartic over characteristic zero is not itself hyperelliptic, and its abstract genus-three topology is not identified with a physical torus.

## 1. Two representations of the torus winding module on the same eight tags

The prime-seven prior certificate gives the quotient map N^T, where columns of N span the radical of G, and identifies the eight projected winding lines with

    (1,t,t²,t³,t⁴), t in F7, together with (0,0,0,0,1).

The prior tags in canonical sorted face-system order are (0,1,infinity,2,6,4,3,5). Independently reconstruct all 16,384 rotation systems and eight flat tori. This time examine the complementary side of the same projection:

    W_i intersect im(G mod 7).

Every intersection is one-dimensional. Using the first independent three Gram columns as a basis H, the transform

    U = [[1,0,0],[4,4,3],[0,2,1]]

takes these eight intersection lines to (1,t,t²) and (0,0,1), with **exactly the same torus tags** as the five-dimensional quartic. Thus there is a rational normal conic in the simultaneously charge-neutral space, and the previous rational normal quartic in the charge quotient. The curve H above has the same branch tags on the canonical conic of the Klein special fiber, so both arithmetic representations are on the same projective line. More explicitly, the genus-three holomorphic differential basis dx/y, x dx/y, x² dx/y realizes the canonical conic through [1:x:x²]; at infinity the third differential is nonvanishing. The neutral winding lines are therefore projectively identified with the canonical images of the eight rational Weierstrass points. The quartic module arises by the corresponding degree-four polynomial evaluation, rather than an independent assignment of coordinates.

## 2. The 28 local charge-neutral hex loops are the 28 exterior conic points

A physical signed oriented six-cycle shifts the chord field by G times its chord-cycle vector. This preserves every one of the five bicycle charges. Enumerate all 28 graph hexagons; each has a distinct projective image in the neutral 3-space. Under U, these images are exactly intersections of two distinct conic tangents. For finite tag t the tangent has equation t²X−2tY+Z=0; infinity has X=0. All 28 tangent intersections are obtained, supplying an explicit correspondence with unordered pairs of tori.

An extra graph-theoretic test: remove the vertices of any of these 28 hexagons. The induced complementary graph on eight vertices consists exactly of three disjoint length-three paths with shared endpoints, the unique nonincident point and block. All 84 paths and 28 endpoint pairs verified. Thus the same pair label has **both a concrete local neutral hexagonal exchange and the complementary optical three-path interference network**. This is still a label and dynamical-exchange correspondence, not an equality of their observable operator algebras or a noncommuting quantum gate.

Support census in the full physical 21-link space: let D=(C N)^T be the five simultaneous charge columns. For an edge set S one obtains all neutral shifts from ker(D restricted to S), then removes gauge-trivial translations by mapping through C^T.

| Size | Nontrivial neutral supports (arbitrary) | Connected full nonzero supports |
|---:|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 1050 | 0 |
| 6 | connected only tested | 532 |

At size six the 532 supports are 504 simple length-six paths and 28 hexagons. Their full-support translations generate rank three, with exactly the same 28 projective labels as the hexagons. The arbitrary (not necessarily connected) five-edge solutions are genuine but do not form a connected local support. Complete connected enumeration at size six does not infer a lower bound for all possible alternative nonlocal interactions.

## 3. Local token exchange induces all neutral translations without a global penalty

Since CN is both a cycle and a mod-seven cut, solve B^T Phi=CN, where Phi is a 14x5 vertex-potential array (root-fixed representatives). Verify BB^T Phi=0. Consider a mobile token at vertex v and the joint conserved charge

    Q_tot = N^T x + Phi(v).

The local edge hop from point u to block v moves the token and translates the gauge field by +C_e in chord coordinates; reverse hop subtracts C_e. The five gauge charge changes are precisely Phi(u)−Phi(v). Every hop hence conserves Q_tot, automatically and without choosing a numerical charge penalty, given this reciprocal hop rule. The shift commutes with ordinary additive gauge changes on link coordinates. The token charge labels vary with position; this is a specified local kinetic rule and not yet a proof that a physical elementary field must implement it. A single bare electric shift in the absence of token compensation does not conserve the five charges.

Now pin the token at one vertex by giving every other vertex energy Delta. The Hamiltonian is minus h times the local reciprocal hopping plus this on-site energy. A closed excursion returning to the pin preserves the *bare* gauge charge again. The graph girth is six: shorter closed walks have zero net oriented chain and hence do not translate the field. At leading nontrivial order six, each oriented shortest hexagon through the root contributes -h⁶/Delta⁵ times its neutral translation. There are twelve such hexagons at each vertex and their translation labels span all three neutral dimensions; verified for all fourteen roots. Thus one supplied local pinned carrier yields complete neutral-sector connectivity in its sixth-order effective exchange.

Resolve any fixed-total-charge sector (dimension 14 * 7³ = 4802). A reference tree path from the pin to each vertex trivializes the variable fiber, leaving a 343-dimensional abelian translation fiber. In its Fourier basis the exact Hamiltonian consists of 343 matrices of size 14. All were diagonalized. The leading band differences from trivial character are

    E(k)-E(0) = 2 h⁶/Delta⁵ Σ_{12 root hexagons c} (1−cos(2π k·g_c/7))
                + O(h⁸/Delta⁷),

where g_c are neutral coordinates of the oriented loop. Bipartite hopping excludes odd orders. The leading coefficient ranges over a finite positive spectrum apart from the zero mode. At Delta=1:

| h | Maximum relative discrepancy of predicted nonzero band | Exact first gap |
|---:|---:|---:|
| .100 | .0749611 | 1.13172466e−5 |
| .065 | .0327289 | 8.76445808e−7 |
| .040 | .0125867 | 4.81862066e−8 |
| .025 | .00494526 | 2.88532737e−9 |

The gap/h⁶ approaches the certificate's leading value 11.8532479814; leading full bandwidth/h⁶ is 34.7680858865. This is a model-scoped exchange Hamiltonian with an explicit on-site pin and ancillary token, not a derivation of electromagnetic dynamics, continuum gravity, or an externally prescribed charge projector. Intermediate states carry the displaced gauge charge on the mobile token. All six-loop translations commute as an abelian group; the equality of labels with Pauli bilinears does not establish their anticommutation.

## 4. Rational curve, Klein torsion and the algebraic-geometric winding code

The curve H:y²=x⁷−x has genus 3 (separable polynomial of degree seven). Its eight F7-rational points are exactly the finite roots and infinity. In F49 choose i²=−1. For each x not in F7, x⁷−x is nonzero trace-zero, hence is i times an element of F7*, and all such elements are squares in F49. Thus #H(F49)=8+2*42=92, attaining the genus-three Hasse upper bound. Explicit field arithmetic verifies this count. See Elkies Eq. (3.22), which also describes the same maximality.

At infinity x has pole order 2 and y pole order 7. The Riemann–Roch space L(8∞) has basis 1,x,x²,x³,x⁴,y by pole orders and Riemann–Roch dimension six. Its line-bundle evaluation at the eight branch points (at ∞ use local trivialization of O(8∞)) has kernel spanned by y: y vanishes at the seven finite branch points and has pole order strictly less than eight. The other five basis sections yield quartic evaluation with leading coefficient at infinity. Thus the projective RS[8,5,4] from actual toroidal winding module is exactly this algebraic-geometric evaluation code, up to column trivialization/scale. The classical elliptic/hyperelliptic curve and its evaluation-code principles are established mathematics, but the identification with the actual winding modules and the accompanying dynamics are the new calculations here.

For the same eight labels the 2-torsion of J(H) is even subsets of branch points modulo complement, with Weil pairing (-1)^|S∩T|. This gives all 64 three-qubit Pauli labels and the same quadratic refinement q(S)=|S|/2 mod2 (36 zeros including identity and 28 ones). The 35 nonzero isotropic labels are the previous Klein quadric lines. Poonen–Schaefer–Stoll Prop. 11.1 identifies this pairing directly with the characteristic-zero Klein triangles under prime-seven good reduction. We independently verified all 4096 binary-subset additions using actual Mumford divisor arithmetic and all 4096 polar identities. The Weil pairing formula itself is the established theorem, rather than a numerical calculation of rational functions.

## 5. Actual Jacobian halving distinguishes the Fano point and line planes

Enumerate every reduced Mumford divisor (u,v) with u monic of degree ≤3, deg v<deg u, and u | y² model polynomial minus v². The complete count over F7 is 512. Applying exact Cantor doubling gives the order census

    1 of order 1; 63 of order 2; 448 of order 4.

Hence J(H)(F7) ≅ Z4³ × Z2³. The image of doubling has order eight: a three-dimensional subgroup L+ = 2 J(H)(F7) of J(H)[2].

Repeat the complete Mumford enumeration for the nonsquare quadratic twist H−:y²=−(x⁷−x), with 512 classes. Both models have exactly the same binary branch labels. Its doubling image L− also has order eight. In the common 2-torsion labels these two spaces are disjoint except zero, both isotropic for the Weil pairing and totally singular for q. Consequently

    J(H)[2] = L+ direct_sum L−.

The nonsquare Möbius involution x→−x exchanges the two sets, also checked exactly. Under the actual neutral-hex/conic pair map, every one of the 28 nonsingular pair labels splits uniquely into a+b with a in L+, b in L−. Its complementary optical endpoints give a unique graph point label for a and graph block label for b. All 28 give consistent assignments of the seven nonzero a to vertices 0..6 and the seven nonzero b to 7..13. Independent of the earlier graph partition dictionary, all 49 pairings now satisfy

    Weil exponent <a,b> = 0 exactly when the point/line are incident in the Heawood graph.

Thus the two Fano planes emerge as the rational halving subspaces of a Klein special fiber and its twist, with the 21 incident mixed sums and 14 pure labels comprising the 35 Klein points, and the 28 nonincident mixed sums comprising the 28 complementary hex/optical pair labels. This supplies an arithmetic counterpart to the actual Császár–Szilassi vertex/face duality; it does not identify the physical toroidal surface with this genus-three curve.

## 6. Four-torus quartic factors and the orientation double cover

For each 4-subset S form the homogeneous quartic F_S having those four roots in P¹(F7), normalized with finite roots factors X−tY and infinity factor Y. All 70 products satisfy

    F_S F_(complement S) = X⁷Y−XY⁷.

The two cross-ratio types can be recognized by the classical binary-quartic invariants (see classical definitions e.g. Fisher, https://doi.org/10.1007/s40993-022-00376-z). If F=aX⁴+bX³Y+cX²Y²+dXY³+eY⁴, use I=12ae−3bd+c², J=72ace+9bcd−27ad²−27eb²−2c³. Direct mod-seven computation gives:

* 42 harmonic subsets: I≠0, J=0, j=1728 (=6 mod7). The genus-one four-branch covers each have 8 F7 points.
* 28 equianharmonic subsets: I=0, J≠0, j=0. For the chosen normalized quartics 21 have 12 F7 points and seven have four; the count depends on twist normalization.

These classes are exactly the prior saturated rank-seven and index-seven integer winding halves respectively. The binary quartic covers are auxiliary genus-one curves, not independently supplied physical forces. Over characteristic 7 normalized chart choices need not reflect complex analytic tori over characteristic zero.

Finally the homogeneous branch octic obeys F(A[X,Y])=det(A)F(X,Y) for A in GL2(F7), by Frobenius. Thus each graph Möbius map lifts to H over F49 using z→√det(A) z in its weighted-projective model z²=F. Enumerate canonical lifts modulo scaling (A,z-factor)~(aA,a⁴ z-factor). Exactly 672 lifts over F49, 336 over F7; the latter give PSL2(7)×C2. Over F49 the central extension of PGL2(7) by hyperelliptic sign is non-split: the split Möbius involution x→−x, represented by diag(1,−1), has both lifts of order four; their square is the nontrivial hyperelliptic involution. Three lifted generators produce all 672 elements; 2016 generator products checked for closure. The hyperelliptic sign is invisible on J[2] (negation acts trivially) but nontrivial on higher torsion. Maximality over F49 implies square Frobenius is [-7] on the Jacobian, hence J(H)(F49)=J(H)[8] ≅ Z8^6 (established maximal-curve theorem; e.g. https://doi.org/10.1515/advgeom-2026-0013). This introduces a mathematically explicit orientation sign beyond the binary labels; no physical phase-controllable reflection or topological gate is claimed.

## Verification

Run `python winding.py` with NumPy, SymPy, SciPy; all discrete arithmetic uses exact integers/finite fields. `winding.json` freezes all 28 conic/hex/antiflag labels, support ranks, harmonic potentials, exact Jacobian order and halving-space maps, quartic records and band checks. Float64 is only used for the charged token eigenvalue tests. No physical hardware, local Windows replay, full repository CI, compact photon continuum limit or empirical TOE is established.
