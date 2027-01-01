# A local flavor/proton no-go, kinetic-metric necessity and hidden IR dynamics

The earlier characteristic-zero support16960 lift established a smooth, free bicubic with exact MSSM matter, cubic ranks (2,2,3), no baryon/lepton-violating cubic, left-handed holomorphic QQQL cancellation, but a surviving right-handed uude Massey direction. Here we attempted to eliminate that direction across the known support landscape, examined whether normalization can rescue mass and mixing, and explored the repaired hidden gauge sector. The newest parallel commit 38017cc7 and preceding 22a3edd9/4c86e60b concern joint mass and geometry, not a completed physical bicubic flavor calculation. Pass13204 was still a reservation when inspected.

## 1. Full exact modular RRRR vs cubic tradeoff

The prior Pass13203 data contains 769 support patterns with the exact MSSM spectrum in its own census. The frozen compact prospect list is **eligible.json**; original code at 88c5492f is archived without modification in `upstream/`, strictly to make replay independent of repository layout.

For a prescribed prime and seed, construct the actual monad from each quartic support as in the previous code. In the resulting graded algebra over F_p:

1. Obtain the ten free-column bases in each deck character.
2. Solve all nine u e products by exact modular linear algebra for a BC primitive (incoming triplet channel), modulo defining ideal. Check the matrix solve explicitly.
3. Reduce all 27 antisymmetrized associators h_(u_i,e_j) u_k−h_(u_k,e_j) u_i in the row-zero wedge³ quotient, and calculate rank.
4. Independently calculate the cubic Ud product rank on the very same candidate, in the same quotient, by using actual H1(wedge² V)_1 representatives.
5. On every valid full-census case, compute the incoming higher-differential source homology for character2 using the ambient Koszul row5 matrices. This is zero if the cycle dimension equals the boundary dimension. Consequently the computed row-zero closed classes inject into full H2; the result is not merely an incomplete row-zero proxy.

Prime101 seed1 across all 769 supports gives 763 valid joint cases and six unavailable (five wrong ten dimensions, one missing primitive). These exact ranks occur:

| RRRR rank | Ud rank | cases |
|--:|--:|--:|
|0|2|197|
|1|2|492|
|1|0|71|
|2|0|3|
|0|0|0|

Every one of the 763 valid candidates has the identical higher-differential source rank certificate (44×18 matrix rank18, 33×44 matrix rank26; source cycles-boundaries =44−26−18=0). Thus the U d and RRRR classes survive in the full cohomology of every sampled valid member. In particular **all 74 cases with Ud vanishing have nonzero right-handed quartic obstruction**. For those cases the associator ambiguity from closed d-class primitives vanishes, so the surviving obstruction is not removable by a different primitive. In contrast, when Ud is nonzero, a rank-zero RRRR representative is not a physical proof of absence (Massey indeterminacy and the already dangerous cubic).

All prior 24 cubic-safe supports give RRRR rank1 on this new seed too. The 16 leading supports (three mandatory terms plus four optional) were additionally tested at p=7,101,1009, four seeds each: 169 valid out of192 cases, all with exactly (RRRR,Ud)=(1,0). The 23 unavailable cases at p7 consisted of 18 missing primitives and five wrong ten counts. A systematic special-coefficient search on the mandatory three terms tests projective coefficients [1,a,b] with nonzero a,b at p7 and p11, three independently generated monads each. In 408 such builds, 236 valid again yield (1,0), and 172 are unavailable; no escape.

This is a strong finite-sample algebraic no-go across the entire *known support list*. It is not an exhaustive complex-coefficient parameter-space proof. Generic smoothness/free action and actual cohomological obstructions were proved on the prior rational lift, not separately for all 769 modular samples. The scan checks RRRR and Ud jointly at each candidate; other cubic and flavor summaries in the eligibility table originate from the earlier parallel seed and cannot automatically be transferred. For orientation, among the 197 RR0 supports, 140 were previously lepton-cubic-safe with rank-one Qd; their previous mass ranks were (3,1,0)×91, (2,1,2)×25, (2,2,2)×24. None retained full charged-lepton rank3 with rank2 down.

