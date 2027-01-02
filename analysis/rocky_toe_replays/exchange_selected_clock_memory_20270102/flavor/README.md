# Flavor: quotienting the last false knob and an autonomous-ruler obstruction

Research base: master 5b611a46, parallel Pass13204 (d1bf5de) and current Pass13205 reservation (d128f73). Pass13205 had not yet appeared as a completed computation during this audit. Prior exact native flavor certificates: `analysis/rocky_toe_replays/nonlinear_clock_and_covariant_matter_20270102/flavor/` and the earlier 769-support frozen census (the root's preceding rank/kinetic audit). New files do not assert a realistic physical mass spectrum.

## 1. The two torus invariants were still not true moduli

The seven-term quartic arises as an **apolar functional** Λ on degree-four monomials. For general linear changes of coordinates, treat it as the symmetric tensor quartic
`P(ξ)=Λ((ξ·z)^4)`.
If the listed trace coefficients are c1,...,c7, use ordinary polynomial coefficients b_i=D_i c_i with multinomial multipliers D=(4,6,12,1,4,12,4) in the Pass13204 ordering. Ignoring this distinction under a non-diagonal transformation gives the wrong tensor law.

Write (x,y,z,u,v)=(z1,z2,z3,z4,z5), with charges (1,2,0,1,2). Then

```
P = b1 y u^3 + b2 y^2 v^2 + b3 x z v^2 + b4 v^4
     + b5 u^3 v + b6 z u v^2 + b7 y v^3 .
```

The same-deck-charge general linear group is GL(2) x GL(1) x GL(2). Its non-diagonal shears

```
X = x + (b6/b3) u,
Y = y + (b5/b1) v
```

reduce P exactly to

```
P = b1 Y u^3 + b3 X z v^2 + b2 Y^2 v^2 + d7 Y v^3 + d4 v^4,
d7 = b7 - 2 b2 b5/b1,
d4 = b4 - b7 b5/b1 + b2 (b5/b1)^2.
```

The coefficient space of the resulting five monomials has exponent rank four. Its primitive character relation is (0,0,1,-2,1). Thus the generic invariant under this residual torus is

```
J = d7^2 / (b2 d4).
```

It is **complete** generically under arbitrary same-charge GL transformations, not merely an invariant of the two shears. To see this, take two nondegenerate canonical forms (b1,b2,b3,d7,d4 nonzero). The coefficient of the lone neutral variable z is a nonzero product of a first-charge linear factor X and the square of a second-charge linear factor v. The unique factor lines X and v must be preserved by any equivalence. The component of degree three in the first-charge variables and degree one in the second-charge variables, at z-degree zero, is a pure third power u^3 times Y; this fixes the other factor lines u and Y. Together these pairs form bases of their respective charge blocks, so the residual transformations are diagonal, plus neutral z scaling. Over C every nonzero set of five coefficients with the same J belongs to the same torus orbit (primitive character relation; equivalently choose nonzero complex roots to normalize b1,b3,b2,d7 to one and obtain d4=1/J). This argument assumes the charged coordinate splitting and the generic stratum; special d4/d7 zero loci require their own treatment.

The previous diagonal invariants were I1=c5 c7/(c1 c4), I2=c7^2/(c2 c4) for trace coefficients. Set A=4 I1, B=(8/3)I2, for ordinary polynomial coefficients. Then

```
J = (B - 2 A)^2 / (B - A B + A^2).
```

There is therefore **only one generic complex modulus of the quartic itself** within the seven-term family modulo the deck-compatible coordinate group. The two diagonal invariants must not be counted as independent physical deformations. Applying such a coordinate transformation to the full compactification requires transforming the cubics, bundle maps, kinetic metric and all other associated data together. The classification is not a classification of full compactifications; the combined geometry may indeed possess more moduli. J not real implies no real representative or conjugation equivalence for the quartic within this deck-compatible complex GL action; J real gives a real canonical form in the generic stratum. This is a useful algebraic CP filter, not a calculation of physical CKM CP violation (unitary symmetry, kinetic metric, Higgs and bundle data remain critical).

The replay checks the symbolic shear, primitive invariant and rational conversion, 32 exact real/complex transformed coefficient examples, and 96 complete degree-two catalecticant congruences. In the eight frozen prior relation-space fixtures under four shears each, preserving the full kinetic matrix by (K'=T K T^dagger) and relations by (R'=R T^{-1}) yields max singular-ratio residual 4.89e-15. Keeping the old monomial ruler changes charm/top by factors 0.09018 to 1.82537. These transform the SAME monad relation spaces, rather than redrawing random data.

## 2. An intrinsic quartic-only balanced ruler cannot exist in this family

Consider a normalized four-boson symmetric tensor representing P. An obvious coordinate-covariant ruler would try to balance its single-particle density to I/5 via volume-preserving linear transformations. This is a standard moment-map/tensor-scaling prescription, **not** the physical Ricci-flat or Hermitian Yang-Mills kinetic metric. It furnishes a sharp falsifier for a simple autonomous selector based on the quartic alone.

The seven exponent vectors a_i have total degree four. The traceless one-parameter subgroup

```
diag(t^-1,t^-1,t^-1,t,t^2), t>0
```

multiplies the seven terms in Pass13204 order by t^(2,2,2,8,5,4,5). All powers are strictly positive. Thus P is in the SL(5) null cone for **every** choice of seven coefficients, including complex phases. All SL(5) invariant homogeneous polynomials of positive degree vanish, and the norm infimum in this orbit is zero. A nonzero balanced tensor in the orbit would have zero traceless moment map; by the Kempf-Ness minimum-norm criterion its norm is a positive orbit minimum, contradicting the displayed degeneration. This rules out balancing even with arbitrary non-diagonal GL coordinates. Overall scale does not repair instability since the density is normalized. The extra unused z0 coordinate of the full six-variable setting cannot help a quartic-only SL(6) balance either (the same traceless subgroup acts trivially on z0).

Diagonal scaling allows a stronger quantitative result: the expected exponent vector lies in the convex hull of the seven exponent vectors. Its closest point to the desired uniform exponent vector u=(4/5,...,4/5) is

```
m = (11/20,11/20,11/20,21/20,13/10)
m-u = (-1/4,-1/4,-1/4,1/4,1/2)
||m-u||² = 1/2.
```

The corresponding probabilities (7/20,1/10,11/20) are carried **precisely by the three mandatory terms**. Every other term lies strictly beyond the supporting hyperplane. This follows by checking the projection condition (m-u)·(a_i-m)>=0 for all i. Thus the normalized one-body density's squared Frobenius deviation from I/5 is at least 1/32 (off-diagonal entries can only add), attained as an infimum under diagonal scalings for generic nonzero coefficients. The three mandatory monomials differ by more than a one-coordinate transfer, so their limiting density has no off-diagonal elements. The coordinate scaling above suppresses all four optional terms; independent diagonal differences can adjust the three limiting probabilities. The limiting mandatory three-term support is the previously excluded no-top-bottom-mixing member. We do not claim the 1/32 quantitative lower bound against arbitrary non-diagonal changes; the null-cone no-balanced-state theorem does hold against them.

This gives a compelling mechanism for why a standalone normalization law constructed from the very same quartic used for mass fitting runs towards a pathological boundary. A geometric metric must depend on *other* information (cubics, bundle, compact geometry, field dynamics or another genuinely supplied structure), not only quartic tensor balancing.

## 3. Global exponent-support audit and minimum changes

The 24 allowed charge-two quartic monomials generate the support space. Reuse the 769 eligible MSSM spectral supports from the earlier frozen native census; **do not import that prior metadata as new physical results**. For each support, the uniform exponent vector lies inside its convex hull or outside. In the former case we supply positive exact rational convex-combination weights on a subsupport. In the latter case we supply a traceless integer vector w whose dot product with *every* support monomial is strictly positive, proving the whole support family unstable in the SL(5) null cone for any coefficients.

- 769 prior supports: 189 admit the uniform centroid, 580 have exact null-cone certificates.
- **All 84 supports with prior charged-lepton rank three are among the 580 null-cone supports.** None of the 189 centroid-admitting supports has prior lepton rank three.
- Six of the centroid-admitting candidates have the prior U d cubic rank zero; all six retain RRRR rank1. The 89 with an RRRR-zero representative have nonzero U d rank2. Four were missing a joint rank test. These are comparisons to the prior sampled finite-field rank dataset; coefficient-special loci or different monad geometries are not excluded by the sampled metadata.
- Uniform centroid inclusion is a *necessary* condition for avoiding this diagonal null-cone proof. It is not sufficient for full balancing.

Starting from all seven terms, exhaustively add one, two, or three monomials from the 17 missing ones. Require uniform centroid inclusion and generic rank <=3 in each of the two native apolar sectors, a necessary generic spectrum/syzygy constraint. Generic ranks were computed exactly from signed monomial determinant matchings, combining repeated coefficient monomials with integer signs (no numerical-rank assumptions).

| Added monomials | Total | centroid possible | also generic ranks <=3 |
|---:|---:|---:|---:|
|1|17|1|0|
|2|136|26|1|
|3|680|289|1|

The first rank-compatible addition is z3^3 z5 and z1^3 z2, mask 8405623, coordinate canonical mask 4464450. The only three-addition solution extends this by z1^3 z5 (12599927). Both have apolar pair ranks (3,3); their prior frozen monad checks give up rank3, down rank1, lepton rank0, dangerous U d rank2 and RRRR rank1. Thus none of these minimal repairs survives the known physical tests; rank-three lepton is absent globally among prior centroid-admitting candidates. This is not a no-go for all fine-tuned coefficient choices (generic catalecticant rank can fall on special surfaces), larger/support-changing geometries, or a metric constructed from the whole geometry and gauge bundle.

We freeze all 1,598 exact primal/dual witnesses covering the union of prior supports and new augmentations, and the compact prior metadata source. No optimization solver is needed for the certificate replay. `python balance.py --generate` can regenerate primal/dual candidates via SciPy and rational reconstruction, then verifies them exactly. `python balance.py` validates every witness and exact generic rank. The output is `balance.json`; `quartic_orbit.py` reproduces `quartic_orbit.json` (NumPy/SymPy). The data file `covariant_seed_input.json` is copied from the earlier frozen eight relation-space fixtures.

## References and limits

- Bürgisser et al., *Efficient algorithms for tensor scaling, quantum marginals and moment polytopes*, https://arxiv.org/abs/1804.04739 (moment-map scaling, geometric invariant theory; use only as mathematical comparator).
- Anderson et al., *Yukawa Couplings in Heterotic Compactification*, https://arxiv.org/abs/0904.2186 (holomorphic algebraic computation).
- *Physical Yukawa Couplings in Heterotic String Compactifications*, https://arxiv.org/abs/2401.15078 (Weil-Petersson and harmonic metric for standard embedding).
- *Computation of Quark Masses from String Theory*, https://arxiv.org/abs/2402.01615 (non-standard embedding physical kinetic normalization in another model).
- Mishra and Tan, *Hermitian Yang–Mills connections on general vector bundles: geometry and physical Yukawa couplings*, https://doi.org/10.1007/JHEP06(2026)093 (explicit bundle/HYM and normalized couplings).

The actual physical Yukawa matrices require a true CY metric, Hermitian Yang-Mills bundle metric, and harmonic representatives, or a well-defined microscopic information-based substitute. Field smoothness and supersymmetry are not disproved by instability of the isolated apolar quartic. The new results remove false fitting parameters and reject a natural candidate metric selector while identifying the need for a **joint**, rather than single-tensor, balancing mechanism.

## 4. A constructive escape: the actual dual cubic plane restores a joint diagonal selector

The preceding null cone suggests balancing **more than one tensor** rather than giving up on a geometrical ruler. The defining cubic ideal already supplies a dual object. Use the projective Pluecker tensor P0∧P1 of the two cubics (rather than their arbitrary chosen generators). Under a diagonal coordinate transformation with log scales x_i and sum x_i=0, the apolar quartic coefficients transform by exp(a·x) and the defining cubic monomial coefficients by exp(-m·x). Thus use the joint log-norm objective

```
V(x) = log Σ_a multinomial(4;a) |Λ_a|² exp(2 a·x)
     + log Σ_{m<n} ||z^m||² ||z^n||² |P0_m P1_n-P1_m P0_n|² exp(-2(m+n)·x),
||z^m||² = m!/3!  (degree 3).
```

The known cubic-plane basis ambiguity multiplies the Pluecker coefficients by the same determinant, changing V only by a constant. Likewise overall apolar normalization changes V by a constant. No fitting coefficients or basis weights beyond the standard symmetric-power norms are inserted. V is a log norm of the joint tensor product, not the curvature/HYM action.

**Existence and uniqueness for the selected diagonal frame:** pad the previous mandatory three-term mean by the unused coordinate, a=(0,11/20,11/20,11/20,21/20,13/10). The cubic plane contains the pure-power wedge exponents 3(e_i+e_j). In the eight actual Pass13204-size seeds all 15 such Pluecker coefficients are nonzero. The needed mean cubic-plane exponent b=a+(1/3)1 has degree six; define d=b/3. The positive normalized pair probabilities
`p_ij=(d_i+d_j)/4 - 1/10`
have marginals d, sum one, and minimum 1/720, proving b is in the relative interior of the cube-pair exponent polytope. In the exact earlier rational lift 16960, only the pure-cube minors (0,2) and (1,4) vanish; two explicit four-edge weighted switches preserve the marginals and leave all remaining probabilities positive (frozen exact fractions in joint_ruler.json). The retained pair exponents still affinely span the five tracefree directions.

For any nonzero tracefree log-scale direction x, max_a a·x ≥ a_mean·x, but max_(m+n) -(m+n)·x > -b·x by strict interior. The sum is strictly positive because b-a_mean is proportional to 1 and sum x=0. By compactness of the direction sphere, V tends uniformly to +infinity at large distance. The Hessian is the sum of the two log-sum-exp covariance matrices and is positive definite on the tracefree directions (already from the pure-cube pair supports). There is therefore a unique finite minimizer in this **diagonal** frame. This is a proven escape from quartic-only diagonal instability in the tested actual joint data, not a proof of full non-diagonal GIT balancing, CY/HYM normalization, or vacuum selection.

Numerically minimize V in the eight frozen native seven-term relation spaces and one exact prior rational cubic-plane fixture. All nine stationary solutions obey the exact expected diagonal-frame covariance x' = x-y under a change of initial coordinates y, and invariance under arbitrary GL2 change of the two cubic generators (tested one nonunit determinant). Errors are below 3.0e-13 and 7e-16 respectively. Scales max/min range from 1.488 to 4.679. Use the metric obtained by measuring polynomial classes with the standard degree-two symmetric-power norm in each selected frame (equivalently monomial Gram in the original frame multiplied by exp(-2m·x)), and then quotient by actual f-relations. The eight nonzero charm/top ratios are 0.14195 to 0.80834. **Every one is larger than its unbalanced comparator.** The zero mass rank is unchanged. This particular no-fit joint normalization repairs instability but makes the charm hierarchy worse, and does not solve mass generation. The result gives an exact, reproducible candidate selection principle to improve, while confirming that physical data require a different dynamical or geometric kinetic law.

Replay `python joint_ruler.py` (NumPy/SciPy), output joint_ruler.json. Input joint_input.json contains actual two-cubic planes and apolar data for the eight fixtures, plus the prior exact rational lift's cube/trace data. Reference: earlier E8-Higgs Siegel modulus report `analysis/PASS11879_11883_E8_HIGGS_SIEGEL_MODULUS.md` uses a genuine Kempf-Ness-balanced trivector vacuum; unlike that trivector the isolated seven-term apolar quartic is unstable. The new joint selector is a mathematically different model. Repository search also found prior balanced incidence metrics, not this apolar-cubic-plane certificate. The recent Constantin–Fraser-Taliente–Harvey–Lukas–Ovrut physical-Yukawa framework (arXiv:2612.46465, 2026-12-29) independently emphasizes actual kinetic geometry and reports mild hierarchies in its explored tetraquadric example. It was already referenced in the native exchange-mediator and reciprocal-canonical reports.
