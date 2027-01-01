# Gauge–matter inverse spectral response: an exact series-stiffness law

This extends earlier pure compact Wilson frustration and reciprocal repair calculations (see [autonomous_exchange_geometry photon](../autonomous_exchange_geometry_20261231/photon.md), and [constrained geometry reciprocal rotor matter](../constrained_geometry_20261230/photon.md)) to **joint Hamiltonian spectral response with dynamical charged matter**. The previous pure Wilson result bounded inverse magnetic moments and saturated the curl directions; the earlier rotor-sheet bound concerned a positive-character Euclidean action, not the joint Hamiltonian inverse spectral matrix. Here the magnetic and matter responses cannot be assigned independently even at nonzero finite local gauge dimension. Background: [Kogut–Susskind Hamiltonian lattice gauge](https://doi.org/10.1103/PhysRevD.11.395), [quantum link models, possible 3+1D Coulomb phase](https://arxiv.org/abs/hep-lat/9809084), [3+1D finite-density quantum links](https://doi.org/10.1038/s41467-021-23646-3). General spectral perturbation and diamagnetic inequalities are established methods; the claim is the specific reciprocal block identity and operator bound below.

## 1. Positive phase stiffness and exact nullspace

Consider a finite electric-charge basis with real negative off-diagonal shift terms, index i. Each term H_i=T_i+T_i^†, with T_i having real nonpositive matrix elements. Include any real diagonal confining energy H_d. Twist each independently:

    H(theta)=H_d + sum_i [exp(i theta_i) T_i + exp(-i theta_i) T_i^†].

If a pair of terms contributes to the same entry, the triangle inequality still works termwise. Replacing an arbitrary trial wavefunction by its absolute value decreases its Rayleigh quotient to that at zero twists, so E_0(theta)>=E_0(0) for every real twist. Assume a unique, isolated ground at zero. Define

    D_ij = -delta_ij <H_i>,
    J_i = i(T_i-T_i^†),
    R_ij = 2 Re <J_i psi_0 | (H-E0)^(-1)_perp | J_j psi_0>.

Differentiation of the ground energy yields the Hessian K=D-R. Both R and K are positive semidefinite. These statements do not rely on taking a weak-field or continuum limit. Ground state positivity gives D>=0.

Now specialize to electric link variables, plaquette shifts and gauge-dressed single-charge hops on directed edges. A diagonal electric phase conjugation exp(i f·E) changes the plaquette phases by C f and the matter link phases by f, if each hop changes its electric integer by +1 on the same oriented edge. C is the face-edge incidence matrix. Thus for ANY f:

    E0(theta_B+C f, theta_m+f)=E0(theta_B,theta_m).

This is exact even in finite electric-register truncations since [E,U]=U holds for the truncated raising shift; its cutoff nonunitarity does not obstruct diagonal conjugation. It is a phase-coordinate equivalence, not a projection that sets quantum field fluctuations to zero.

Let S=K_BB be the Hessian with respect to magnetic phases when matter phases are held fixed. Since the actual invariants are theta_B-C theta_m, there is the exact operator factorization

    K = [I,-C]^T S [I,-C].

In particular, S>=0 and

    R_BB = D_B - S,
    R_Bm = S C,
    R_mm = D_m - C^T S C.

These are complete reciprocal inverse spectral identities. They include mixed magnetic and matter current matrix elements in the exact joint interacting ground state, not merely a background-field calibration. Separate magnetic and matter inverse moments generally do not satisfy their respective pure-sector equalities. For the same physical electric probe f, the mixed inverse moment is

    (Cf)^T R_Bm f = (Cf)^T S (Cf) >= 0,

and the deficit from each individual bare expectation budget equals this same quantity. Adding both diagonal moments and twice the mixed contribution restores exactly the total electric-current sum rule. The latter is also obtained from J_total=−i[H,E_f] (the sign convention of the twist currents) and the spectral theorem.

## 2. Series law for the independent relative gauge/matter phase

The joint positive R bound implies [I,-C]^T S[I,-C] <= diag(D_B,D_m). When both diagonal blocks are strictly positive, the optimal bound from this inequality alone is

    0 <= S <= (D_B^(-1)+ C D_m^(-1) C^T)^(-1).

Proof: write L=[I,-C] and D=diag(D_B,D_m), so D^(-1/2)L^T S L D^(-1/2)<=I. The nonzero eigenvalues are those of S^(1/2) L D^(-1) L^T S^(1/2), and L D^(-1) L^T is strictly positive. This is equivalent to S <= (L D^(-1)L^T)^(-1), including semidefinite S by continuity. Thus the two independent magnetic and matter phase stiffness budgets combine **in series**, not additively. A singular diagonal budget follows by taking the positive regularization D+epsilon I to zero. The result holds at arbitrary positive couplings and lattice sizes under positivity/nondegeneracy assumptions. E.g. if matter hopping falls to zero at fixed other coefficients, D_m→0 and the series bound forces S to vanish on im C, recovering the pure gauge curl identity (there may remain magnetic frustration in the orthogonal directions). With fixed nonzero matter response, S need not vanish. This is a static phase-frustration susceptibility, not itself the force between sources, and does not establish a metric or spacetime photon.

The assumptions matter: arbitrary fermionic sign/phase frustration can invalidate the initial diamagnetic comparison, so the PSD K and series bound are not claimed for a general chiral fermion determinant. The exact phase-shift identity K=D−R and nulls from unitary conjugation survive where corresponding derivatives exist, but positivity of K then needs a separate ground-minimum argument. A single charged particle has no many-body exchange sign in the physical position basis, so the following experiment is stoquastic.

## 3. Actual fixed-dimension compact integer cube with mobile charge

Use eight binary-cube vertices, 12 links and the six oriented faces, integer electric links E_l=-M,...,M, one mobile unit charge and a fixed opposite unit source at vertex0. The charge Gauss condition is B E=delta_0−delta_x, with oriented incidence B. Five independent chord integers determine the seven tree currents uniquely; the verifier constructs the exact integer tree inverse and enumerates every allowed state, rejecting cutoff violations. M=1 yields 429 states across the eight matter positions; M=2 yields 5,591. Every link raises/lower by one under a constituent matter hop, every plaquette shifts its oriented cycle by one, all preserving Gauss (no penalty-only approximation). The cutoff model with fixed local electric dimensions 3 or 5 is an exact U(1) gauge-invariant hard-truncated rotor. Its truncated shifts are not the unit-normalized spin-S ladder except for the appropriate spin-1 normalization, and it is not a claim of convergence to untruncated Wilson at these dimensions.

Hamiltonian: electric U sum E²/2, plaquette hops -K/2 for both orientations, reciprocal matter hops -t in both directions, with U=1. For the actual ground, the complete 18-current inverse moment R is computed by a sparse exact finite-sector linear solve. A one-coordinate positive lift removes the one-dimensional kernel; since the centered current sources are ground-orthogonal, this does not change the inverse bilinear forms. At M=1 the entire 429-state spectrum is also computed and spectral weights grouped into degenerate eigenspaces (basis-invariant).

| M | K | t | norm mixed R_Bm | minimum–maximum generalized S / series upper bound | electric mean excitation (one face-circulation probe) | relative energy variance |
|---:|---:|---:|---:|---:|---:|---:|
|1|1|.2|.0160942|.54850–.91383|2.20618|.052132|
|1|1|1|.182531|.75846–.92223|2.00196|.089898|
|1|5|.2|.00170581|.95929–.98457|6.35420|.024796|
|1|5|1|.187115|.96597–.98290|6.63442|.037304|
|2|5|1|.240541|.98217–.99735|5.36554|.040829|

The generalized eigenvalue ratios are eig(S,series), and must lie in [0,1]. Actual near-saturation for the strongest tested couplings is nontrivial; it is not a proof of saturation in large volume. All null, factor, cross and matter-block identities have numerical residual below 1e-12. Across the four M=1 cases the direct independent ground-energy phase twist finite difference at ±.002 agrees with S_00 to <4e-8 (e.g. .433165959 direct vs .433165996 inverse moment).

The physical electric face-circulation probe f=C_0/2 is divergence-free. At M=2,K=5,t=1, its exact combined inverse current weight is 18.269266, decomposed into magnetic 17.752234, matter .010802, and twice the cross .253115. The cross can be larger than the matter self term, so neglecting it while adding two response sectors quantitatively mischaracterizes reciprocity. The separate ward and total eigenmoment expressions agree below 1e-8, using the actual electric and hopping operators.

## 4. Why the series law is not a photon pole

A positive phase stiffness or matching current moment certifies only one integrated spectral property. For these finite examples the matter-polarized joint electric mode is not a sharp single pole. M=1,K=5,t=1 has mean excitation 6.63442 and relative energy variance .0373037, but its largest individual degenerate-energy pole carries only .555167 of electric spectral weight, and its strongest pole is at 6.71379. M=1,K=1,t=.2 largest pole carries .167046. Complete grouped spectral weights sum to one up to roundoff. Increasing electric dimension from 3 to 5 for K=5,t=1 shifts mean excitation from 6.63442 to 5.36554, a substantial cutoff sensitivity. There is no spatial refinement or infrared dispersion measurement in this open cube. The exact series bound can be applied to large volumes, but cannot alone guarantee the lower |k| electric covariance and spectral concentration needed for a massless photon. It neither establishes a force law from recovery nor a non-Abelian generalization. The new target is a lower bound on joint spectral concentration *after* the exact phase-sharing constraint, rather than independently attributing field and matter stiffness to one apparent mode.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python repairgauge.py. Five actual coupled 3D cases, including four independent twisted-ground comparisons and four complete finite spectra; no broad full repository CI/hardware test. This is a fixed-dimension finite Hamiltonian comparator plus an exact all-volume reciprocal inequality under the stated assumptions, not a new proof of the compact Coulomb phase or a derived force.
