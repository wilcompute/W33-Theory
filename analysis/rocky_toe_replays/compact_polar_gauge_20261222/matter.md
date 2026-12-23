# Front 5 — Radiative selection and the exceptional three-family hierarchy

## Repository bridge
Reviewed `analysis/rocky_toe_replays/polar_gauge_compactification_20261222/matter.md` on master, plus latest parallel report excerpts. The former uses three zeros of a section Y on an elliptic-base Weierstrass model, B=Y², and supplied fiber normalization M_i ∝ |s(b_i)| |A_i|^{-1/4}. It proves independent interpolation of A_i, not selection; mass log span 12.3 at comparable section factors needs an A coefficient ratio e^49.2. Its prior polynomial invariant obstruction (S3 and independent phase symmetry, degree below six in r_i=|a_i|²) does not exclude non-polynomial radiative potentials. The following theorem tests that loophole directly.

## Analytic theorem
Take S3-symmetric radial potential V(r)=W(S)+κ Σ_{i<j}r_ir_j+Σ_i f(r_i), S=Σr_i, r_i>0. Interior stationary points at fixed S (hence also unconstrained stationary points) satisfy g(r_i)=constant for g=f'−κr. If f''' is strictly positive or negative throughout the occupied interval, g is strictly convex or concave and thus a horizontal line intersects it at no more than two distinct positive radii. **No three distinct family moduli can be selected in this class, even by non-polynomial logarithms.** This statement also holds for general W, which need not be polynomial.

Standard one-loop spectral summands f(r)=Σ_j w_j (α_jr+β_j)²[log((α_jr+β_j)/μ²)−c_j] have f'''(r)=2Σ_j w_j α_j³/(α_jr+β_j). The supplied independent-copy bosonic comparator has w_j≥0, α_j≥0, positive masses, and at least one strictly positive coupling. It has f'' strictly increasing and concave. For two radii a<b at stationarity, κ is the secant slope of f' (average f''). Put d_a=f''(a)−κ and d_b=f''(b)−κ. Then d_a<0<d_b and concavity implies |d_a|≥d_b. The radial Hessian is diag(d_i)+(W''+κ)11ᵀ. On fixed-sum variations the rank-one term disappears. For (a,a,b), direction (1,−1,0) gives curvature 2d_a<0; for (a,b,b), direction (−2,1,1) gives 4d_a+2d_b<0. **Every unequal interior stationary point in this bosonic class is radially unstable.** Boundary solutions can exist and are not covered.

If both Bose and Fermi terms enter and permit three distinct stationary moduli, Rolle's theorem requires f'''(r*)=0 somewhere between the smallest and largest radii. In this independent affine spectrum model, this means an actual threshold at which weighted inverse bosonic and fermionic masses balance. Opposite-sign spectral contributions, nonseparable field-dependent mass matrices, or nonpairwise interactions are concrete mechanisms to examine next, rather than assuming arbitrary nonpolynomial corrections resolve hierarchy.

Primary literature: Coleman and Weinberg, Phys. Rev. D 7 (1973), 1888, https://doi.org/10.1103/PhysRevD.7.1888 establishes radiative breaking. Our S3 radial no-go is a project-specific theorem and does not purport to restrict generic Coleman–Weinberg gauge theories.

## Constructive signed control and tuning
For the pure negative one-loop term f(r)=−r²(log r−3/2), at fixed S=1 consider (a,a,b), where b=Ra, a=1/(R+2), R>1. Solving stationarity requires
κ(R)=2+2log(R+2)−2R log(R)/(R−1).
The two normalized fixed-sum Hessian eigenvalues are d_a and (d_a+2d_b)/3, where
d_a=2[R log(R)/(R−1)−1],
d_b=2[log(R)/(R−1)−1].
The second is positive exactly if (R+2)log R>3(R−1). Beyond the nontrivial root R=8.577356792598682, this provides a strict local radial minimum (fixed S; optional positive W'' can stabilize the remaining radial direction). Relative phases remain flat by assumption. It spontaneously distinguishes one bright family from two degenerate families, not three. The opposite pattern with two large radii has negative curvature along their exchange.

