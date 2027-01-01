# Characteristic-zero bicubic spectrum, cubic safety, triplet elimination, and hidden Spin(9)

This pass follows the **actual** Pass13203 support16960, prime7 seed1 (parallel commit 88c5492f), and the prior exact finite-characteristic geometry certificate, not a new random candidate. The newest parallel commit 872dcaa7 reserved Pass13204 to investigate these questions; our calculations are independent.

## 1. The finite-field member lifts explicitly to a smooth complex compactification

The source JSON is the exact previous modular polynomial data, including the quartic and monad maps. The visible SU(5) monad on the (3,3) P5 complete intersection is O(-1)→O^6+O(1)→O(2). Its Z3 deck weights and actual twists are W=(0,1,2,0,1,2), A=0, B=(-W,-1), C=-1; determinant is equivariantly trivial.

Lift the quartic's three nonzero coefficients as integers. Solve the six slice quadrics' apolarity and z·f syzygy over Q. The 41×30 constraint matrix has rank23; its solution with prescribed F7 residues has denominator dividing4. Each of the two invariant cubic kernels is 2×13 rank2. Extend along z0 using the frozen residues, define g6 by exact syzygy division by z0. This constructs every monad and defining polynomial coefficient in Z_(7) with denominator dividing4 and exact original residue. The composition is exactly zero, not just mod7.

The earlier free-action binary resultants and full Jacobian/tear Macaulay ranks mod7 therefore lift by nonvanishing minors and polynomial identities. Over Q and hence C, the two cubics define a smooth 3-fold, Z3 acts freely, g is injective, and f surjective everywhere. The quotient is a smooth complex CY3 with the intended honest rank-five monad. This proves existence of a characteristic-zero member in the chosen locus; no reliance on generic-lift assumptions or a numerical smoothness test.

## 2. Exact rational spectrum and stability

Using line-bundle cohomology on the bicubic and sparse exact rational ranks of the row-zero exterior complexes:

| deck char | H1(V) | H0(wedge² V) | H1(wedge² V), row0 | H2(wedge² V), row0 |
|---:|---:|---:|---:|---:|
|0|3|0|4|1|
|1|3|0|3|0|
|2|3|0|4|0|

All H0(V) vanish. H0(V*) vanishes because the six coordinate functions form a basis of H0(O1). In row3 of wedge² V the nonzero pieces relevant to H2 are dual to coordinate multiplication: the map from 6 O(1) plus O(0) to O(2) is surjective; its 15 antisymmetric generators are independent. The resulting row3 p=-2 and p=0 cohomologies vanish, and the p=-1 cohomology is one-dimensional at character2 (the excess high-B summand). No higher differential can affect it, since r>2 is absent. Thus H3(wedge² V)=0 and full H2(wedge² V)=(1,0,1). H1 remains exactly (4,3,4). By duality H0(wedge³ V)=0, so all exterior H0 needed for Hoppe slope stability on the Picard-rank-one bicubic vanish. The equivariant SU5 structure and SM Wilson give exactly three families and one Higgs pair with no residual colored Higgs pair. This is an algebraic complex member, not just a modular witness.

## 3. Exact holomorphic Yukawa and cubic selection

The up-sector apolar trace is a well-defined nonzero functional on the one surviving degree-four quotient: every relation and product of f by a BC form is annihilated. The exact matrix in the monomial free-column basis is diag(3,5,0), with rank2. Neither these raw values nor the raw ratio are physical normalized Yukawas.

Compute row-zero H2 of wedge³ V and its incoming higher differential. Before higher differentials, its dimensions at chars0,1,2 are (5,4,2). The relevant higher differential is a d4 on X. Represent X by its two-cubic Koszul resolution on P5; the ambient line cohomology occurs in degrees0 and5, so the corresponding transfer is a six-step Čech differential. It is calculated exactly over Q using Laurent monomials and the standard Čech contracting homotopy: for a monomial whose negative exponent support is a proper subset choose a vertex outside that support; remove its Čech index with incidence sign. Compose the monad/Koszul differential five times with this contraction, then project the final cochain to H0. 408 distinct chain-generator d²=0 identities are checked exactly. At char0 the initial H5 homology has dimension2 (22 cycles, 20 boundaries), and the transferred differential has rank1. At char2 its incoming source homology is zero. Hence the char0 row-zero contribution accounts for the entire actual H2 dim4; char2's row-zero two-dimensional space injects into the actual H2 dim3.

Products Qd in that char0 quotient have rank2 before and rank1 after this differential. Let L⊂H2(wedge³ V)_0 denote this line and W=L^⊥⊂H1(wedge² V)_0 under perfect Serre pairing. W is three-dimensional, the actual lepton space. The remaining direction couples as down-Higgs. The exact down matrix (rows d, columns Q, common holomorphic scale arbitrary) is

```
0  1                                 -36176366582339976/621449761894727
0  7536743037987495/621449761894727  0
0  0                                  0
```

It has rank2. All u×d products vanish already in the row-zero quotient, hence udd=0. For each charged e, the map e×bar into H2(wedge³ V)_0 projected modulo L has rank1. Its antisymmetric bilinear form restricted to W must have even rank, at most1, hence zero. The three projected maps have joint rank3, so the charged-lepton Yukawa has rank3. Thus the cubic safety pattern (2,2,3 with no leptonic or baryonic violating cubic) is proved over Q on this exact lift.

A physical challenge remains: the massless up left Q line is e2, while the down null line is e0. They are distinct even under arbitrary common invertible change of basis. In this specific monomial basis with reference Euclidean metric their raw overlap is zero. A positive common Q kinetic Gram matrix with condition number κ can give overlap at most (κ−1)/(κ+1) for those two coordinate axes (two-dimensional compression/Kantorovich bound). A target overlap 0.974 thus requires κ≥75.9 **in this fixed comparator basis**. Rescaling the monomial basis changes this numerical diagnostic; distinct null lines are the invariant conclusion. Physical wavefunctions and Kähler metric still need solving. No fitted mass, neutrino sector or measured CKM prediction is asserted.

