# Single-copy round-sphere spectral convergence with a costly ultraviolet wall, and a winding-flow obstruction

**Intake and scope.** Previous packet physical_discriminators_20261230/sphere.md constructed a shrinking-range doubled Wilson regulator on S3. Its original-space antisymmetric bounded-degree polynomial class could not repair the exponentially small UV and ambient null modes. Here we challenge both restrictions: allow a degree growing slowly with refinement and a positive scalar spectral wall, rather than introduce a second spinor copy. This succeeds for the *free round sphere* but requires extremely large couplings. We then test a gauge-winding path on the actual repaired matrices and derive a precise obstruction to extending the free spectral convergence uniformly along that path. The result is a single SU(2)-fundamental Weyl control, not a full anomaly-free Standard Model regulator.

Read parallel chord_exchange_20261230/README.md at b5620eade (positive polar/arc weights, disturbed 3-sphere refinement); Life 0.71 arrived at ea24303478fbc3ffe5870eb0d4db48e5b8b24b21. Neither changes the spectral question; geometry and positive quadrature remain supplied here. Primary sources: Fang–Levitin–Vassiliev, [Spectral analysis of the Dirac operator on a 3-sphere](https://arxiv.org/abs/1605.08589); Hernández, Jansen and Lüscher, [Locality properties of Neuberger's lattice Dirac operator](https://arxiv.org/abs/hep-lat/9808010); Klinkhamer and Rupp, [Sphalerons, spectral flow, and anomalies](https://arxiv.org/abs/hep-th/0304167). The sphere spectrum, anomaly and spectral flow ideas are established. Novel contribution is the explicit growing polynomial repair within the project's positive kernel and an exact finite-mesh winding branch plus explicit continuum angular-momentum proof.

## 1. Single-copy repair with an ultraviolet cost

Keep A_p the normalized positive Hopf-quadrature kernel, K=A_p tensor I, B=U_spin†KU_spin. Previous exact joint eigenpairs (λ_l,λ_{l+1}) and reverse, λ_l = p!(p+2)!/[(p-l)!(p+l+2)!], λ_{p+1}=0, have multiplicity (l+1)(l+2) per directed pair. Choose the sign of D_p=(p+3)(K-B)/2 so a constant spinor has positive 3/2 energy. Define W_p=(p+3)[(1+λ_1)I-K-B]/2. On either directed edge,

    d_l=(p+3)(λ_l−λ_{l+1})/2,
    w_l=(p+3)(1+λ_1−λ_l−λ_{l+1})/2.

Here w_0=0, w_l is strictly increasing, and the joint-null block has d=0, w=p+3/2. Use integer L=max(1,min(p-1,floor(p^(1/8)))) for p≥2, threshold T=sqrt(w_L w_{L+1}) and degree

    m=ceil[6 log(p+3)/log(w_{L+1}/w_L)].
    H_p=D_p+(W_p/T)^m.

All these are supplied coefficients, not dynamical predictions. H_p is exactly Hermitian on the **original** spinor Hilbert space. On the directed edges its energies are ±d_l+r_l, r_l=(w_l/T)^m. Joint-null energies are ((p+3/2)/T)^m. Monotonicity and the balanced threshold give the sharp bounds

    l≤L:    0≤r_l≤(p+3)^(-3),
    l≥L+1:  r_l≥(p+3)^3.

The bare |D_p|≤(p+3)/2, so the entire high subspace escapes to positive infinite energy, including ambient nulls. At fixed l, d_l→l+3/2 and r_l→0. Uniformly l≤L, the product λ_l=prod_{k<l}(p−k)/(p+k+3) gives λ_l=1−l(l+2)/p+O(l^4/p²); therefore d_l/(l+3/2)→1 uniformly on this range. A sequence l→∞ inside the kept range also escapes every bounded window. This proves one-copy bounded-energy spectral convergence (multiplicity (l+1)(l+2) per sign and fixed l) without needing exponentially steep interpolation of the smallest λ themselves. It deliberately shifts the UV to positive energy; exact sign/spectral symmetry outside the continuum window has been sacrificed.

The asymptotic expansion gives w_L=L(L+3)(1+O(L²/p)), while the identity w_{L+1}−w_L=d_L+d_{L+1} gives difference 2L+4+o(L). Thus log(w_{L+1}/w_L)~2/L, m=Θ(L log p). The operator norm unfortunately grows superpolynomially: log ||H_p||=Θ(L log² p) since the joint-null wall is ((p+3/2)/T)^m and T~L². This is an escape from the previous fixed-degree polynomial obstruction, not a bounded-rate microscopic law.

## 2. A strictly shrinking geodesic range even after polynomial amplification

Truncate the positive kernel A beyond angle δ_p=min(π,sqrt[16(m+10)log(p+3)/p]). When δ_p=π, the truncation is exact. Otherwise the prior weighted Schur tail bound gives

    ||A-A_cut|| ≤ C p^(3/2) exp(-p δ_p²/4)
                = C p^(3/2) (p+3)^(-4(m+10)).

The same applies to the spin-twisted B. Thus ||D-D_cut|| and ||W-W_cut|| are at most C p^(5/2)(p+3)^(-4(m+10)). Noncommuting matrix powers obey the telescoping bound ||X^m−Y^m|| ≤ m max(||X||,||Y||)^(m−1)||X−Y||. Since T≥1 for large p and the scaled W norms are bounded above by 2(p+3), this proves ||H_p−H_p_cut||→0 even after superpolynomial amplification. Each factor W_cut has geodesic range ≤δ_p, so the repair term has range ≤mδ_p=O(p^(−5/16) log² p)→0. Weyl perturbation bounds give the same free bounded-spectrum convergence on actual finite-range matrices. This is strict shrinking *physical* geodesic range with growing graph neighborhood and huge operator norm, not bounded microscopic coordination or Lieb–Robinson velocity.

Illustrations (these are analytical parameter calculations, not enormous dense matrices): p=64 wall norm log10≈30.19; p=10^6 log10≈1200.18, range bound still the full sphere; p=10^16 L=100, m=11271, raw range bound 0.290646, norm log10≈135059.31. The bound is deliberately conservative and reveals that this mathematical escape is extremely costly. Direct p=2,3 positive-quadrature matrices (128 and 300 points / 256 and 600 spin modes) reproduce the complete repaired spectrum with max relative residual 2.09e−14 and absolute low-energy discrepancy below 8.3e−12; their finite range cutoff is π, so they are algebra tests, not practical locality demonstrations. The asymptotic proof, not those small meshes, establishes shrinking range.

## 3. Exact winding gauge-path spectral flow

The free success does not survive a fundamental non-Abelian gauge consistency test. Give the spinor an independent SU(2) fundamental isospin; let U_iso(x)=rho(x) on isospin only. Consider the supplied operator path

    H_p(s)=(1−s)(H_p tensor I_2)+s U_iso† (H_p tensor I_2) U_iso, 0≤s≤1.

The endpoints are exactly unitarily equivalent. This straight interpolation is an explicit comparator (not the unique interacting gauge prescription); in the low fixed-band limit it is the continuum Weyl operator in the left-invariant frame coupled to the background s U† dU, a winding-one pure-gauge endpoint.

Crucially the normalized constant spin/isospin singlet ψ=weighted constant ⊗ (|01>−|10>)/sqrt2 has an exact crossing on this finite path. Constant spinors have K=1, B=λ_1 and W=0, so H_pψ=+3/2 ψ. The singlet is invariant under U_spin U_iso. Consequently U_iso ψ=U_spin† ψ has K=λ_1, B=1, W=0, and H_p acts by −3/2. Therefore

    H_p(s) ψ=(3/2−3s) ψ

exactly, independent of p, polynomial degree or wall strength. The finite endpoint negative counts agree by unitary equivalence, so net signed spectral flow of the entire matrix is zero. Since the known singlet crosses downward once, its orthogonal complement must have at least one compensating upward crossing (net one). This conclusion holds even if crossings occur simultaneously. It is not a failure of low-mode vacuum convergence; it is a failure of the stronger uniform single-copy spectral condition along this winding path. The argument also applies to any continuous finite matrix path with unitarily equivalent invertible endpoints that preserves the intended isolated downward branch, irrespective of its detailed interpolation.

Independent continuum check: with orbital spin j=0,1/2,1,..., spin Pauli σ and isospin τ, the intended operator is

    D_s=3/2+2 σ·J+s σ·τ.

The unacted-on regular-representation index contributes multiplicity 2j+1. Decompose J+S+I with S=σ/2 and I=τ/2. For j>0 the total angular momentum j+1 has energy 3/2+2j+s, and j−1 (when present) has −2j−1/2+s. They keep their signs. The two copies of the total-j sector are described by a 2×2 matrix using spin-isospin singlet and triplet:

    [[3/2−3s,           2 sqrt(j(j+1))],
     [2 sqrt(j(j+1)),   −1/2+s       ]].

Its determinant is −3(s−1/2)^2−4j(j+1)<0, so exactly one eigenvalue of each sign for every j>0. At j=0 only the singlet with energy 3/2−3s and triplet with energy 3/2+s remain. The target continuum operator thus has precisely one downward zero crossing, with no other compensating branch. This is the explicit winding/fermion-number spectral flow anticipated by APS-type results. The distinction from the SU(2) Witten global gauge anomaly (which concerns π4) matters; the winding path considered here is π3, not by itself a derivation of a π4 gauge anomaly. In particular the single fundamental Weyl control does not prove a general anomaly-free interacting chiral no-go. A physical anomaly-free construction might use charge-weighted cancellation across species, composite sectors, anomalous fermion number, or different spectral organization. This exposes a new necessary test rather than closing all those possibilities.

## 4. Actual gauge-flow replay

The script chiral.py builds the p=2 and p=3 matrices on full Hopf samples, with isospin dimensions 512 and 1200. It computes all 22 full spectra on 11 interpolation values, checking the known branch vector and endpoint inertia. At both p, the negative count at s=0 and s=1 is 16. At s=.1 it is 7, at .5 one zero with seven negatives, at .51 eight negatives, at .9 eight negatives, and at s=1 back to 16. The known singlet vector residual stays below 3e−12. Thus actual complement flow has net one upward crossing; the extra events near the boundary are distinct from the continuum branch exactly at .5. The exact complement net-count argument does not claim to resolve each individual crossing at these coarse samples. All 221 continuum angular-momentum spectra (j≤6, 17 s each) agree with the explicit sector formula to 4.1e−14, and set the signs independently. The parameter table uses high precision Decimal to avoid subtractive cancellation at large p; it is not a 10^16-point computation.

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. The complete standalone entrypoint ran successfully. JSON frozen results record finite spectra, threshold parameters, and continuum comparisons. No CI, hardware, non-Gaussian interacting chiral phase, or dynamical gauge fields demonstrated. The next serious target is a genuinely gauge-covariant, anomaly-compatible regulator with controlled microscopic norm whose finite-volume spectral and composite response uniformity can survive nontrivial gauge paths; a fixed free vacuum spectrum cannot certify it.