Critically, as R→∞, κ(R)=2+(4−2log R)/R+O(log R/R²). A large hierarchy here requires near-critical adjustment, not prediction. Even before physical mass normalization, three distinct nonzero hierarchy levels are impossible. At R=100, stationary energy 1.4995710393 is below equal energy 1.5150612674 and corner energy 1.5; we claim only local stability, not global minimization.

## Executed replay
Standalone JS source accompanies this report. Executed its exact body in a JS runtime (Node assert replaced by equivalent throw-on-failure harness), checked 10,000 positive-loop ratios and five negative-loop examples. Computed the nontrivial threshold via bisection. At R=10, signed-loop constrained curvature eigenvalues ~3.116856 and 0.0467423; at R=100, 7.303374 and 1.163147. At R=10,000, κ=1.9985577077. Analytic proof, not numerical proof. No full compactification EFT, threshold matching, or native dynamics supplied. Not a particle mass prediction.

## Stronger next test
Extract actual one-loop eigenmass functions from the exceptional compactification geometry, and check the required signed spectral balance condition and complete radial Hessian at a three-distinct stationary candidate. It is much more diagnostic than adding arbitrary higher powers.

## Second investigation — an actual three-level signed-loop vacuum
The theorem's loophole is constructive. Screened simple fixed rational weights λ∈{1/16,1/8,1/6,1/5,1/4,1/3} and κ∈{.9,1,1.025,1.05,1.075,1.1,1.15,1.2}, using two affine spectra with squared masses r+1 and r. Without fitting observed masses, at λ=1/8, κ=1, S=1 found a radial three-level stationary solution for

f(r)=(r+1)²[log(r+1)−3/2]−(1/8)r²[log r−3/2].

The stationary radii are (0.0012430162791942, 0.0576486540800339, 0.941108329640772), with largest/smallest ratio 757.11665679. The signed f''' vanishes at r=1/7; its sign changes from negative to positive. The two-dimensional constrained Hessian in coordinates r1,r2 (r3=1−r1−r2) is [[1.016730565,0.341692484],[0.341692484,0.167135965]], determinant 0.0531784908. Thus there is a strict local minimum with all three distinct radial levels and six S3-related copies. Adding a sufficiently convex W(S) with its slope chosen to match the multiplier stabilizes the radial sum direction without changing ratios; phase directions remain flat. This is a supplied two-threshold toy model, not a derived compactification spectrum.

A local contraction check follows: center x=(0.0012430162791942,0.0576486540800339), G_i=g(r_i)−g(r3), B=[[3.142924,-6.425389],[-6.425389,19.119207]]. In the max-norm box of radius 10⁻⁷, |d'(r1)|<204, |d'(r2)|<5, |d'(r3)|<2, with d=g'. Thus the maximum row sum of Hessian variation is <21.2×10⁻⁶. ||B||∞<26 and ||I−BH(x)||∞<2×10⁻⁶, so ||I−BH(y)||∞<0.001 throughout the box. At the center the residual ||G||∞<10⁻¹². Consequently x↦x−BG(x) maps the box strictly into itself and is contractive; the stationary solution exists uniquely there. The displayed center bounds for logs are reproducible by scaling their arguments into [1,2] and using log z=2Σ_{n=0}^{N−1}w^{2n+1}/(2n+1)+remainder, w=(z−1)/(z+1), |remainder|≤2|w|^{2N+1}/[(2N+1)(1−w²)], N=30. Positive Hessian throughout the box follows from the small variation bound (det at center >.053). This certifies local existence independently of the Newton search (not global optimum).

At the stationary point energy −6.040386765568032; equal radii −6.024086768229332; corner −6.039911277760218. A 501,501-point simplex grid at spacing .001 found minimum −6.040386753920174 at the nearby permuted vector (.001,.941,.058), corroborative only. Actual mass prediction, actual geometric origin of spectral weights, renormalization stability and naturalness remain unestablished.
