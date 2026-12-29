# Cubic symmetry is insufficient: exact A15 anisotropy, and positive sixth-order repair

Intake ffb21f329aeb6a9530490282628653eb11fa3095, parallel Pass13139.
Read its full report, Life 0.53 added section and A15 wave/atom sources.
The unweighted eight-site A15 scalar graph acoustic band is isotropic
at leading order, but not at finite wavelength. Extend that calculation
without identifying its one scalar acoustic mode with a physical
two-polarization gauge photon. Repo queries A15 quartic/sextic/dispersion
returned the incoming report and earlier unrelated archives; no matching
three-shell analytic obstruction found in indexed results. This is not an
exhaustive historical audit. Isotropic finite-difference design is
established (Patra and Karttunen,
[DOI 10.1002/num.20129](https://doi.org/10.1002/num.20129)); here the
internal basis relaxation of the actual multi-site A15 graph is retained.

## 1. Exact band coefficients and all-order symmetry scope

Use the eight quarter-cell integer coordinates in Pass13139. The
108 directed bonds have squared integer displacement length 4,5,6
(counts 12,48,48). Assign positive weights a,b,c respectively; no new
short bonds. All 48 signed permutations of spatial axes map the eight
basis sites to themselves up to an allowed quarter-cell translation
and reindexing (verified exactly); bond lengths and weights are fixed.
Therefore homogeneous expansion terms are invariant under the finite
cubic group. At degree 2 there is just |k|²; at degree 4 two independent
invariants, degree 6 three. Even powers follow k→−k.

Let L(tv)=Σ_j t^j L_j(v) be the 8×8 weighted Bloch Laplacian. Use
unnormalized uniform u=(1,...,1), P=uu^t/8 and G=(L0+P)^−1−P.
Direct L0 characteristic polynomial has eigenvalues 0, 12b,16b,
(4b+12c) twice, (4a+4b+8c) three times. Hence zero is simple for all
positive a,b,c, and the eigenvalue admits an analytic expansion
λ(t)=Σ_j λ_j t^j. Normalize eigenvector v(t)=u+Σ_j v_j t^j with
u†v_j=0. Recurrence:
```
z_n=Σ_(j=1..n) L_j v_(n−j)
λ_n=u†z_n/8
v_n=G[Σ_(j=1..n) λ_j v_(n−j)−z_n].
```
All matrices have rational complex coefficients. Local central symmetry
makes L1 u zero, but fluctuations of L2 u contribute to λ4; replacing
the unit cell by an average bond stencil would miss these terms.
The exact acoustic coefficient for every direction is
D=(a+5b+6c)/16, with speed sqrt(D) in the supplied oscillator law.
At unit weights D=3/4, reproducing parallel .8660254 speed.

Write A_n,F_n,C_n for coefficients of |k|^n along axis, face diagonal
and body diagonal respectively (divide integer-direction t coefficients
by |v|^n). Symmetry makes equal A4=F4 sufficient for quartic isotropy;
A6=F6=C6 is necessary and sufficient at sextic (evaluate the elementary
symmetric polynomials in k_i²). Exact calculation gives
```
A4−F4=−(3a²−2ab−6ac+2b²+6bc)/(1536(b+3c))
A4−C4=4(A4−F4)/3.
```
At unit weights A4−F4=−1/2048. The speed is round only at leading
order. The quartic term can be made isotropic with positive original
bond weights iff c≥5b/3 and
a=b/3+c ± sqrt(9c²−12bc−5b²)/3.
For example a:b:c=2:1:5/3 is the double-root case.
This moves leading directional spread from O(k²) to O(k⁴)
without changing graph connectivity. The calibration is supplied.

## 2. Exact impossibility at sixth order using only original bonds

Set b=1 by homogeneity. Quartic isotropy forces a>1 and
c=(3a²−2a+2)/(6(a−1)). Substitute into the sextic corner difference:
```
A6−C6=−(36a⁴+18a³−227a²+320a−90)/(1658880 a²(a−1)).
```
Put x=a−1>0. The numerator is exactly
36x⁴+162x³+43x²+64x+57, strictly positive.
Thus no choice of the three positive microscopic bond weights achieves
isotropy through degree 6. This is a global algebraic obstruction, not
a numerical minimization. A single constant scaling cannot repair it.

## 3. Constructive extension: weakest positive extra degree-weight budget

Permit new same-sublattice translation edges on every site, with
integer translations in [−2,2]^3 except zero, tied across each cubic
signed-permutation orbit. They add a scalar Fourier symbol to the
whole 8×8 matrix, so all internal optical relaxation stays exact.
At the original unit weights, impose three linear constraints
A4=F4, A6=F6, A6=C6 on nonnegative new shell weights.
Minimize their total extra weighted outgoing degree (counts of
translations times weight). A feasible solution, exact rational:
```
sorted absolute displacement     count    weight per directed edge
(0,2,2)                         12       57/5242880
(0,1,2)                         24       571/655360
(1,1,1)                         8        2359/655360
```
All other translation shells zero. Total extra degree weight
65323/1310720 ≈ .0498375, compared to original average 13.5.
The three constraints have exact right hand side
(1/2048, −311/15728640, −1/2211840). The dual multiplier
(477/5, −876/5, 4617/10) satisfies every inequality for every allowed
shell; primal and dual objectives agree exactly. This proves optimal
weighted outgoing degree within this fixed extension ansatz and
radius-2 integer cube, not minimal number of edges or general
microscopic interactions. The graph degree itself increases by 44
weak directed neighbors per site, so small weighted cost is not
small physical coordination cost. No negative weights needed.

Acoustic band now satisfies, exactly through degree 6,
```
λ(k)=(51249/65536)|k|²−(651/32768)|k|⁴
     +(1547/1966080)|k|⁶+O(|k|⁸).
```
Leading directional speed spread thus begins at O(k⁶), not O(k²).
The overall speed changes; a global time-unit rescaling would match
speed if desired. That is not a derivation of c.

## 4. Actual computations and limits

Standalone `OPENBLAS_NUM_THREADS=1 python a15_dispersion.py` executed.
It uses SymPy exact matrices, verifies 48 point symmetries, exact
quartic/sextic difference identities, positivity proof and primal-dual
certificate. 1,485 Bloch matrix evaluations on three canonical
directions plus 96 random directions at five radii for three models.
At k=.4 speed spreads: unweighted 6.96377e−5; original retuned
6.62545e−7; positive extended 2.49800e−8 (about 2788-fold reduction).
At k=.2 extended spread 3.93699e−10; double precision at very small
k cannot resolve exact eighth-order term, so analytic order is the
certificate. Quartic/sextic cancellation concerns isotropy, not
absence of radial dispersion. The model is scalar and has one
acoustic branch, not Maxwell, chiral matter or Lorentz symmetry.
Fixed graph and couplings are supplied. It neither validates the
parallel absorber conjecture nor derives the atom's electromagnetic
force from quantum links. The new test demonstrates that a finite
symmetry can explain leading isotropy but cannot guarantee higher
order rotational invariance; actual dynamics and allowed interactions
matter.

## 5. The same anisotropy also corrects the acoustic Coulomb tail

In the supplied scalar graph only, work with the low-momentum acoustic
resolvent and smooth cutoff equal to one at the origin; use the Fourier
convention inverse (2π)^−3. At equal weights write
λ(k)=D|k|²+A|k|⁴+B Σ k_i⁴+O(k⁶),
D=3/4 and B=2(A4−F4)=−1/1024. Then
1/λ=1/(D|k|²)−A/D²−(B/D²) Σ k_i⁴/|k|⁴+O(k²).
The constant term has no long-range tail. The inverse transform of
|k|^−4, defined modulo polynomial contact choices, is −r/(8π).
Since Σ_i ∂_i⁴ r=(9−15Σ_i n_i⁴)/r³, the anisotropic leading
noncontact correction is
```
G_aniso(r,n)= B(9−15Σ_i n_i⁴)/(8π D² r³).
```
Relative to 1/(4π D r), the axis-minus-corner difference is positive
and equal asymptotically to 5/(768 r²). Quartic tuning removes this
r^−3 directional correction; sixth-order repair removes also the
anisotropic r^−5 term of the **acoustic eigenvalue resolvent**.
A full site-to-site Green function includes varying eigenvector
components and optical band contributions, so the conclusion is
not asserted for every vertex pair or for physical hydrogen energies.

For independent validation a smooth Gaussian regularization gives
F2=erf(αr)/(4πr),
F4=−[(r+1/(2α²r))erf(αr)+exp(−α²r²)/(α√π)]/(8π),
satisfying ∇²F4=−F2 exactly. The coded fourth derivative tensor
reconstructs the correction for six radii: at r=64 the measured
scaled relative axis-minus-corner coefficient .00650053 tends to
the exact 5/768=.00651042. Run `python a15_green.py`. This checks
the low-momentum Green correction not a full real-space lattice
inverse. Distinguishing wave anisotropy, static kernel anisotropy,
and site-local atomic effects is important.
