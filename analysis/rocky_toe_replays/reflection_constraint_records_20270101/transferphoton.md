# Beyond brute force: a positive flux transfer network and a rigorous compact energy lower certificate

This targets the diagonal spin-1 gauge block of the separated relative-lock construction (unlockphoton.py) and the exact physical-box benchmark of diagonalphoton.py. The latter reached 536,557 states on 3×3×2 and counted 9,431,988,127 on the isotropic 3-cube. The present method contracts trial states on boxes many orders of magnitude larger and derives a separately certified all-volume lower bound on the true ground energy. Importantly it also finds a concrete spectral-observable failure despite modest energy error. Related primary context: [Kogut–Susskind Hamiltonian formulation](https://doi.org/10.1103/PhysRevD.11.395), [3+1D finite-density quantum-link tensor networks](https://doi.org/10.1038/s41467-021-23646-3), [Qlink Coulomb-phase possibility at sufficiently large representation](https://arxiv.org/abs/hep-lat/9809084), and the established [Yarotsky weak-perturbation gap theorem](https://arxiv.org/abs/math-ph/0412040). The previous TOE photon packet already applied the latter gap theorem; this packet does not claim to solve the missing Coulomb-phase lower spectral bound.

## 1. Fixed-coupling compact variational transfer network

Use the same hard-truncated spin-1 U(1) neutral Gauss model

    H = U sum_l E_l²/2 - K/2 sum_p (U_p+U_p†),

at U=1,K=2, with E∈{-1,0,1} and unit raising/lowering on allowed values. This is the actual zero-relative-mixing all-triplet ground block of the prior two-record Hamiltonian. On an open n_x×n_y×L box choose a simple one-parameter positive variational wavefunction

    ψ_r(E) = r^(||E||²/2) / sqrt(Z_r),  only configurations div E=0,

with r>0. This is a supplied variational state, not asserted to equal the true ground. Its squared normalization is the partition sum of conserved integer electric flows.

Across each horizontal layer let a,b be the incoming/outgoing vertical electric vectors, zero total flux. Let h be the within-plane edge currents; Gauss is B_xy h=a-b. Define the exact finite sum

    F_r(d) = sum_{h: B_xy h=d} r^(||h||²),
    T_ab = r^((||a||²+||b||²)/2) F_r(a-b).

The shared vertical half-weights multiply to full r^||E||². With e0 the all-zero boundary, Z_r=e0^T T^L e0. This factorization follows exactly by layer Gauss elimination and includes all allowed configurations. It is not a truncation in the number of Wilson loops. On 2×2 there are 19 transfer boundary states and on 3×3 there are 3,139 (enumerated by within-plane divergence and cutoff); the 3×3 transfer is at worst a 3,139² matrix. At r=1 both within-plane and vertical weights are unity, so T directly counts all true neutral physical spin-1 basis states. The normalization log10 at length16 on 3×3 is 65.2952 (estimated by numerical matrix powers and Perron normalization) rather than a brute simulation of those configurations. The 3×3×2 special case matches the already established dimension536,557. No purported exact integer for 3×3×16 is inferred from floating logarithms.

Every electric energy term and oriented magnetic plaquette term also contracts exactly in this transfer family:

* Electric insertion is r dT/dr (one horizontal layer plus halves of adjacent vertical energies).
* A horizontal plaquette circulation c replaces each summand by r^||h||² r^(h·c+||c||²/2) if h+c is inside the cutoff. The transfer modification is local to one layer.
* A vertical plaquette through horizontal edge i→j uses a + shift of that edge on the first layer and a − shift on the next layer. The shared intermediate b additionally shifts b_i→b_i−1,b_j→b_j+1. The resulting insertion is T_e+ diag(v) T_e− with v_b=r^(-b_i+b_j+1) when allowed, else0. Because of h→−h, T_e−=(T_e+)^T. This accounts for all four-link gauge shifts jointly, not separate classical magnetic estimates.

At finite L use the actual open e0 boundaries; at L→∞ use the normalized positive Perron vector q with eigenvalue Λ, replacing each one-layer insertion by q^T M q/Λ and the two-layer insertion by q^T M q/Λ². All quantities are exact transfer formulas; the supplied computations evaluate them in double precision. Independently reconstruct the 69-state actual cube wave function and CAR-free compact plaquette shifts, and verify direct energy expectation against transfer contraction for all five r values to <1e−11.

Results at K=2, r=.6:

| cross-section | L=2 | L=4 | L=8 | L=16 | infinite strip |
|---|---:|---:|---:|---:|---:|
|2×2|−.480624|−.594907|−.652326|−.681036|−.709747|
|3×3|−.642670|−.789340|−.862926|−.899726|−.936526|

All columns are energy per physical vertex. Among the five tested r values (.2,.4,.6,.8,1), .6 gives the lowest energy for each cross-section. This is a finite scan, not a fully optimized tensor-network state. To transfer a finite-box variational upper to a truly large periodic three-dimensional lattice, tile disjoint boxes of these dimensions, put every crossing edge into |E=0>, and prepare the tensor product of their neutral states. Global Gauss is exact (each tile is already neutral). Every magnetic plaquette crossing a tile boundary changes at least one vacuum crossing edge and has zero expectation; boundary electric energies vanish. Thus for dimensions divisible by tile extents the same energy per vertex is a variational upper in the full periodic model. Taking long tiles in this construction yields the infinite-strip upper formula. This is a rigorous variational principle; numerical displayed values are not outward-rounded exact interval bounds.

The prior full 3×3×2 compact ground had energy per vertex −.672602536. The current product-flux amplitudes give −.642670043 on that same shape at r=.6, about 4.45% higher in magnitude. The larger strips improve the bulk variational upper because their boundary loss shrinks; the finite cross-sectional boundary remains. They do not estimate the exact isotropic vacuum to 4.45%.

## 2. Volume-uniform exact lower from an unrestricted cube comparison

A common mistake in open subbox lower bounds is to enforce zero divergence on its boundary; a subbox inside the global physical ground can carry incoming and outgoing flux and need not be in its neutral sector. We instead use the entire 3^12=531,441 cube Hilbert space, with every boundary electric divergence allowed.

On a periodic cubic lattice of extent at least3 with the standard full elementary incidence, each link is in four elementary cubes and each plaquette in two. Let

    H_c = U/8 sum_edge in c E² - K/4 sum_face in c (U_p+U_p†).

Summing H_c over all translates reproduces exactly the global Hamiltonian (one cube per vertex). Therefore H≥N min spec(H_c) on the full product Hilbert space, and also on the physical neutral subspace. This is an Anderson-type cluster bound; there is no assumption of a neutral open-boundary ground.

For U=1,K=2, 8H_c is integer symmetric with nonpositive offdiagonal elements. Its diagonals are Σ E². Each oriented plaquette shift contributes offdiagonal −4. Use C=13I−8H_c entrywise nonnegative, and the Collatz inequality: for every strictly positive vector v,

    min spec(8H_c) >= min_i ((8H_c v)_i/v_i).

This follows by applying the Perron upper bound to C, even if C is reducible. The verifier assigns every cube state to its exact boundary divergence sector (130,193 distinct sectors). Since C never changes divergence, a positive integer power iterate may be independently normalized by each sector's own maximum. Start v_i=10^7; update v_i←max(1,floor(10^7(Cv)_i/max_same_sector Cv)). Every iterate is positive integer; the floor changes the trial vector but cannot invalidate its certificate. For the final rational cutoff m/10^6 we check **all 531,441 integer inequalities** (8H_c v)_i*10^6 ≥ m v_i, then divide by eight. No eigensolver error enters this bound. Integer sizes are checked to stay within int64 range.

| iterations | certified lower per vertex |
|---:|---:|
|0|−6.000000|
|10|−2.501505|
|40|−2.493399|
|80|−2.493399|
|120|−2.493399|

An independent numerical ground solve of the unrestricted cube gives −2.49339637047, close to the rigorous certified local minimum bound. Thus the true periodic bulk ground energy per vertex is at least −2.493399 at K/U=2, independently of volume and without knowing its gauge phase. Together with the transfer upper (approx −.936526 for the 3×3 infinite-strip tiling), it narrows the possible energy but the interval remains far too wide to extract a spectral mass or phase transition. Larger overlapping clusters or improved local operator decompositions are concrete future routes to improve the *certified* lower, not simply a larger variational fit. Neither energy bound is a bound on the lowest magnetic excitation.

## 3. Variational energy is not a certificate for photon spectral weight

The positive symmetric transfer matrix has numerical subleading absolute eigenvalue ratio |Λ_2|/Λ_1=.2778883 on 2×2 and .3907044 on 3×3 at r=.6, giving characteristic layer correlation lengths .780923 and 1.06405. At every finite width the transfer matrix has positive diagonal and primitive connected support (for these widths/direct configurations), and the exact transfer formulas have an exponentially decaying connected component if its subleading magnitude is strictly less than Λ. For any fixed-width local transfer dictionary, the longitudinal Fourier structure factor is then analytic around zero; a genuine isotropic |k| cusp needs growing width and loss of a uniform appropriately bounded correlation length/moment. A narrow transfer calculation alone cannot certify collective criticality. The small transfer lengths observed here belong to the supplied trial probability distribution, not a theorem about the exact quantum ground or its gap.

A more direct caution comes from the electric variance. Couple source η to E_f=Σ f_l E_l, with f the normalized lowest transverse curl mode on each finite two-layer box chosen by the same spectral projector rule as the prior full solver. The exact variational equal-time covariance is the second derivative of log Z_r(η), where each layer contributes h·f_h and its outgoing b·f_v. Insert transfer derivatives T1,T2 with the weighted first and second powers of that layer's probe. Propagate normalized row triple

    v0' = v0 T,
    v1' = v1 T + v0 T1,
    v2' = v2 T + 2 v1 T1 + v0 T2.

This is exact finite source differentiation, not a photon pole inference. The independent 69-state direct sum verifies the r=.6 2×2×2 probe variance. At fixed r=.6,K=2:

| box | variational m0(E_f) | prior actual compact ground m0 | bare Gaussian |
|---|---:|---:|---:|
|2×2×2|.826589|.683690|1.414214|
|3×3×2|.809927|.430817|1.000000|

**At 3×3×2 the trial energy differs only about 4.45% from the true finite ground, but its predicted electric spectral weight is about 88% too large.** This is a concrete objection to promoting an accurate-looking static tensor-network energy directly into a photon claim. Even the equal-time quantum Fisher spectrum is seriously biased in this simple ansatz, and actual frequency-resolved moments require the true ground. The transfer method contracts the trial's static quantities exactly (up to numerical arithmetic), but supplies no rigorous approximation error for the true ground covariance. An approximate ground and the exact-ground Ritz spectral witness from previous photon reports cannot be interchanged without an independent state/moment error certificate.

The next decisive target remains the uniform lower dynamic susceptibility at ν~√λ on genuinely isotropically growing lattices plus concentration, using a more expressive and independently controlled state or another rigorous many-body argument. Here we establish an exact compact energy lower certificate and an efficient variational transfer upper/test bed, **not** a massless diagonal photon or common causal cone. Neutral data do not solve non-Abelian matter, physical gauge coupling or gravity.

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python transferphoton.py. This uses only standalone NumPy/SciPy, finite physical transfer bases, unrestricted local-cluster integer certificate, five variational controls at each of two widths, finite lengths2/4/8/16 and infinite-strip contractions, and independent cube energy/variance checks.
