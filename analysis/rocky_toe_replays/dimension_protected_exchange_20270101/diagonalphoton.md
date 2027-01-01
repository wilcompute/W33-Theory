# Full diagonal compact gauge dynamics on wider 3D boxes: dispersion is not residue

This is the direct dynamical continuation of unlockphoton.py. The latter gives exact relative-record-sector separation: at zero relative mixing the two-spin lock's all-triplet block equals the finite spin-1 diagonal gauge model for every J, and the energy of any singlet defect sector is at least J above the ground. Here we solve that actual diagonal block over growing open three-dimensional boxes at fixed local dimension and couplings. We compare the pure compact strong-coupling obstruction already proved using the Yarotsky stability theorem in [exchange records and physical gaps](../exchange_records_and_physical_gaps_20261231/photon.md), not claim that theorem again. Context: [Kogut–Susskind Hamiltonian gauge theory](https://doi.org/10.1103/PhysRevD.11.395), [finite quantum links and possible 3+1D Coulomb phase](https://arxiv.org/abs/hep-lat/9809084), [Yarotsky gap theorem](https://arxiv.org/abs/math-ph/0412040). No priority claim on finite-dimensional gauge links.

## 1. Complete neutral physical basis at fixed local spin dimension

Each directed edge carries e∈{-1,0,1}, a spin-1 electric representation with unit raising amplitude u from −1→0 and 0→1, annihilating the upper state. This is the exact all-triplet block of the two spin-1/2 record construction. Hamiltonian

    H = U Σ_e E_e²/2 − K/2 Σ_p (U_p + U_p†),   U=1,

where U_p shifts the oriented four-link plaquette circulation. There are no mobile charges in these tests; exact neutral Gauss B E=0. Edges and plaquettes are all those of the open cubical box. No continuum, unbounded-angle approximation or low electric-energy truncation *within* the fixed spin-1 theory is used.

Enumerate all neutral flux states by an exact layer-transfer rule. Within each horizontal layer, choose in-plane edge flux h; denote its two-dimensional divergence d=B_xy h. The arriving vertical flux vector a fixes the outgoing vector b=a−d uniquely by Gauss. Accept iff all b_i∈{-1,0,1}; require arriving zero at the first and outgoing zero at the last layer. Every allowed layer path is one global physical configuration and conversely. For a two-layer wide box, grouping d and −d makes this construction efficient. The actual complete basis counts are:

| shape | edges | neutral states |
|---|---:|---:|
|2×2×2|12|69|
|2×2×3|20|1,815|
|2×2×4|28|48,273|
|3×3×2|33|536,557|

Every state is independently checked by the full three-dimensional incidence matrix. The plaquette sparse shift action uses exact base-3 integer encoding, sorted search, and complete target-state equality checks. These are full physical finite boxes, not a one-loop subspace or an uncontrolled variational state.

An exact counting certificate gives the complexity of growing farther. On 2×2 layers the vertical flux is one of 19 zero-total integers in {-1,0,1}^4; define T_ab as the number of in-plane configurations with divergence a−b. The physical dimension is a_L=(T^L)_00. The verifier checks the rooted Krylov identity

    T⁴ e0 = 29 T³ e0 −63 T² e0 −9 T e0 +12 e0.

Hence all counts obey a_(L+4)=29 a_(L+3)−63 a_(L+2)−9 a_(L+1)+12 a_L, including a_0=1. For L5 and L6 these are 1,284,987 and 34,207,917. T's dominant numerical eigenvalue is 26.6214215. Exact two-boundary divergence matching with 3×3 horizontal layers yields **9,431,988,127 physical configurations on the isotropically enlarged 3×3×3 cube**. That last number is a count only, not a spectral simulation. Sparse exact ED at that isotropic size is not justified by presently available memory; tensor-network, rigorous bounds or other controlled many-body methods are necessary.

## 2. The actual open-boundary infrared scale and a geometric trap

For a path of n vertices, the vertex graph-Laplacian eigenvalues are μ_r=2−2cos(π r/n), r=0,...,n−1; the edge Hodge partner has the same nonzero values. On a Cartesian cubical box, the cochain Hodge Laplacian is the tensor-product sum of these factors. For each triple of directional indices r, a 1-form along direction i exists only if r_i>0. The gradient occupies one dimension whenever at least one index is positive; the co-closed 1-forms at that triple have multiplicity #(r_i>0)−1. There is no open harmonic 1-form. Consequently the entire positive spectrum of C^T C for face-edge curl C is

    λ(r)=Σ_i μ_(r_i), multiplicity #(r_i>0)−1.