## 4. Triplet elimination reveals asymmetric dimension-five protection

The earlier deck and center charges permit the two familiar dimension-five operators. Rather than assume a heavy-triplet mass and arbitrary inverse, construct the algebraic elimination of the actual bundle modes. All six symmetric QQ products and all nine u e products lie in the char1 H2(wedge² V) channel, which is zero. Solve an explicit rational cochain primitive h in BC for each product in the polynomial monad: d h_ij = Q_i Q_j (respectively d h_ij = u_i e_j), modulo defining quadrics/cubics. This is a homological inverse on the exact channel; it does not compute positive physical KK masses.

The triple associators
```
h_ij Q_k − h_jk Q_i
h_(u_i,e_j) u_k − h_(u_k,e_j) u_i
```
are closed. The first is the difference of the two up-triplet contractions relevant to QQQL, the second the antisymmetric right-handed contraction relevant to uude. This is the polynomial Massey product realization of tree-level holomorphic elimination. The color and weak epsilon contraction of QQQL has a cyclic Schouten relation, so its nontrivial tensor is detected by cyclic differences; uude is antisymmetric in its two u indices. These are algebraic holomorphic diagnostics for the bundle-mediated channel; a complete physical compactification action may contain other massive string and gravitational contributions.

All 27 QQ associators span rank2 before and rank1 after the incoming differential, and Qd plus these associators has the same rank1. Therefore their pairing with every actual lepton in W vanishes. Changing primitives by closed d-class representatives only changes the Qd line, which likewise annihilates W. This demonstrates exact geometric cancellation of the tested left-handed holomorphic triplet channel, not merely a charge constraint.

In contrast, the 27 u-e-u antisymmetric associators span rank1 already in the char2 row-zero quotient. At char2 the incoming higher differential has no source, so the rank-one class survives in actual H2; first nonzero ordered index triple is [u1,e0,u2], zero-based. By perfect Serre pairing with H1(wedge² V)_1 (the three d fields), some right-handed contraction is nonzero. Primitive ambiguities by closed d fields cannot erase this, because u×d is zero. Thus right-handed dimension-five protection fails for this exact candidate in the computed channel. Physical normalization, supersymmetric threshold/dressing, proton decay rate and possible cancellation by additional string-sector vertices are open.

The use of holomorphic Chern–Simons superpotentials is discussed in [Chern-Simons Invariants and Heterotic Superpotentials](https://arxiv.org/abs/2006.03082); tree-level higher-products/homotopy methods in a related B-model setting are developed in [Aspinwall and Katz](https://arxiv.org/abs/hep-th/0412209). Conventional dimension-five operator contractions and heavy colored mediator coefficients appear in [The super-GUT CMSSM revisited](https://link.springer.com/article/10.1140/epjc/s10052-016-4437-6). The explicit polynomial Massey ranks and differential here are our own calculations; the cited works do not assert their physical interpretation for this specific model.

## 5. Hidden Spin(9) exact one-loop coefficient

The previous pass's anomaly-balanced symplectic hidden monad O(-1)^4→O^12→O(1)^4 was proven honest and stable, with H1(U)=(4,4,4) and exterior row-zero H1=(2,2,2), H2=(3,3,3). Unknown higher differential left b0 between0 and3 for the unique potentially asymptotically-free Spin9 Wilson repair q=(0,0,0,0,4).

Here compute the actual wedge² U differential on the lifted bicubic using the same ambient P5 Koszul/Čech contraction. At F7, each source H5 matrix has size96×70 and rank67, leaving dimension3; each target H0 quotient has dimension3. All three transferred matrices have full rank3. Independently replayed using opposite choices of Čech contraction vertex, with all ranks unchanged. Each contraction tests 792 monad/Koszul generator d² identities. Since the Q lift reduces identically to this F7 configuration, the nonzero differential ranks transfer to Q; source/target rank bounds are equal. The extra H1 contribution vanishes, giving exact H1(wedge²U)=(2,2,2).

The actual hidden Spin9 has eight spinor16 chirals (total Dynkin index16) and two vector9 chirals (index2) with one-loop supersymmetric
```
b0 = 3*7 − 16 − 2 = 3 > 0.
```
This is rigorous asymptotic freedom at the existing massless spectrum, a physical discriminator absent in the previous bare anomaly condition. It is not a proof of confinement or gaugino condensation; hidden matter thresholds, charged moduli and IR phases remain open. Visible and hidden Kähler normalization and reciprocal geometric exchange selection remain separate.

## Replays

Run from the directory with NumPy and SymPy:
```
python lift.py > /tmp/lift.json && cmp /tmp/lift.json rational_lift.json
python rational_spectrum.py > /tmp/spectrum.json && cmp /tmp/spectrum.json rational_spectrum.json
python rational_up.py > /tmp/up.json && cmp /tmp/up.json rational_up.json
OPENBLAS_NUM_THREADS=2 python rational_massey.py > /tmp/massey.json && cmp /tmp/massey.json rational_massey.json
OPENBLAS_NUM_THREADS=2 python visible_differential.py > /tmp/visible.json && cmp /tmp/visible.json visible_differential.json
OPENBLAS_NUM_THREADS=2 python hidden_differential.py > /tmp/hidden.json && cmp /tmp/hidden.json hidden_differential.json
OPENBLAS_NUM_THREADS=2 python hidden_differential.py --alternate > /tmp/hidden-alt.json && cmp /tmp/hidden-alt.json hidden_differential_alt.json
```
