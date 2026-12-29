# Mediated six-chart dynamics and a nonlinear shared-metric obstruction

Baseline fb ef3e6 (full SHA fbef3e6e318dca4767204ace06c4d00fff05b679), [previous native Pascal overlap theorem](https://github.com/wilcompute/W33-Theory/blob/fbef3e6e318dca4767204ace06c4d00fff05b679/analysis/rocky_toe_replays/autonomous_record_frames_20261229/gravity.md). Read Pass13135 (spin from causal counts, 600-cell/glued families, copying costs and finite memory). Pass13136 only reserved at intake. Prior packet introduced a pairwise overlap-projected penalty and proved necessity of six canonical metric coordinates for the ordinary four independent first-class constraints and two physical pairs. It did not dynamically generate the lock or trace completion. Here test a simple local exchange, derive a stronger finite-strength positive local dynamical parent, distinguish its propagation speeds, and show why nonlinear reciprocal matter must see the coherent common metric rather than independent chart exponentials. Standard related ideas: [Kane–Lubensky compatibility-matrix mechanics](https://arxiv.org/abs/1308.0554), [Arsigny et al. log-Euclidean vs affine-invariant SPD geometry](https://doi.org/10.1137/050637996), [Al-Mohy–Higham matrix exponential derivative](https://doi.org/10.1137/080716426), earlier repo [conditional HKT closure](https://github.com/wilcompute/W33-Theory/blob/fbef3e6e318dca4767204ace06c4d00fff05b679/analysis/rocky_toe_replays/recursive_records_reciprocal_thresholds_20261229/gravity.md). The project-specific work is the spectra, finite local mediator construction, acoustic calibration, and its nonlinear matter mismatch. Targeted repo searches for "log metric", "sinh DeWitt", "normal-normal curvature supermetric", "matter normal bracket AB metric" reviewed prior diagonal curvature/affine momentum and canonical scalar results; no duplication of the six-chart mediator or Jensen obstruction found.

## 1. Native contact exchange yields the collective projector, but not a massless spin-two field

Take the six actual maximal equiangular axes in R³, with B_i=sqrt(3/2)(n_i n_i^T−I/3) forming a regular simplex in V=Sym_0(3). The site Hilbert is vacuum plus a five-color vector in V (six local states). On the six sites in an intracell K6, allow number-conserving negative exchange of an occupied color with a neighboring vacuum, amplitude −J, common to all edges and colors. Add onsite positive penalty Δ|B_i><B_i| for the missing component. In the one-excitation sector this exact physical exchange Hamiltonian is

  H=J I−6J Q+Δ R,   Q=|uniform><uniform| tensor I_V,   R=direct sum_i |B_i><B_i|.

The full dimension is 30. Q R Q acts as 1/5 on ran Q. Thus the five principal-angle blocks in orthonormal bases built from a uniform color and its nonuniform R component equal
  [[−5J+Δ/5, 2Δ/5], [2Δ/5, J+4Δ/5]].
The exact eigenvalues are
  λ±=(Δ−4J ± sqrt(Δ²+(36/5)JΔ+36J²))/2 (each 5),
  J (19), J+Δ (1).
For Δ≥0,J>0 the five-fold low sector is separated by J−λ−≥24J/5. For Δ→∞ it is the previous compatible sector f_i=P_i h. In fact the scalar uniform overlap tends from 1 at zero penalty to 4/5 at strong penalty, isotropic at all finite penalties by simplex symmetry. All 21 actual 30-dimensional Hamiltonians checked against exact formula, residual <3.7e−13. The local one-excitation Hilbert and simplex penalties are supplied; this is not decoding a genuine physical qutrit, nor deriving an interaction from the original paired creator.

Crucially, even if one includes an extra trace excitation per site on which R acts trivially, the uniform trace mode has λ_trace=−5J, strictly below λ− for Δ>0. Ordinary same-strength exchange does not select six degenerate canonical record modes. And intercell hopping of corresponding colors gives an ordinary additive cosine band, quadratic about its minimum, not two relativistic spin-two poles. In a positive displacement-spring realization the analogous H+5J I has a positive collective stiffness λ−+5J→6J/5 (tracefree sector is gapped). This is a concrete negative control: exchange is not automatically the compatibility lock.

## 2. Link mediators derive shared-overlap locking from local bilinear interactions

Now use canonical displacement coordinates f_i∈W_i=B_i^⊥ and independent conjugate p_i. Introduce a dynamical two-coordinate link a_ij in span(B_i,B_j) and independent conjugate momenta. The local positive parent stiffness (unit coefficient, set scales afterward) is

  E(F,a)=Σ_{i<j}||f_i−f_j−a_ij||².

Each term expands into onsite squares and pairwise bilinear interactions among two chart sites and their link mediator: a local three-register compatibility rule, not an imposed 24D inverse projector. Site and link coordinate directions and bilinear signs are supplied. This is an ordinary canonical harmonic model, quantizable as coupled bosonic modes; no finite spin truncation or hardware implementation assumed. Algebraically minimizing a_ij gives exactly the prior shared-overlap penalty E_lock(F). But a dynamic link is not the same as static elimination; compute the full normal modes.

Let A F be all raw differences; T the inclusion of the 30-dimensional orthonormal link-coordinate space into the 15 copies of V. On the 24 chart-coordinate space the stiffness blocks are [A^T A, −A^T T; −T^T A, I]. The map S:F→Σ_i f_i obeys S S^T=(24/5)I and A^T A=6I−S^T S; eigen l=6/5 on compatible images (5), l=6 on relative sectors (19). Previous exact lock E_lock=A^T(I−TT^T)A has eigen 0 (5),9/2 (10 antisymmetric),5 (9 symmetric). They share the same eigenspaces, hence A^T TT^T A eigen w=6/5,3/2,1. Every chart eigenvector couples to an orthogonal unit link direction with magnitude sqrt(w), leaving six pure link directions decoupled. The 54-dimensional stiffness therefore has exact eigenvalues

  0 (5), 11/5 (5),
  (7−sqrt31)/2 and (7+sqrt31)/2 (10 each),
  (7−sqrt29)/2 and (7+sqrt29)/2 (9 each),
  1 (6).

This is a finite gap (7−sqrt31)/2≈.7161178 above an actual five-coordinate common displacement manifold. Zero modes have f_i=P_i h, a_ij=f_i−f_j; no absolute preferred tensor h. The zero-mode symmetry is common shift f_i→f_i+P_i h, a_ij→a_ij+P_i h−P_j h. It is an internal compatibility symmetry, not spacetime refoliation.

**Trace completion without retuning in this mediated parent.** Extend every chart by the same independent trace coordinate I/sqrt3 (so local coordinate subspace W_i plus trace has dimension5, still missing B_i). The mediator spans stay tracefree. The same difference stiffness locks the scalar trace by the K6 Laplacian, adding one common zero and five modes at stiffness6. Thus the full 60D harmonic block has six common canonical coordinates and 54 gapped relative modes. The actual dense 60D stiffness matrix, formed from all local maps, matches the exact analytic spectrum to 1.5e−14.

**Finite onsite penalty.** The restrictions f_i∈W_i plus trace need not be infinite. Allow full six-component f_i, add positive ΔΣ_i |B_i:f_i|². Decompose into W plus trace part F and missing part x. Since the K6 difference operator has norm sqrt6, ||A_B x||²≤6||x||². Completing the square with half the penalty gives

  ||A_W F−T a+A_B x||²+Δ||x||²
    ≥ [Δ/(Δ+12)] ||A_W F−T a||² +(Δ/2)||x||².

For example use ||u+v||²+Δ||x||²/2≥Δ||u||²/(Δ+12) with ||v||≤sqrt6||x||. The zero-sector remains exactly six compatible common modes for fixed Δ>0, and on the orthogonal complement the stiffness gap is at least min[(Δ/(Δ+12))(7−sqrt31)/2,Δ/2]. This follows because the remaining (F,a) is orthogonal to the prior kernel. The full actual 66D stiffness tested at Δ=.01,.1,1,3,10,100. At Δ=1 the exact numerical gap .12701665 exceeds certified .05508599; at Δ=100 gap .71611782. All six zero eigenvalues have residual below 1e−14. This is finite-strength local canonical dynamics. It does not provide the negative DeWitt trace kinetic term or field constraints; integrating stable positive relative oscillators cannot by itself make that negative off-shell direction. Physical constrained TT dynamics remains to be built.

Adding local mediator stiffness κ>0 is an immediate falsifier of masslessness: in the compatible tracefree block the previous zero becomes (11/5+κ−sqrt[(1/5−κ)²+24/5])/2, with leading mass-squared 6κ/11. The common-shift symmetry must forbid such corrections. It is not guaranteed by generic information exchange.

## 3. The mediator must propagate; otherwise shared causal speed fails

At each spatial cell use identical lock described above. Between neighboring cells couple corresponding chart coordinates by positive gradient stiffness ρ_f and link coordinates by ρ_a. In a regular periodic translation-invariant nearest-neighbor lattice let x=K(k)^2≥0 be its ordinary lattice-gradient symbol. In the projected chart model the compatible tracefree dynamic block is exactly

  [[6/5+ρ_f x, −sqrt(6/5)], [−sqrt(6/5), 1+ρ_a x]],

while the common trace branch has ω²=ρ_f x. The near-zero branch expansion reads

  ω_TF² = (5ρ_f+6ρ_a)x/11
            − [(6/5)(ρ_f−ρ_a)²/(11/5)^3] x² + O(x³).

Thus if only original chart coordinates hop (ρ_a=0), the tracefree squared speed is 5/11 of the trace speed. Equal nonzero ρ_a=ρ_f restores one common exact lattice acoustic law for all six collective coordinates (the entire local stiffness matrix is shifted by a scalar x). The speed statement to first order follows also for finite Δ: the six zero eigenvectors are identical, so first-order perturbation weights are unchanged; higher-order formula needs hard subspace. It is a new condition on the actual primitive propagation, not a comparison of separately fitted speeds. 48 full 60D shifted spectral tests over κ=0,.01,.1,1, x=0,.01,.4,2 and three transport rates, maximum discrepancy 4e−14. A shared acoustic law has six branches here, not gravity's two: previous finite positive derivative penalties cannot remove surplus gapless modes uniformly. Gauge constraints rather than just spring stiffness remain essential.

## 4. Shared nonlinear metric must be formed before averaging actual matter couplings

Let h be the common traceless symmetric log-strain reconstructed from the lock. Its natural determinant-one metric candidate is g=exp(h), inverse Q=exp(−h). Because the six P_i average to (4/5)I, calibrate the individual chart logs h_i=(5/4)P_i h so that arithmetic mean h_i=h exactly. Each individual log is traceless, g_i=exp(h_i), determinant1. Suppose matter couples locally to these separate chart geometries and averages their gradient energies: Q_avg=(1/6)Σ_i exp(−h_i). Kinetic coefficient is one in fixed determinant-one backgrounds and equal matter amplitudes; scalar H_m[N]=1/2∫N(p²+∂φ^T Q_avg ∂φ), with canonical bracket. Its normal-normal bracket is D_m[Q_avg(N dM−M dN)] by direct integration by parts, exactly as in the previous scalar HKT comparator. The putative gravity inverse metric from the locked common h is instead Q=exp(−h). Are these the same beyond linear order?

**Exact no-go.** Strict concavity of log det on SPD matrices follows from its second derivative −tr(A^-1 δA A^-1 δA)<0 for nonzero symmetric variation. Hence log det Q_avg > average log det exp(−h_i)=0 unless all h_i identical. If all identical then h_i=h for every i, implying P_i h=(4/5)h, impossible for a nonzero h because P_i is a projector. Thus det Q_avg>1 for all nonzero h even though det Q=1. Matter infers a spurious volume change from a purely traceless strain. With distinct supplied scalar structure functions the common nonlinear constraint bracket cannot be exact. This is not a failure of ordinary universal coupling in GR; it is a failure of this specific averaging prescription in the native multi-chart mechanism.

Moreover the leading universal defect is precisely
  Q_avg − Q = (1/2) avg_i (h_i−h)^2 + O(||h||³),
  tr(Q_avg−Q) = log det Q_avg + O(||h||³)
                = ||h||_F²/8 + O(||h||³).
Indeed avg ||h_i||²=(25/16) avg ||P_i h||²=(5/4)||h||². No free linear calibration can remove this variance. The defect at second order is positive semidefinite as a matrix, regardless of orientation; its trace fixed by the native tight frame. The determinant inequality is nonperturbative. Coherently reconstruct h FIRST and exponentiate it (log-Euclidean averaging), exactly recovering Q, rather than independently exponentiate chart strain and average matter channels. This exposes a precise nonlinear requirement, not proof that the system implements that rule. A different physically defined common metric with recalibrated volume or other nonlinear matter laws remains possible and must be tested jointly.

Numerical actual icosahedral axes: 600 random strain matrices at six magnitudes .005 to 2. Mean reconstruction residual <3.7e−16, variance residual <6.7e−16, individual determinant residual <9e−15; every det Q_avg>1 and trace discrepancy positive. At norm .005, mean logdet/||h||²=.1249971124; at norm2 mean .14334635, strictly nonlinear. The full nonlinear inverse-metric difference is stored. Nothing relies on matching mere dimension counts.

## 5. Noncommuting finite-strain kinetic needs field-dependent exchange normalization

Even after reconstructing the common SPD metric, a constant kinetic in common log coordinates is not the known nonlinear first-class metric form except on commuting directions. This is independent of the preceding Jensen matter obstruction. For symmetric full log metric h (including trace), let g=e^h, canonical p conjugate to h and π conjugate to g. The cotangent change is p=(D exp_h)^T π. In an eigenbasis of h with eigenvalues λ_i, D exp multiplies diagonal variations by e^λ_i and offdiagonal ones by (e^λ_i−e^λ_j)/(λ_i−λ_j). Hence if M=g^(1/2) π g^(1/2), then

  p_ij = s_ij M_ij,  s_ij=2 sinh[(λ_i−λ_j)/2]/(λ_i−λ_j), s_ii=1.

The earlier conditional HKT theorem with supplied curvature demands signed DeWitt kinetic
  K=(1/√det g)[tr(M²)−(tr M)²/2].
In this actual log record chart the coefficient for an offdiagonal normalized p_ij is therefore s_ij^(-2), not the constant unit value obtained from the linear harmonic lock. Diagonal components retain trace sign/volume relation. For h=diag(s,−s,0), xy momentum normalized to unit Frobenius, the required weight is (s/sinh s)^2. At s=2 it is .3040873 and s=4 is .0214840, not one. Verified independently via finite matrix exponential directional derivatives at s=.1,.5,1,2,4, residual <3.3e−11. This is exact standard cotangent geometry applied to the six-chart physical variable, not a new GR theorem. It supplies a quantitative falsifier for carrying the successful linear exchange stiffness into nonlinear gravity without adding the necessary field-dependent weights. Previous affine Gaussian paired operators may help realize that nonconstant kinetic; simultaneous first-class constraints and actual native reciprocal matter remain unproved.

## Reproduction and scope

Run node gravity.mjs. Body executed in V8, deterministic frozen data. Actual finite matrices and primary literature linked above. No full repository CI, physical hardware, continuum Einstein law or derived Newton constant. Achievements: replace projected overlap by finite-strength local dynamic mediators; get six common metric coordinates with exact relative gap, find necessity of mediator transport for common speed, and expose two nonlinear tests that even perfect linear response fails. Further work: derive link mediator coordinate and common-shift symmetry from actual microscopic paired exchanges, obtain signed affine nonlinear kinetic and conserved covariant lapse generators from the same law; matter must couple to a coherent reconstructed metric. Positive harmonic model is not itself nonlinear spacetime gravity.