The verifier compares every positive eigenvalue of the actual incidence curl against this formula on all four boxes. The smallest transverse λ is the sum of the lowest nonzero path eigenvalues on the two longest axes. In particular for 2×2×L, L≥2, λ_min=4−2cos(π/L)→2, not 0. Increasing just one dimension to infinity is therefore **not an infrared photon test**, even though the system is genuinely three-dimensional locally. The tests use a deterministic normalized f from the lowest positive curl eigenspace via its projector, avoiding an arbitrary degenerate eigenvector choice. The actual λ_min=(4,3,2.58578644,2) across the four shapes. Growth to 3×3×2 decreases the second transverse scale; none of the boxes realizes an isotropic thermodynamic or continuum limit.

## 3. Exact joint spectral diagnostics, not just a guessed dispersion

At each box/coupling, find the ground ψ by sparse eigensolver in the entire physical neutral sector. Define A=H−E0 and x=(E_f−<E_f>)ψ. The moments m_j=<x,A^j x> for j=0,1,2,3 are direct sparse operator products. The compact lattice Ward identity is verified:

    m1 = K/2 Σ_p (Cf)_p² c_p,    c_p=< (U_p+U_p†)/2 >.

Measured maximum residual is 1.19e−10. Relative spectral energy variance is m2 m0/m1²−1; a single sharp spectral pole would give zero. Direct conjugate-gradient solution of (A²+ν²)y=A x gives the actual finite imaginary-frequency susceptibility χ(iν)=2<x,y>; the linear system is strictly positive for ν>0. The one-vector lower witness (from the prior photon packet) is also checked:

    χ(iν) >= 2 m1² / (m3+ν² m1).

We use ν=√λ here. At the widest box this particular rigorous witness recovers 88.58% of the numerical joint response, using only cubic moments and no analytic continuation. All ten cases satisfy the inequality and converge the solver. These are numerical eigen/resolvent calculations, not exact analytic finite eigenvalues.

The matched Gaussian/noncompact comparator with the same supplied U,K and same curl λ has ω=√(UK λ), m0=√(K/U)√λ/2, χ(i√λ)=K/(UK+1). For K=2 (U=1), the actual fixed spin-1 results:

| shape | λ | measured mean ω | mean / Gaussian | m0 / Gaussian | χ / Gaussian | relative spectral variance |
|---|---:|---:|---:|---:|---:|---:|
|2×2×2|4|2.82908|1.00023|.483442|.483337|.025170|
|2×2×3|3|2.44919|.999878|.457189|.457390|.028945|
|2×2×4|2.58579|2.29253|1.00810|.441117|.440257|.032265|
|3×3×2|2|2.01928|1.00964|.430817|.429926|.038421|

This is a particularly cautionary result: **a completely compact fixed-dimension microscopic model produces an apparent Gaussian dispersion to within 1% across all four boxes, yet the actual electric residue is less than half of the bare Gaussian value and the relative spectral variance grows over these shapes.** A fitted cone velocity alone would misreport its excitation content. Conversely, reduced residue by itself would not disprove an interacting renormalized photon; the lower-band intensity and concentration must be tested as λ→0. The expected plaquette cosines average (.483554,.457672,.448806,.436644), which through the exact Ward identity explain much of the reduced bare-Gaussian residue. The data cannot yet distinguish a renormalized gapless phase from finite-box dispersion coincidences because λ bottoms out at2 in the largest measured box.

For both K=.5 and K=8, solve the first three boxes independently. At K=.5 the observed mean remains near 2 (2.061→1.999) while λ falls 4→2.586; mean/Gaussian rises 1.457→1.758, consistent with a strong-electric finite gap, not a proof at K=.5 of an all-volume theorem. This complements the previously proved sufficiently-small-K/U actual rotor obstruction. At K=8, contrary to naively assuming that more magnetic coupling in a fixed spin representation monotonically yields a Gaussian photon, mean/Gaussian is 1.631→1.636 and response ratio .212→.194. This high-K fixed finite electric dimension is not the controlled large-representation weak-coupling limit.

At λ=2,K=2 the direct scaled χ=.2866175 (positive), one-vector moment lower=.2538735. This is an actual positive finite dynamic spectral witness, not a lower uniform lim inf as λ→0. The latter, together with linear equal-time covariance and spectral concentration, would break the photon bottleneck. Prior all-volume strong-coupling no-go and separation of the relative lock do not select this required phase. With J>0 and zero mixing the data apply unchanged to the full two-record lock Hamiltonian by its exact block comparison; at finite relative mixing they describe only its diagonal comparator, not the whole interacting lock model.

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python diagonalphoton.py. Four full finite 3D bases, ten compact ground and dynamic response solves, all positive curl spectra independently certified and exact transfer counts. This is a new actual fixed-coupling growing-box benchmark; no isotropic continuum photon, Maxwell coupling, physical gravitational dynamics, or spontaneous dimension selection is claimed.