The exact rational leading-member tensor shape is separately recomputed in `tensor_support.py`: after dividing out its common nonzero output-class coordinate, its 3×3 matrix (rows u pairs 01,02,12; columns charged e0,e1,e2) is diag-on-one-entry, only (12,e0) nonzero. Thus the contraction with the actual right-up null line u2 is nonzero. Antisymmetry requires two different up flavors; it does not imply a proton rate without actual flavor mixing and superpartner dressing. The d pairing remains unspecified beyond the prior nondegenerate-pairing proof that some d contraction is nonzero.

A structural selection caution: scalar symmetry commuting with complete SU5 matter multiplets and allowing both Yukawas and a Higgs bilinear cannot forbid their dimension-five 10³ bar5 operator by an additive charge. If matter charges a,b and Higgs charges hu,hd satisfy 2a+hu=0, a+b+hd=0, hu+hd=0, then 3a+b=0 identically, including finite abelian charges. Extra protection requires a genuinely different symmetry, geometry of the massive inverse or family-dependent structure. The computed tradeoff is precisely why cubic selection alone is insufficient.

## 2. Relative masses require a physical kinetic metric, not holomorphic fittings

The prior rational up and down matrices are retained unchanged. This pass constructs one parameter-free algebraic comparator: the ambient P5 Fubini–Study/Haar monomial inner product, with exact sphere moments

```
||z^m||² = 5! * product(m_i!) / (5+degree)!
```

and induced quotient Gram matrix by orthogonal projection off the actual relation space. For H1(V), relation space is the image of B→C. For bar modes, first take closed representatives then project off the incoming boundaries and defining ideal. Orthogonal quotient is computed exactly over Q by the Schur complement G=V D V^T−V D B^T(B D B^T)^−1 B D V^T. This is a supplied natural comparator, **not** the harmonic kinetic metric of the Ricci-flat CY and Hermitian Yang–Mills bundle.

In the exact free-column bases of the prior rational lift:
- Q Gram diag(1/42,1/42,6/3409).
- u Gram diag(1/21,1/42,25/24717).
- d Gram full rational matrix frozen in JSON.

After normalizing with these positive comparators, the nonzero up singular-value ratio is 0.424264, down 0.225538; raw Euclidean values were 0.6 and 0.208269. The light-family overlap remains exactly zero (up Q2 and down Q0), and the Q Gram condition number is 13.5278. Thus this direct no-fitting metric fails to generate the physical hierarchy. More strongly, Q0 and Q1 monomial columns are absent from every f relation; Q2 appears. Every positive **diagonal monomial ambient metric** preserves their orthogonality after quotient. Varying toric/diagonal weights cannot repair the zero light-family overlap. The actual geometry need not retain this diagonal structure, so this is not a no-go on genuine HYM kinetic normalization.

General mathematical underdetermination: let Y:Q→R be any rank-two holomorphic matrix. Every positive-semidefinite target H on Q with ker H=ker Y can be realized by a positive right metric inverse G_R on R: on im Y define G_R=(Y|_complement)^−† H|_complement (Y|_complement)^−1 and extend positively on its complement. Then Y† G_R Y=H. Accordingly nonzero mass ratios cannot be determined from holomorphic matrices alone. A common Q metric can make any two distinct lines have any overlap in [0,1), but their equality/non-equality is invariant. In the specified reference monomial basis with orthogonal raw axes, reaching overlap v requires Q condition number at least (1+v)/(1−v). For v≈0.974 the requirement is ≈76; this number depends on the fixed basis/scale, whereas distinct null lines and need for a non-diagonal metric are robust within the supplied comparators. Actual CY/YM metric and neutrino Weinberg/singlet dynamics remain open.

