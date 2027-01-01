# An actual Lorentz-invariant hyperuniform record process from compact arithmetic Lorentz lattices

## Prior result and new target

The reciprocal-volume packet's `causalvac.py` found a compensated nonnegative Lorentz-invariant covariance spectrum with nonnegative pair density, but no all-order positive point process. It also proved that an everywhere-sub-Poisson Lorentz-invariant spectral covariance must be Poisson under the positivity assumptions. Parallel Pass13182 studied a given-four-volume constraint: constant terms become silent but transition energy survives; Pass13183 obtained a given-four-volume estimate still 21 times observed. Pass13186 develops circle/height alignment but leaves tension and cosmological beginning open. These are distinct from the process-level question solved below. Here we build an actual stationary simple point process, not merely an admissible two-point kernel. Neither a physical cosmological stress normalization nor a quantum dynamics is inferred.

Primary mathematical context:
- Garrett's [compactness of anisotropic arithmetic quotients, theorem 3.0.5](https://www-users.cse.umn.edu/~garrett/m/v/cptness_aniso_quots.pdf).
- Kolpakov, Reid and Slavich, [Embedding arithmetic hyperbolic manifolds](https://arxiv.org/abs/1703.10561) (arithmetic simplest-type groups, anisotropic ternary spatial form with 7; see also the exact elementary descent below). 
- Bombelli, Henson and Sorkin, [Discreteness without symmetry breaking](https://arxiv.org/abs/gr-qc/0605006) (Poisson sprinkling / equivariant finite-valency obstruction).
- Marklof and Strömbergsson, [The distribution of free path lengths in the periodic Lorentz gas](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n3-p12-p.pdf) (Haar random affine lattices in a different setting). The construction below uses a **compact Lorentz subgroup orbit**, not the full Haar space of unimodular lattices; the latter has a different second moment.

## 1. A compact Lorentz orbit with nonzero invariant pair distance

Use physical coordinates Minkowski metric η=diag(1,1,1,-1), matrix A=diag(1,1,1,sqrt(7)), and lattice L=A Z^4, with integer Gram Q=A^TηA=diag(1,1,1,-7).

For an integer vector (x,y,z,t), q=x²+y²+z²−7t². This rational form is anisotropic: if q=0 and t odd, reduction mod 8 demands three square residues sum to 7, impossible. If t even, reduction mod 4 forces x,y,z all even (all three squares sum to 0 only when all are zero mod 4); divide by 4 and repeat. t=0 forces the whole vector zero. Clearing denominators gives rational anisotropy. Thus every nonzero lattice vector has |η(v,v)|≥1.

Let G=SO⁺(3,1), the connected proper orthochronous Lorentz group, and Γ={g∈G:gL=L}. The integral orthogonal arithmetic group of Q, conjugated by A and restricted to the connected component, gives Γ. By the compact arithmetic quotient criterion, G/Γ is compact. There is also a direct demonstration using Mahler's compactness criterion:

1. Every lattice in the orbit G L has fixed covolume sqrt(7), and every nonzero vector has Euclidean norm ≥1 because |η(v,v)|≤|v|_E². Thus the orbit is precompact in the space of fixed-covolume lattices.
2. Given a converging sequence g_j L, choose bases g_j A U_j converging to an invertible matrix, with U_j∈GL(4,Z). Their Gram matrices are U_j^T Q U_j, integral and converging, hence eventually constant.
3. Fix an index j0 in the constant subsequence. U_j U_j0^{-1} preserves Q. Pass to a subsequence in a single one of the finitely many real Lorentz components and choose j0 in that component so that A U_j U_j0^{-1} A^{-1}∈G. These are stabilizer elements. Multiplying g_j on the right by them gives converging representatives in G. Thus G/Γ is compact.

Haar probability measure on G/Γ exists (unimodular G, cocompact discrete Γ). Sample a random lattice Λ=gL by this normalized Haar law, then conditionally sample u uniformly from R^4/Λ, and let the point configuration be

    X = Λ+u.

This is a genuine all-order positive random simple, locally finite point configuration. Its intensity is ρ=1/sqrt(7). Translating X translates the uniform torus variable, so the process is stationary. A Lorentz transformation h sends Λ to hΛ and the uniform torus variable to a uniform variable modulo hΛ; left Haar invariance therefore makes X Lorentz invariant in law. No uniform distribution over all Lorentz boosts is asserted or needed. The quotient by the lattice symmetry is crucial. Every bounded region has uniformly bounded count because the systole ≥1 gives disjoint Euclidean balls of radius 1/2 around its points.

This is a non-Poisson process: actual pair differences belong to quantized nonzero invariant shells η(v,v)∈Z\{0}. It is translation-nonergodic because the lattice of differences itself is a nonconstant translation-invariant random variable. Conditional on Λ, the uniform coset translation is ergodic for R^4 translations. The ensemble with the extra Lorentz action is invariant; this is not a pure clustering quantum vacuum or a model of spontaneous local Lorentz invariance. Each realization has an arithmetic lattice structure, but not a canonical Lorentz frame (see Section 4).

## 2. Exact invariant spectral hole and hyperuniformity

Use ordinary Fourier covectors k in angular units, i.e. periodic characters exp(i k·x) and reciprocal lattice 2πΛ*. For Λ=gL the dual is g^{-T}L*, and g^{-T} preserves η. A dual vector before transformation is k=2π A^{-T}m. Therefore

    η(k,k) = (4π²/7)[7(m1²+m2²+m3²)−m4²].

A zero value forces m4 divisible by 7, then m1²+m2²+m3²=7(m4/7)², already excluded. Every nonzero reciprocal point obeys

    |η(k,k)| ≥ 4π²/7,  |k|_E ≥ δ = 2π/sqrt(7).

In particular the entire reciprocal lattice spacing is ≥δ for every allowed boost and the nonzero spectrum avoids an **open invariant neighborhood of the light cone**.

For a Schwartz function f, the count statistic N_f=Σ_{x∈X} f(x) has conditional mean ρ∫f independent of Λ. Poisson summation over the uniform translation torus, followed by Fourier orthogonality, gives

    Var(N_f | Λ)=ρ² Σ_{0≠k∈2πΛ*} |fhat(k)|².
    Var(N_f)=E_Λ Var(N_f|Λ).

The ensemble covariance spectral measure (up to the usual Fourier 2π convention) is a positive measure supported on countably many nonzero timelike/spacelike invariant shells. This support is Lebesgue-null, hence the earlier theorem requiring spectral covariance dominated by Poisson Lebesgue measure does not apply. We have explicitly escaped the earlier two-point obstruction by a singular, compensated spectrum.

For normalized Gaussian f_R(x)=(2πR²)^−2 exp(−|x|²/(2R²)), Fourier magnitude squared exp(−R²|k|²),

    Var(N_fR|Λ)=ρ² Σ_{k≠0} exp(−R²|k|²).

To bound uniformly, pack disjoint radius δ/2 balls about reciprocal vectors. The number in shell j≤|k|/δ<j+1 is at most (2j+3)^4≤625 j^4 for j≥1. With x=e^(−δ²R²),

    Var(N_fR) ≤ 625 ρ² Σ_{j≥1} j^4 exp(−δ²R² j²)
             ≤ 625 ρ² x(1+11x+11x²+x³)/(1−x)^5.

Thus the full ensemble smooth count-density variance vanishes exponentially at large R. Comparison to Poisson variance ρ/(16π²R⁴) yields conservative upper ratios:
- R=2: 9.51875e−5.
- R=3: 2.73106e−16.
- R=5: 1.36321e−54.

These lengths are in the **supplied lattice's spatial unit**, not Planck or measured physical units. Actual identity/boost conditional variances can be lower than these uniform bounds.

The process also has hyperuniform sharp Euclidean spherical count fluctuations. For the indicator of a radius R four-ball, Fourier transform (2π)^2 R² |k|^−2 J₂(R|k|). For Rδ≥1, the standard Bessel estimate |J₂(x)|≤C x^−1/2 (some universal finite C) bounds its squared magnitude by (2π)^4 C² R³|k|^−5. By dyadic packing, number in shell [2^jδ,2^(j+1)δ) is ≤625·2^(4j), so Σ|k|^−5 ≤1250 δ^−5. Therefore the full count variance is O(R³), slower than volume R⁴, a genuine (sharp-window) hyperuniform process. The sum and bound can be extended to the ball indicator by the same torus Fourier Parseval identity (the periodic count is bounded and square integrable). This proof concerns Euclidean balls and their Lorentz transforms, not arbitrary causal diamonds or a curved cosmological past region. RMS density fluctuations have upper order R^−5/2 for these sharp balls. The much faster Gaussian decay arises because smooth windows reject high frequency; neither exponent alone is a physical vacuum-energy law.

### Optional tunable Poisson floor, not constant derived

Independently retain each lattice point with probability p. Conditional Bernoulli thinning gives intensity pρ and variance

    Var(N_f(thinned)) = p² Var(N_f(lattice)) + p(1−p)ρ∫f².

Thinning preserves stationarity and exact Lorentz invariance of the ensemble, and gives an explicit all-order process with smooth IR variance approaching fraction 1−p of the matching Poisson variance. This can realize a desired finite suppression while maintaining Poisson-like large-R scaling, but p is supplied. For the old 140 RMS overshoot, p=1−1/19600; for the parallel 21 RMS overshoot, p=1−1/441 (only if the same conversion of variance to physical density is separately justified). These are not predictions. Without thinning the Gaussian suppression overcorrects the earlier density estimate by exponentially many orders.

## 3. Conditional dimension selection

Meyer's theorem states that a rational indefinite quadratic form in ≥5 variables represents zero nontrivially (reference: [Embedding arithmetic hyperbolic manifolds](https://arxiv.org/abs/1703.10561)). Thus a full-rank Lorentz lattice with rational-integral anisotropic Gram, and hence this exact compact-orbit/invariant-hole mechanism, is possible only in spacetime dimension ≤4. The explicit Q above realizes dimension four. In higher dimensions any full-rank rational-integral Lorentz lattice has rational (hence integer after clearing denominators) null vectors; its dual rational form is also isotropic. This is a distinct conditional upper-dimensional criterion, complementary to the earlier ideal tetrahedron closure theorem. It does not rule out all other discrete Lorentz-invariant processes in higher dimension, nor does it derive why the universe chooses this quadratic form or lattice scale.

## 4. The unavoidable locality tradeoff: no null pairs and no intrinsic finite valency

The same arithmetic anisotropy that makes a compact Lorentz probability law and opens the spectral hole also implies **no exactly null-separated points**. Thus this lattice by itself cannot implement the native future-null elementary exchange geometry. Its count spectrum has no massless shell, so interpreting count fluctuations directly as an electromagnetic photon is not possible.

Moreover, the lattice stabilizer contains explicit infinite Pell boosts acting in each (x_i,t) plane. In integer coordinates the 2x2 block is

    [[8,21],[3,8]],     8²−7·3²=1.

In physical coordinates it is [[8,3sqrt(7)],[3sqrt(7),8]], a proper orthochronous boost. Every nonzero lattice vector has nonzero component in at least one such plane. Because the two eigenvalues 8±3sqrt(7) are positive, reciprocal, and neither is a root of unity, its orbit under the corresponding infinite boost powers is infinite.

A deterministic Lorentz-equivariant intrinsic neighboring set at one point must be invariant under the stabilizer, and hence no nonempty finite set exists. Nor does independent stochastic selection of a finite-valued set help if its conditional law is stabilizer invariant: for each candidate vector along its infinite orbit, inclusion probability is constant; the mean fraction of the first M distinct orbit points selected tends to zero almost surely if the set is finite, bounded convergence gives inclusion probability zero. Countability then makes the selected set empty almost surely. This is an elementary obstruction specifically for our arithmetic lattice, complementing the known Poisson finite-valency no-go. A canonical finite direction frame is likewise impossible for the bare lattice. Nonlocal edges, auxiliary relational marks that are not invariant under the lattice stabilizer, or relaxed exact Lorentz invariance would be required to obtain nontrivial local dynamics.

## 5. Conserved stress comparator and limits

One can construct a distribution-valued conserved tensor from the count fluctuation scalar φ=N−ρ dx by the covariant improvement operator T_{μν}=(∂_μ∂_ν−η_{μν}□)φ (overall sign/normalization arbitrary). Fourier mode tensor proportional to k_μ k_ν−η_{μν}k² obeys k^μ T_{μν}=0 and trace −3k². The actual support contains both timelike and spacelike nonzero shells. This is a **formal comparator**, not derived stress-energy, an independent positive energy density, a vacuum equation of state, or an action. In particular Fourier amplitudes are signed fluctuations and conservation prevents replacing φ directly by a local variable cosmological Λ(x)η. If T were purely local vacuum form with arbitrary varying Λ, ∇·T=0 would require constant Λ. The earlier timelike positive-covariance pressure bound remains applicable to its timelike sector; the spacelike sector is not covered by that theorem. The constant mean and any actual conserved matter interaction remain open. Neither the arithmetic process nor thinning implements the parallel fixed-volume action.

## 6. Reproducible checks

Run `OPENBLAS_NUM_THREADS=1 python realvac.py` (NumPy). The executable produces:
- 194480 exact nonzero integer checks of primal and dual shell arithmetic, plus mod-8 and mod-4 descent tables; these finite controls are not the proof of all-order anisotropy.
- 3 exact integral Pell boost matrices and 4992 exact non-return/orbit-norm checks.
- Eight deterministic finite rapidities testing transformed primal/dual forms, and 25 conditional Gaussian variances with 19^4 exact Fourier-grid torus shift quadrature (Parseval), explicit omitted-tail bound and rigorous uniform analytic packing upper.
- 64 real conserved Fourier-mode Ward controls for the improvement tensor.

The finite numerical boost list is **not a sample from Haar on the arithmetic quotient**. Existence, invariance and hyperuniformity of the all-order process follow from the analytical compact quotient and shift argument, not finite averaging. Every test is deterministic and standalone. The construction requires a supplied anisotropic lattice, globally correlated orientation, uniform quotient law and shift; it is translation nonergodic, lacks finite intrinsic valency and exactly null pairs, and leaves all physical coupling and vacuum stress questions unresolved.