## 3. Hidden gauge dynamics and threshold generation from geometry

From the previous exact Sp(2) hidden monad verification H1(U)=(4,4,4), H1(wedge² U)=(2,2,2), its row-zero H2 entirely killed by the rank-three-per-character incoming differential. Spinor H1(U) representatives lie entirely in the row-zero C-cokernel. Therefore their cup product lands in the killed H2(wedge² U) row-zero space: **all hidden spinor-spinor-vector tree-level holomorphic cubics vanish** at this precise rational lift. This follows from the prior verified differential, not merely an unsupported flavor assumption. It does not exclude couplings to bundle/geometry moduli, U(1), or nonperturbative contributions.

The hidden Spin(9) gauge factor contains eight spinor16 chiral multiplets (T=2, C2=9/2) and two vector9s (T=1, C2=4). The gauge-only N=1 beta coefficients are b0=3, b1=−278; the two-loop IR zero lies at g²/(16π²)=3/278, α≈0.1356. Thus AF does not automatically imply confinement or pure SYM gaugino condensation.

Conditional a-maximization assuming an interacting SCFT, no superpotential/charged-singlet effects, and U1 treated as an IR spectator yields anomaly constraint 16Rs+2Rv=11 and stationarity
```
20448 Rs²−22752 Rs+6269=0.
```
The local maximum has Rs=79/142+sqrt(8506)/1704≈0.610462, Rv=149/142−sqrt(8506)/213≈0.616301. Chiral spinor/vector mesons have scaling dimensions 1.83139 and1.84890, above unitarity bound. aUV=9.79167>aIR=9.65806. The putative SSV operator would be relevant, Δ≈2.75584, but its geometric tree cup is zero here. These are consistent diagnostics, not proof of an actual fixed point.

If future geometry generates full hidden masses, holomorphic threshold matching for four opposite-charge spinor pairs and two vectors gives
```
Lambda_pure^21 = Lambda_UV^3 (det M_s)^4 det M_v.
```
If microscopic exchange eventually yields mass eigenvalues proportional to J (h/J)^k, the geometric exponent transferred into the confinement scale is (4 sum k_s + sum k_v)/21, with the UV scale and prefactors supplied separately. This provides an exact **conditional** route from collective exchange-order hierarchies to a fractional threshold scale, not an autonomous derivation of observed masses or gravitational coupling. Pure YM without matter masses is not justified.

Primary background: [Intriligator–Wecht, exact superconformal R and a-maximization](https://arxiv.org/abs/hep-th/0304128); [Jack, Jones et al., scheme dependence and NSVZ beta](https://arxiv.org/abs/hep-ph/9609325); [Aspinwall–Katz, computation of tree superpotentials by higher products](https://arxiv.org/abs/hep-th/0412209). Their methods support the conditional calculations; they do not establish this particular compactification's dynamics.

## Replay

Python, NumPy, SymPy, no network needed. Set PYTHONDONTWRITEBYTECODE=1 and OPENBLAS_NUM_THREADS=1. `scan_cli.py` emits one JSON object per line; normalize sorted support/prime/seed/coeff before comparing arrays. Full scan is easily parallelized by --shard i --shards 4.

```
python scan_cli.py full --prime 101
python scan_cli.py family --prime 7
python scan_cli.py family --prime 101
python scan_cli.py family --prime 1009
python scan_cli.py tune --prime 7
python scan_cli.py tune --prime 11
python fs_comparator.py
python tensor_support.py
python hidden_rg.py
```

Frozen JSON arrays full_scan, family_scan, tune_scan correspond to corresponding commands; full_scan includes the char2 source certificate per valid row. The family scan and tune scan intentionally do not separately recompute the incoming source. The remaining standalone scripts emit one JSON object each. Copied rational monad source and exact cohomology helper modules are unchanged from the previous packet.
